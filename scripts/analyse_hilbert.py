"""Why does the Hilbert transform help? Analysis of configs/hilbert.toml.

Usage: python scripts/analyse_hilbert.py results/hilbert results/full

Combines the mechanism run (six Hilbert variants added to raw) with the full study's
raw, raw + Hilbert, raw + first difference and raw + envelope arms on the same
resamples. Writes to ``<hilbert>/summary/``:

- ``gains.csv`` and ``grid_gains.png``: each representation added to raw, against raw
  only (mean difference in points, wins/losses, Holm-corrected Wilcoxon tests within
  each algorithm);
- ``contrasts.csv``: Hilbert against each variant, paired over datasets, per algorithm
  and for the mean over the six algorithms;
- ``roughness.csv``: Spearman correlation between each gain and the roughness of the
  series (``results/full/dataset_properties.csv``);
- ``hilbert_summary.md``.

Contrasts and what they test (Section 5.5 of the paper):

- Hilbert vs ``allpass_random``: is a 90-degree shift needed, or does any second view
  with the same magnitude spectrum help?
- Hilbert vs ``phase45``: is 90 degrees special, or does any phase shift help?
- Hilbert vs ``hilbert_fir16`` / ``hilbert_fir4``: does the gain need the non-local
  kernel (with its low-frequency response)?
- ``envelope``, ``phase_cos`` and ``inst_freq`` vs Hilbert: which part of the analytic
  signal (amplitude, phase, frequency) carries the information?
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr, wilcoxon

from tsrep.analysis import _md_table, load_results, plot_grid

ALGS = ["multirocket", "hydra", "kgmtp", "quant", "rdst", "weasel2"]
FROM_FULL = ["raw", "raw+hilbert", "raw+diff1", "raw+envelope"]
ORDER = ["hilbert", "phase45", "allpass_random", "hilbert_fir16", "hilbert_fir4",
         "envelope", "phase_cos", "inst_freq", "diff1"]
CONTRASTS = [("hilbert", "allpass_random"), ("hilbert", "phase45"),
             ("hilbert", "hilbert_fir16"), ("hilbert", "hilbert_fir4"),
             ("envelope", "hilbert"), ("phase_cos", "hilbert"), ("inst_freq", "hilbert"),
             ("hilbert", "diff1")]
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


def load_full(full: Path, resamples) -> pd.DataFrame:
    merged = full / "summary" / "all_results.csv"
    df = pd.read_csv(merged) if merged.exists() else load_results(full)
    return df[df["arm"].isin(FROM_FULL) & df["resample"].isin(resamples)]


def main(root: Path, full: Path) -> None:
    out = root / "summary"
    out.mkdir(parents=True, exist_ok=True)
    mech = load_results(root)
    mech = mech[mech["status"] == "ok"]
    resamples = sorted(mech["resample"].unique())
    ref = load_full(full, resamples)
    ref = ref[ref["status"] == "ok"]
    keys = ["algorithm", "dataset", "resample", "arm", "accuracy"]
    df = pd.concat([mech[keys], ref[keys]], ignore_index=True)
    # Keep (algorithm, dataset, resample) triples present in both runs.
    have = df.groupby(["algorithm", "dataset", "resample"])["arm"].nunique()
    full_set = have[have == have.max()].index
    df = df.set_index(["algorithm", "dataset", "resample"]).loc[full_set].reset_index()
    W = (df.groupby(["algorithm", "dataset", "arm"])["accuracy"].mean() * 100).unstack()
    W.columns = [c.replace("raw+", "") for c in W.columns]
    reps = [r for r in ORDER if r in W.columns]

    # Gains against raw only.
    rows = []
    for a in [x for x in ALGS if x in W.index.get_level_values(0)]:
        g = W.loc[a]
        res = [dict(algorithm=a, added=r, **paired(g[r] - g["raw"])) for r in reps]
        for r, p in zip(res, holm([x["p"] for x in res]), strict=True):
            r["p_holm"] = p
        rows += res
    gains = pd.DataFrame(rows)
    gains.to_csv(out / "gains.csv", index=False)
    grid = gains.pivot(index="algorithm", columns="added", values="mean_delta")[reps] / 100
    n_ds = W.index.get_level_values(1).nunique()
    plot_grid(grid, out / "grid_gains", "Hilbert mechanism", n_ds,
              subtitle=f"Raw + one representation, {len(resamples)} resamples")

    # Contrasts, per algorithm and for the mean over algorithms.
    rows = []
    mean_over = W.groupby(level=1).mean()
    for a in [x for x in ALGS if x in W.index.get_level_values(0)] + ["mean of six"]:
        g = mean_over if a == "mean of six" else W.loc[a]
        res = [dict(algorithm=a, contrast=f"{x} - {y}", **paired(g[x] - g[y]))
               for x, y in CONTRASTS if x in g and y in g]
        for r, p in zip(res, holm([x["p"] for x in res]), strict=True):
            r["p_holm"] = p
        rows += res
    contrasts = pd.DataFrame(rows)
    contrasts.to_csv(out / "contrasts.csv", index=False)

    # Relation with roughness.
    props = full / "dataset_properties.csv"
    rough = pd.DataFrame()
    if props.exists():
        P = pd.read_csv(props).set_index("dataset")["roughness"]
        rows = []
        for a in [x for x in ALGS if x in W.index.get_level_values(0)]:
            g = W.loc[a]
            for r in reps:
                d = (g[r] - g["raw"]).dropna()
                rho, p = spearmanr(d, P.reindex(d.index))
                rows.append(dict(algorithm=a, added=r, rho_roughness=rho, p=p))
        rough = pd.DataFrame(rows)
        rough.to_csv(out / "roughness.csv", index=False)

    cells = [f"{m:+.2f}{'*' if p < 0.05 else ''} ({w}/{lo})"
             for m, p, w, lo in zip(gains.mean_delta, gains.p_holm, gains.wins,
                                    gains.losses, strict=True)]
    show = gains.assign(cell=cells)
    table = show.pivot(index="algorithm", columns="added", values="cell")[reps]
    lines = ["# Why does the Hilbert transform help?", "",
             f"{n_ds} datasets, resamples {resamples[0]}-{resamples[-1]}, default "
             "classifiers. Differences in accuracy points; * Holm-corrected p < 0.05; "
             "wins/losses over datasets.", "",
             "## Each representation added to raw, vs raw only", "",
             "![gains](grid_gains.png)", "", _md_table(table.reset_index()), "",
             "## Contrasts", "",
             _md_table(contrasts.round(4)), ""]
    if not rough.empty:
        lines += ["## Spearman correlation of each gain with roughness", "",
                  _md_table(rough.pivot(index="algorithm", columns="added",
                                        values="rho_roughness")[reps].round(2)
                            .reset_index()), ""]
    (out / "hilbert_summary.md").write_text("\n".join(lines))
    print(f"summary written to {out}")


if __name__ == "__main__":
    args = [Path(a) for a in sys.argv[1:]]
    main(args[0] if args else Path("results/hilbert"),
         args[1] if len(args) > 1 else Path("results/full"))
