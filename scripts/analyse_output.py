"""The output side: what combining classifiers adds, and how it interacts with Hilbert.

Usage: python scripts/analyse_output.py results/output [results/full]

Reads the result CSVs of ``configs/output.toml`` (not the saved probabilities) and
writes to ``<output>/summary/``:

- ``accuracy_by_model.csv``: mean accuracy per algorithm, arm and model (default
  classifier, alternative, Naive Bayes, ``ensemble``, ``ensemble_all``,
  ``blocks:<classifier>``);
- ``models_vs_default.csv``: every other model against the default classifier, per arm;
- ``interaction.csv``: the gain from Hilbert (raw + Hilbert vs raw; the published default
  with Hilbert vs the published default) under each model, and its difference from the
  gain under the default classifier (negative: the model and Hilbert partly substitute
  for each other; positive: they add up and more);
- ``blocks_vs_concatenation.csv``: one model per representation, probabilities averaged,
  against one model on the concatenated features (same classifier);
- ``output_summary.md``.

All comparisons are paired over datasets after averaging over resamples (mean
difference in points, wins/losses, Wilcoxon signed-rank test, Holm-corrected within each
table and algorithm). Given the full study's results, the script also checks that the
default classifier's accuracies are identical in both runs where the arms overlap.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from tsrep.analysis import _md_table, load_results

ALGS = ["multirocket", "hydra", "kgmtp", "quant", "rdst", "weasel2"]
DEFAULT = {"quant": "extratrees", "weasel2": "ridge_weasel", "rdst": "ridge_rdst",
           "hydra": "ridge_hydra"}  # every other algorithm: ridge
WITH_HILBERT = {"multirocket": "default+hilbert", "hydra": "default+hilbert",
                "weasel2": "default+hilbert", "rdst": "raw+diff1+hilbert",
                "quant": "default+hilbert@native"}  # KG-MTP's published set has Hilbert
TOL = 1e-9


def holm(p):
    p = np.asarray(p, float)
    out = np.full_like(p, np.nan)
    ok = ~np.isnan(p)
    q = p[ok]
    o = np.argsort(q)
    m = len(q)
    adj = np.empty(m)
    adj[o] = np.minimum(1, np.maximum.accumulate((m - np.arange(m)) * q[o]))
    out[ok] = adj
    return out


def paired(d: pd.Series) -> dict:
    d = d.dropna()
    nz = d[d.abs() > TOL]
    return dict(n=len(d), mean_delta=d.mean(), median_delta=d.median(),
                wins=int((d > TOL).sum()), losses=int((d < -TOL).sum()),
                p=wilcoxon(nz).pvalue if len(nz) > 1 else np.nan)


def with_holm(rows: list[dict]) -> pd.DataFrame:
    t = pd.DataFrame(rows)
    if t.empty:
        return t
    t["p_holm"] = np.nan
    for _, idx in t.groupby("algorithm").groups.items():
        t.loc[idx, "p_holm"] = holm(t.loc[idx, "p"].to_numpy())
    return t


def main(root: Path, full: Path | None) -> None:
    out = root / "summary"
    out.mkdir(parents=True, exist_ok=True)
    df = load_results(root)
    errors = int((df["status"] != "ok").sum())
    df = df[df["status"] == "ok"]
    A = (df.groupby(["algorithm", "arm", "classifier", "dataset"])["accuracy"].mean()
         * 100)
    A.groupby(["algorithm", "arm", "classifier"]).mean().unstack().round(3).to_csv(
        out / "accuracy_by_model.csv")
    algs = [a for a in ALGS if a in A.index.get_level_values(0)]

    def acc(a, arm, model):
        try:
            return A.loc[(a, arm, model)]
        except KeyError:
            return pd.Series(dtype=float)

    def models(a):
        """Models of algorithm ``a`` except the per-representation ones, default first."""
        d = DEFAULT.get(a, "ridge")
        found = [m for m in A.loc[a].index.get_level_values(1).unique()
                 if not m.startswith("blocks:")]
        rest = sorted(m for m in found if m != d and not m.startswith("ensemble"))
        return [d, *rest, *[m for m in ("ensemble", "ensemble_all") if m in found]]

    # Every model vs the default classifier.
    rows = []
    for a in algs:
        d, *others = models(a)
        for arm in A.loc[a].index.get_level_values(0).unique():
            for m in others:
                rows.append(dict(algorithm=a, arm=arm, model=m, default=d,
                                 **paired(acc(a, arm, m) - acc(a, arm, d))))
    ens = with_holm(rows)
    ens.to_csv(out / "models_vs_default.csv", index=False)

    # Interaction: Hilbert gain under each model, and its difference from the default's.
    rows = []
    for a in algs:
        d, *others = models(a)
        pairs = [("raw+hilbert", "raw")]
        if a in WITH_HILBERT:
            pairs.append((WITH_HILBERT[a], "published"))
        for with_h, without in pairs:
            g_def = acc(a, with_h, d) - acc(a, without, d)
            rows.append(dict(algorithm=a, comparison=f"{with_h} vs {without}", model=d,
                             quantity="gain", **paired(g_def)))
            for m in others:
                g = acc(a, with_h, m) - acc(a, without, m)
                rows.append(dict(algorithm=a, comparison=f"{with_h} vs {without}",
                                 model=m, quantity="gain", **paired(g)))
                rows.append(dict(algorithm=a, comparison=f"{with_h} vs {without}",
                                 model=m, quantity="gain minus default gain",
                                 **paired(g - g_def)))
    inter = with_holm(rows)
    inter.to_csv(out / "interaction.csv", index=False)

    # One model per representation vs concatenated features.
    rows = []
    for a in algs:
        d = DEFAULT.get(a, "ridge")
        for arm in A.loc[a].index.get_level_values(0).unique():
            b = acc(a, arm, f"blocks:{d}")
            if len(b):
                rows.append(dict(algorithm=a, arm=arm, classifier=d,
                                 **paired(b - acc(a, arm, d))))
    blocks = with_holm(rows)
    blocks.to_csv(out / "blocks_vs_concatenation.csv", index=False)

    lines = ["# The output side: classifiers and their combination", "",
             f"{A.index.get_level_values(3).nunique()} datasets, "
             f"{df['resample'].nunique()} resamples; {errors} error rows. Differences "
             "in accuracy points.", "",
             "## Every model vs the default classifier", "",
             "`ensemble`: calibrated average of the default and alternative classifiers "
             "(as in PULSAR); `ensemble_all`: of all classifiers.", "",
             _md_table(ens.round(4)), "",
             "## Does the classifier change the gain from Hilbert?", "",
             _md_table(inter.round(4)), "",
             "## One model per representation vs concatenated features", "",
             _md_table(blocks.round(4)), ""]

    if full is not None:
        merged = full / "summary" / "all_results.csv"
        f = pd.read_csv(merged) if merged.exists() else load_results(full)
        f = f[(f["status"] == "ok") & f["resample"].isin(df["resample"].unique())]
        m = df.merge(f, on=["algorithm", "dataset", "resample", "arm", "classifier"],
                     suffixes=("", "_full"))
        diff = (m["accuracy"] - m["accuracy_full"]).abs()
        lines += ["## Reproducibility", "",
                  f"{len(m)} rows matched with the full study; accuracies differ in "
                  f"{int((diff > TOL).sum())} of them (largest difference "
                  f"{diff.max():.4f}).", ""]
    (out / "output_summary.md").write_text("\n".join(lines))
    print(f"summary written to {out}")


if __name__ == "__main__":
    args = [Path(a) for a in sys.argv[1:]]
    main(args[0] if args else Path("results/output"), args[1] if len(args) > 1 else None)
