"""Confirmation of the local Hilbert filter on fresh resamples (configs/fir.toml).

Usage: python scripts/analyse_fir.py results/fir results/full

Combines the confirmation run (resamples 10-29) with the full study's arms on the same
resamples, and tests the hypotheses written down before the run
(docs/confirmation_hypotheses.md):

- C1: the 33-tap filter (``hilbert_fir16``) added to raw beats the first difference for
  at least five of the six algorithms;
- C2: it beats the full Hilbert transform for QUANT and WEASEL 2.0;
- C3: replacing the first difference by the filter in the published defaults
  (MultiRocket, Hydra, WEASEL 2.0: raw + filter; QUANT: its smoothed first difference;
  KG-MTP: raw + filter + Hilbert, against its representations at the matched budget)
  does not lose accuracy, and gains for WEASEL 2.0 and QUANT;
- C4: in the recommended configurations, raw + filter + Hilbert beats raw + first
  difference + Hilbert (MultiRocket, Hydra, RDST, WEASEL 2.0, KG-MTP).

The kernel-length scan (17, 33 and 65 taps) is descriptive. Writes
``<fir>/summary/fir_contrasts.csv``, ``fir_scan.csv`` and ``fir_summary.md``.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from tsrep.analysis import _md_table, load_results

ALGS = ["multirocket", "hydra", "kgmtp", "quant", "rdst", "weasel2"]
FROM_FULL = ["raw", "raw+hilbert", "raw+diff1", "published", "default+hilbert",
             "raw+diff1+hilbert"]
# In the full study, MultiRocket's and Hydra's "default+hilbert" is raw + first
# difference + Hilbert at the matched budget.
RENAME = {"default+hilbert": "raw+diff1+hilbert"}
FIR = "raw+hilbert_fir16"
SWAP = "raw+hilbert_fir16+hilbert"
TOL = 1e-9


def contrasts_for(alg: str) -> list[tuple[str, str, str]]:
    """(hypothesis, arm, reference) pairs for one algorithm."""
    c = [("C1", FIR, "raw+diff1")]
    if alg in ("quant", "weasel2"):
        c.append(("C2", FIR, "raw+hilbert"))
    else:
        c.append(("C2 (descriptive)", FIR, "raw+hilbert"))
    if alg in ("multirocket", "hydra", "weasel2"):
        c.append(("C3", FIR, "published"))
    if alg == "quant":
        c.append(("C3", "default:fir16@native", "published"))
    if alg == "kgmtp":
        c += [("C3", SWAP, "raw+diff1+hilbert"), ("C3 (descriptive)", SWAP, "published")]
    if alg in ("multirocket", "hydra", "rdst", "weasel2"):
        c.append(("C4", SWAP, "raw+diff1+hilbert"))
    return c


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


def main(root: Path, full: Path) -> None:
    repo = Path(__file__).resolve().parents[1]
    out = root / "summary"
    out.mkdir(parents=True, exist_ok=True)
    fir = load_results(root)
    fir = fir[fir["status"] == "ok"]
    resamples = sorted(fir["resample"].unique())
    merged = full / "summary" / "all_results.csv"
    ref = pd.read_csv(merged) if merged.exists() else load_results(full)
    ref = ref[(ref["status"] == "ok") & ref["arm"].isin(FROM_FULL)
              & ref["resample"].isin(resamples)]
    # A reference run here (WEASEL 2.0's and KG-MTP's raw + first difference + Hilbert)
    # takes precedence over the full study's arm of the same name.
    ref = ref.assign(arm=ref["arm"].replace(RENAME))
    keys = ["algorithm", "dataset", "resample", "arm"]
    ref = ref[~ref.set_index(keys).index.isin(fir.set_index(keys).index)]
    df = pd.concat([fir[[*keys, "accuracy"]], ref[[*keys, "accuracy"]]])
    W = (df.groupby(["algorithm", "dataset", "arm"])["accuracy"].mean() * 100).unstack()

    redux = {line.strip() for line in open(repo / "configs/dataset_lists/redux30.txt")
             if line.strip() and not line.startswith("#")}
    rows = []
    for a in [x for x in ALGS if x in W.index.get_level_values(0)]:
        g = W.loc[a]
        for group, sub in [("all", g), ("redux30", g[g.index.isin(redux)])]:
            res = [dict(algorithm=a, datasets=group, hypothesis=h, arm=arm,
                        reference=r, **paired(sub[arm] - sub[r]))
                   for h, arm, r in contrasts_for(a) if arm in sub and r in sub]
            for r, p in zip(res, holm([x["p"] for x in res]), strict=True):
                r["p_holm"] = p
            rows += res
    con = pd.DataFrame(rows)
    con.to_csv(out / "fir_contrasts.csv", index=False)

    scan_arms = ["raw+hilbert_fir8", "raw+hilbert_fir16", "raw+hilbert_fir32",
                 "raw+hilbert", "raw+diff1"]
    rows = []
    for a in [x for x in ALGS if x in W.index.get_level_values(0)]:
        g = W.loc[a]
        for arm in scan_arms:
            if arm in g:
                rows.append(dict(algorithm=a, arm=arm, **paired(g[arm] - g["raw"])))
    scan = pd.DataFrame(rows)
    scan.to_csv(out / "fir_scan.csv", index=False)
    grid = scan.pivot(index="algorithm", columns="arm", values="mean_delta")[
        [c for c in scan_arms if c in set(scan["arm"])]]

    c1 = con[(con["hypothesis"] == "C1") & (con["datasets"] == "all")]
    lines = ["# Confirmation of the local Hilbert filter", "",
             f"{W.index.get_level_values(1).nunique()} datasets, resamples "
             f"{resamples[0]}-{resamples[-1]} (not used to choose the filter), default "
             "classifiers. Differences in accuracy points; Holm correction within each "
             "algorithm and dataset group.", "",
             f"C1 (filter beats the first difference for at least 5 of 6 algorithms): "
             f"{int((c1['mean_delta'] > 0).sum())} of {len(c1)} positive, "
             f"{int(((c1['mean_delta'] > 0) & (c1['p_holm'] < 0.05)).sum())} "
             "significant.", "",
             "## Pre-specified contrasts", "", _md_table(con.round(4)), "",
             "## Kernel length: gain over raw only", "",
             "17, 33 and 65 taps (half-widths 8, 16, 32), with the full Hilbert "
             "transform and the first difference for reference.", "",
             _md_table(grid.round(3).reset_index()), ""]
    (out / "fir_summary.md").write_text("\n".join(lines))
    print(f"summary written to {out}")


if __name__ == "__main__":
    args = [Path(a) for a in sys.argv[1:]]
    main(args[0] if args else Path("results/fir"),
         args[1] if len(args) > 1 else Path("results/full"))
