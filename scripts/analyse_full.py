"""Analyses of the full study beyond ``tsrep analyse`` (Sections 5.1 to 5.3, Appendix G).

Usage: python scripts/analyse_full.py results/full

Needs ``results/full/summary`` (from ``tsrep analyse results/full``) and
``results/full/dataset_properties.csv`` (training-set properties of each dataset).
Writes CSV tables to ``results/full/summary/extra/``:

- ``q1_by_split.csv``: raw + X against raw only, per algorithm, for all 142 datasets
  and for the 30 hold-out datasets. Holm correction within each algorithm and split.
- ``specific_arms.csv``: algorithm-specific arms against the published default (RDST:
  against raw, which is its published default).
- ``h2a.csv``: gains of linear filters and nonlinear transforms for the convolution and
  the other algorithms (Section 5.3), on all 142 datasets, with 95% bootstrap intervals
  over datasets.
- ``h2b_spearman.csv``: Spearman correlation between per-dataset gains and dataset
  properties, Holm-corrected over all tests (exploratory).
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr, wilcoxon

REPS = ["diff1", "diff2", "hilbert", "haar", "envelope", "fft_abs", "acf", "ar"]
ALGS = ["multirocket", "hydra", "kgmtp", "quant", "rdst", "weasel2"]
CONV = ["multirocket", "hydra", "kgmtp"]
SPECIFIC = {
    "quant": ("published", [f"default+{r}@native" for r in
                            ["diff1", "hilbert", "haar", "envelope", "acf", "ar"]]
              + [f"default-{r}@native" for r in ["diff1_smooth", "diff2", "fft_abs"]]
              + ["raw+diff1_smooth", "all"]),
    "multirocket": ("published", ["default+hilbert", "raw+hilbert", "raw", "all"]),
    "hydra": ("published", ["default+hilbert", "raw+hilbert", "raw", "all"]),
    "rdst": ("raw", ["raw+diff1+hilbert", "raw+hilbert", "raw+diff1", "all"]),
    "kgmtp": ("published", ["raw", "raw+hilbert", "raw+diff1", "all"]),
    "weasel2": ("published", ["raw", "raw+hilbert", "raw+diff1", "all"]),
}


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


def compare(W, alg, arm, ref, datasets):
    x = W.loc[alg][[arm, ref]].dropna()
    x = x[x.index.isin(datasets)]
    d = x[arm] - x[ref]
    nz = d[d.abs() > 1e-9]
    return dict(n=len(d), mean_delta=d.mean(), median_delta=d.median(),
                wins=int((d > 1e-9).sum()), losses=int((d < -1e-9).sum()),
                p=wilcoxon(nz).pvalue if len(nz) > 1 else np.nan)


def main(root: Path) -> None:
    repo = Path(__file__).resolve().parents[1]
    out = root / "summary" / "extra"
    out.mkdir(parents=True, exist_ok=True)

    def read_list(name):
        return [line.strip() for line in open(repo / "configs/dataset_lists" / name)
                if line.strip() and not line.startswith("#")]

    redux = set(read_list("redux30.txt"))
    dl = pd.read_csv(root / "summary/dataset_level_accuracy.csv")
    W = dl.pivot_table(index=["algorithm", "dataset"], columns="arm", values="value") * 100
    names = sorted(dl["dataset"].unique())
    splits = {"all142": set(names), "redux30": redux}

    # Gains over the raw series, by split
    rows = []
    for split, ds in splits.items():
        for a in ALGS:
            res = [dict(split=split, algorithm=a, added=r,
                        **compare(W, a, f"raw+{r}", "raw", ds)) for r in REPS]
            for r, p in zip(res, holm([x["p"] for x in res]), strict=True):
                r["p_holm"] = p
            rows += res
    pd.DataFrame(rows).to_csv(out / "q1_by_split.csv", index=False)

    # Algorithm-specific arms
    rows = []
    for split, ds in splits.items():
        for a, (ref, arms) in SPECIFIC.items():
            res = [dict(split=split, algorithm=a, reference=ref, arm=arm,
                        **compare(W, a, arm, ref, ds)) for arm in arms]
            for r, p in zip(res, holm([x["p"] for x in res]), strict=True):
                r["p_holm"] = p
            rows += res
    pd.DataFrame(rows).to_csv(out / "specific_arms.csv", index=False)

    # Groups of algorithms (Section 5.3), on all datasets
    every = sorted(splits["all142"])
    G = {r: (W[f"raw+{r}"] - W["raw"]).unstack(0).loc[every] for r in REPS}
    rng = np.random.default_rng(0)
    lin, non = ["diff1", "diff2", "hilbert", "haar"], ["envelope", "fft_abs", "acf", "ar"]

    def avg(reps, algs, ix):
        return np.mean([G[r][a].to_numpy()[ix].mean() for r in reps for a in algs])

    rows = []
    for label, nonconv in [("with QUANT", ["quant", "rdst", "weasel2"]),
                           ("without QUANT", ["rdst", "weasel2"])]:
        stats = {
            "Linear-filter gain, non-convolution minus convolution":
                lambda ix, nc=nonconv: avg(lin, nc, ix) - avg(lin, CONV, ix),
            "Same, minus the nonlinear-transform gap (difference in differences)":
                lambda ix, nc=nonconv: (avg(lin, nc, ix) - avg(non, nc, ix))
                - (avg(lin, CONV, ix) - avg(non, CONV, ix)),
            "(Hilbert minus differences), convolution minus non-convolution":
                lambda ix, nc=nonconv: (avg(["hilbert"], CONV, ix)
                                        - avg(["diff1", "diff2"], CONV, ix))
                - (avg(["hilbert"], nc, ix) - avg(["diff1", "diff2"], nc, ix)),
        }
        for name, f in stats.items():
            boot = [f(rng.integers(0, len(every), len(every))) for _ in range(5000)]
            lo, hi = np.percentile(boot, [2.5, 97.5])
            rows.append(dict(statistic=name, non_convolution=label,
                             estimate=f(np.arange(len(every))), ci_low=lo, ci_high=hi))
    pd.DataFrame(rows).to_csv(out / "h2a.csv", index=False)

    # Correlations with the dataset properties (exploratory)
    P = pd.read_csv(root / "dataset_properties.csv").set_index("dataset")
    for c in ["length", "n_train", "n_classes"]:
        P[f"log_{c}"] = np.log(P[c])
    cov = ["log_length", "log_n_train", "log_n_classes", "spectral_entropy",
           "low_freq_power", "roughness", "trend_r2"]
    rows = []
    for r in REPS:
        for a in ALGS:
            g = (W.loc[a][f"raw+{r}"] - W.loc[a]["raw"]).reindex(P.index)
            for c in cov:
                rho, p = spearmanr(g, P[c])
                rows.append(dict(added=r, algorithm=a, property=c, rho=rho, p=p))
    t = pd.DataFrame(rows)
    t["p_holm"] = holm(t["p"].to_numpy())
    t.to_csv(out / "h2b_spearman.csv", index=False)

    print(f"tables written to {out}")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "results/full"))
