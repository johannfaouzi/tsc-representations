"""Per-dataset selection of representations on the training set (Section 5.4).

Usage: python scripts/analyse_q3.py results/q3 [results/full]

For each algorithm, dataset and resample, the arm with the highest validation accuracy
on the training set (``val_accuracy``) is selected, and its test accuracy is compared
with:

- the published default (the fixed configuration a user would otherwise run);
- the best fixed arm, chosen after the fact as the arm with the highest mean test
  accuracy over all datasets (optimistic: it uses the test results);
- the oracle, the best test accuracy among the arms on that resample (an upper bound).

Selection rules:

- ``argmax``: highest validation accuracy; ties go to the published default, then to
  raw, then to the first arm in the order they were run;
- ``margin``: switch away from the published default only if the best arm's validation
  accuracy is at least ``MARGIN`` higher (a more conservative rule).

Accuracies are averaged over resamples per dataset; comparisons are paired over
datasets (mean difference, wins/losses, Wilcoxon signed-rank test). When the full
study's results are given, the script also checks that the test accuracies of
resamples 0-9 are identical in both runs.

Writes ``<q3>/summary/q3_comparisons.csv``, ``q3_selected_arms.csv``,
``q3_per_dataset.csv`` and ``q3_summary.md``.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from tsrep.analysis import _md_table, load_results

MARGIN = 0.02
TOL = 1e-9


def _read_list(repo: Path, name: str) -> set[str]:
    return {line.strip() for line in open(repo / "configs/dataset_lists" / name)
            if line.strip() and not line.startswith("#")}


def select(group: pd.DataFrame, margin: float = 0.0) -> pd.Series:
    """The selected row of one (algorithm, dataset, resample) group."""
    g = group.reset_index(drop=True)
    best = g["val_accuracy"].max()
    pub = g[g["arm"] == "published"]
    if len(pub) and best - pub["val_accuracy"].iloc[0] <= margin + TOL:
        return pub.iloc[0]
    tied = g[g["val_accuracy"] >= best - TOL]
    raw = tied[tied["arm"] == "raw"]
    return raw.iloc[0] if len(raw) else tied.iloc[0]


def paired(a: pd.Series, b: pd.Series) -> dict:
    d = (a - b).dropna() * 100
    nz = d[d.abs() > TOL]
    return dict(n=len(d), mean_delta=d.mean(), median_delta=d.median(),
                wins=int((d > TOL).sum()), losses=int((d < -TOL).sum()),
                p_wilcoxon=wilcoxon(nz).pvalue if len(nz) > 1 else np.nan)


def main(root: Path, full: Path | None) -> None:
    repo = Path(__file__).resolve().parents[1]
    out = root / "summary"
    out.mkdir(parents=True, exist_ok=True)
    df = load_results(root)
    df = df[df["status"] == "ok"].copy()
    missing = df["val_accuracy"].isna().sum()
    df = df[df["val_accuracy"].notna()]
    keys = ["algorithm", "dataset", "resample"]

    rows = []
    for (alg, ds, rs), g in df.groupby(keys, sort=False):
        sel = select(g)
        con = select(g, MARGIN)
        pub = g[g["arm"] == "published"]["accuracy"]
        rows.append(dict(algorithm=alg, dataset=ds, resample=rs,
                         selected_arm=sel["arm"], selected=sel["accuracy"],
                         margin_arm=con["arm"], margin=con["accuracy"],
                         published=pub.iloc[0] if len(pub) else np.nan,
                         oracle=g["accuracy"].max()))
    per = pd.DataFrame(rows)

    # Best fixed arm, chosen after the fact on mean test accuracy over datasets.
    mean_arm = (df.groupby(["algorithm", "dataset", "arm"])["accuracy"].mean()
                .groupby(["algorithm", "arm"]).mean())
    best_fixed = mean_arm.groupby("algorithm").idxmax().map(lambda t: t[1])
    bf = df[df["arm"] == df["algorithm"].map(best_fixed)].set_index(keys)["accuracy"]
    per["best_fixed"] = per.set_index(keys).index.map(bf)
    per.to_csv(out / "q3_per_dataset.csv", index=False)

    # Dataset level, then paired comparisons per algorithm and dataset group.
    dlev = per.groupby(["algorithm", "dataset"])[
        ["selected", "margin", "published", "best_fixed", "oracle"]].mean()
    redux = _read_list(repo, "redux30.txt")
    groups = {"all": None, "redux30": lambda d: d in redux}
    comps = []
    for alg, sub in dlev.groupby("algorithm"):
        sub = sub.droplevel(0)
        for gname, keep in groups.items():
            s = sub if keep is None else sub[[keep(d) for d in sub.index]]
            for arm, ref in [("selected", "published"), ("margin", "published"),
                             ("selected", "best_fixed"), ("oracle", "published")]:
                comps.append(dict(algorithm=alg, datasets=gname, rule=arm, reference=ref,
                                  best_fixed_arm=best_fixed[alg],
                                  **paired(s[arm], s[ref])))
    comp = pd.DataFrame(comps)
    comp.to_csv(out / "q3_comparisons.csv", index=False)

    freq = (per.groupby("algorithm")["selected_arm"].value_counts(normalize=True)
            .rename("share").reset_index())
    freq.to_csv(out / "q3_selected_arms.csv", index=False)

    lines = ["# Per-dataset selection of representations on the training set", "",
             f"{per['dataset'].nunique()} datasets, {per['resample'].nunique()} "
             f"resamples, {per['algorithm'].nunique()} algorithms. Rows without a "
             f"validation accuracy: {missing}. Accuracy differences in points.", ""]
    show = comp[comp["datasets"] == "all"].drop(columns="datasets")
    lines += ["## All datasets", "", _md_table(show.round(4)), ""]
    show = comp[comp["datasets"] == "redux30"].drop(columns="datasets")
    lines += ["## Hold-out datasets (redux30)", "", _md_table(show.round(4)),
              ""]
    top = freq.groupby("algorithm").head(5)
    lines += ["## Most often selected arms", "", _md_table(top.round(3)), ""]

    if full is not None and (full / "raw").exists():
        f = load_results(full)
        f = f[(f["status"] == "ok") & (f["resample"].isin(df["resample"].unique()))]
        m = df.merge(f, on=keys + ["arm", "classifier"], suffixes=("", "_full"))
        diff = (m["accuracy"] - m["accuracy_full"]).abs()
        lines += ["## Reproducibility", "",
                  f"{len(m)} rows matched with the full study; test accuracies differ in "
                  f"{int((diff > TOL).sum())} of them (largest difference "
                  f"{diff.max():.4f}).", ""]
    (out / "q3_summary.md").write_text("\n".join(lines))
    print(f"summary written to {out}")


if __name__ == "__main__":
    args = [Path(a) for a in sys.argv[1:]]
    main(args[0] if args else Path("results/q3"), args[1] if len(args) > 1 else None)
