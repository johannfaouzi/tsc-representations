"""Numbers of the paper that are not produced by the other analysis scripts.

Usage, from the repository root, after ``tsrep analyse`` and the ``analyse_*.py`` scripts:

    python scripts/download_bakeoff.py          # reference results, into data/bakeoff/
    python scripts/paper_numbers.py [--kgmtp-reference <csv>]

Writes CSV files to ``results/paper_numbers/`` and prints them:

- ``published_check.csv`` (Appendix A): our published configurations against
  the bake off redux. The KG-MTP row needs the per-resample accuracies of the official
  implementation in the same format (``--kgmtp-reference``); it is skipped otherwise.
- ``baselines.csv`` (Appendix H): mean accuracy of the raw-only arm, the
  published configuration and the best configuration with the Hilbert transform.
- ``selection.csv`` (Section 5.4): share of the oracle's gain captured by
  the per-dataset selection, and its gain on small and larger training sets.
- ``headroom.csv`` (Section 5.4): the largest gains of single added representations over
  the published configuration on single datasets (full study).
- ``interaction.csv`` (Section 5.7): Hilbert configuration and ensemble, from the raw
  results of the output-side experiment.
- ``placebo.csv`` (Appendix B): placebo arm against the raw-only arm.

Needs the raw results (``results/<run>/raw``) of the output-side and placebo runs, and
the summaries of the full and q3 runs.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

ALGS = ["multirocket", "hydra", "kgmtp", "quant", "rdst", "weasel2"]
TOL = 1e-9
# Configuration with the Hilbert transform compared with the published one.
HILBERT = {"multirocket": "default+hilbert", "hydra": "default+hilbert",
           "weasel2": "default+hilbert", "rdst": "raw+diff1+hilbert",
           "quant": "default+hilbert@native", "kgmtp": None}
DEFAULT_CLF = {"multirocket": "ridge", "hydra": "ridge_hydra", "kgmtp": "ridge",
               "quant": "extratrees", "rdst": "ridge_rdst", "weasel2": "ridge_weasel"}
BAKEOFF = {"quant": "best/QUANT_accuracy.csv", "rdst": "best/RDST_accuracy.csv",
           "weasel2": "best/WEASEL-2_accuracy.csv",
           "multirocket": "convolution/MR_accuracy.csv",
           "hydra": "convolution/Hydra_accuracy.csv"}
SMALL_TRAIN = 50


def holm(p) -> np.ndarray:
    p = np.asarray(p, float)
    order = np.argsort(p)
    m = len(p)
    adj = np.empty(m)
    adj[order] = np.minimum(1, np.maximum.accumulate((m - np.arange(m)) * p[order]))
    return adj


def paired(a: pd.Series, b: pd.Series, subset=None, tol: float = TOL) -> dict:
    """Mean difference a - b over datasets, wins/ties/losses and Wilcoxon p-value."""
    ix = a.dropna().index.intersection(b.dropna().index)
    if subset is not None:
        ix = ix.intersection(pd.Index(sorted(subset)))
    d = (a[ix] - b[ix]).round(10)
    nz = d[d.abs() > tol]
    return dict(n=len(d), mean_a=a[ix].mean(), mean_b=b[ix].mean(), mean_delta=d.mean(),
                wins=int((d > tol).sum()), ties=int((d.abs() <= tol).sum()),
                losses=int((d < -tol).sum()), largest=d.abs().max(),
                p=wilcoxon(nz).pvalue if len(nz) else 1.0)


def read_list(repo: Path, name: str) -> set[str]:
    return {line.strip() for line in open(repo / "configs/dataset_lists" / name)
            if line.strip() and not line.startswith("#")}


def load_raw(run: Path, arms=None) -> pd.DataFrame:
    cols = ["algorithm", "dataset", "resample", "arm", "classifier", "accuracy", "status"]
    frames = []
    for f in sorted((run / "raw").rglob("*.csv")):
        d = pd.read_csv(f, usecols=cols)
        d = d[d["status"] == "ok"]
        if arms is not None:
            d = d[d["arm"].isin(arms)]
        frames.append(d)
    if not frames:
        raise FileNotFoundError(f"no raw results under {run / 'raw'}")
    out = pd.concat(frames, ignore_index=True)
    out["classifier"] = out["classifier"].astype(str)
    return out


def dataset_level(results: Path) -> pd.DataFrame:
    """Dataset-level accuracy (%) of the full study, indexed by (algorithm, dataset)."""
    dl = pd.read_csv(results / "full/summary/dataset_level_accuracy.csv")
    return dl.pivot_table(index=["algorithm", "dataset"], columns="arm",
                          values="value") * 100


def published_check(W, bakeoff: Path, kgmtp_ref: Path | None, redux) -> pd.DataFrame:
    def reference(path):
        r = pd.read_csv(path, index_col=0)
        r.index = r.index.str.replace(r"_(eq|nmv)$", "", regex=True)
        return r.mean(axis=1) * 100

    refs = {a: ("Bake off redux", bakeoff / p) for a, p in BAKEOFF.items()}
    if kgmtp_ref is not None:
        refs["kgmtp"] = ("Official code", kgmtp_ref)
    rows = []
    for alg in ["quant", "rdst", "weasel2", "kgmtp", "multirocket", "hydra"]:
        if alg not in refs:
            print("published check: no reference for kgmtp (--kgmtp-reference), skipped")
            continue
        name, path = refs[alg]
        ours, ref = W.loc[alg]["published"], reference(path)
        subsets = {"all": None}
        if alg in ("quant", "rdst", "weasel2"):
            subsets.update(ucr112=set(ours.index) - redux, redux30=redux)
        for subset, keep in subsets.items():
            rows.append(dict(algorithm=alg, source=name, datasets=subset,
                             **paired(ours, ref, keep, tol=1e-6)))
    return pd.DataFrame(rows).rename(columns={"mean_a": "ours", "mean_b": "reference"})


def baselines(W) -> pd.DataFrame:
    rows = []
    for alg in ALGS:
        means = W.loc[alg].mean()
        hil = means[[c for c in means.index if "hilbert" in c]
                    + (["published"] if alg == "kgmtp" else [])]
        if alg == "weasel2":  # its best configuration with Hilbert is the one with all
            hil = pd.concat([hil, means[["all"]]])
        rows.append(dict(algorithm=alg, raw=means["raw"], published=means["published"],
                         best_with_hilbert=hil.max(), best_with_hilbert_arm=hil.idxmax()))
    return pd.DataFrame(rows)


def selection(results: Path) -> pd.DataFrame:
    per = pd.read_csv(results / "q3/summary/q3_per_dataset.csv")
    dlev = per.groupby(["algorithm", "dataset"])[["selected", "published", "oracle"]].mean()
    n_train = pd.read_csv(results / "full/dataset_properties.csv",
                          index_col="dataset")["n_train"]
    rows = []
    for alg, d in dlev.groupby(level=0):
        d = d.droplevel(0) * 100
        gain, oracle = d["selected"] - d["published"], d["oracle"] - d["published"]
        small = n_train.reindex(d.index) <= SMALL_TRAIN
        rows.append(dict(algorithm=alg, selection_gain=gain.mean(),
                         oracle_gain=oracle.mean(),
                         share_of_oracle=gain.mean() / oracle.mean(),
                         n_small=int(small.sum()), gain_small=gain[small].mean(),
                         n_large=int((~small).sum()), gain_large=gain[~small].mean()))
    t = pd.DataFrame(rows)
    mean = dict(algorithm="mean", **t.drop(columns="algorithm").mean().to_dict())
    return pd.concat([t, pd.DataFrame([mean])], ignore_index=True)


def headroom(W, top: int = 15) -> pd.DataFrame:
    added = [c for c in W.columns if c.startswith("raw+") and c.count("+") == 1
             and "@" not in c]
    G = W[added].sub(W["published"], axis=0).stack().rename("gain_over_published")
    G = G.reset_index()
    return G.sort_values("gain_over_published", ascending=False).head(top)


def interaction(results: Path, redux) -> pd.DataFrame:
    arms = {"published"} | {a for a in HILBERT.values() if a}
    A = load_raw(results / "output", arms)
    M = A.groupby(["algorithm", "arm", "classifier", "dataset"])["accuracy"].mean() * 100
    rows = []
    for alg in ALGS:
        def acc(arm, clf, alg=alg):
            return M.loc[(alg, arm, clf)]
        clf = DEFAULT_CLF[alg]
        pub_d, pub_e = acc("published", clf), acc("published", "ensemble")
        res = {}
        if HILBERT[alg]:
            hil_e = acc(HILBERT[alg], "ensemble")
            res["hilbert_gain_default"] = paired(acc(HILBERT[alg], clf), pub_d)
            res["hilbert_gain_ensemble"] = paired(hil_e, pub_e)
            ps = holm([res["hilbert_gain_default"]["p"], res["hilbert_gain_ensemble"]["p"]])
            res["hilbert_gain_default"]["p_adj"] = ps[0]
            res["hilbert_gain_ensemble"]["p_adj"] = ps[1]
        else:  # KG-MTP's published configuration already has the Hilbert transform
            hil_e = pub_e
        res["ensemble_gain"] = paired(pub_e, pub_d)
        res["combined_all"] = paired(hil_e, pub_d)
        res["combined_holdout"] = paired(hil_e, pub_d, redux)
        for k in ("ensemble_gain", "combined_all", "combined_holdout"):
            res[k]["p_adj"] = min(1.0, 3 * res[k]["p"])  # Bonferroni over three columns
        rows += [dict(algorithm=alg, quantity=k, **v) for k, v in res.items()]
    return pd.DataFrame(rows).drop(columns=["mean_a", "mean_b"])


def placebo(results: Path) -> pd.DataFrame:
    A = load_raw(results / "placebo", ["raw", "raw+raw#2@add"])
    M = A.groupby(["algorithm", "classifier", "arm", "dataset"])["accuracy"].mean() * 100
    rows = []
    for (alg, clf), g in M.groupby(level=[0, 1]):
        raw = g.xs("raw", level="arm").droplevel([0, 1])
        pla = g.xs("raw+raw#2@add", level="arm").droplevel([0, 1])
        rows.append(dict(algorithm=alg, classifier=clf, **paired(pla, raw)))
    t = pd.DataFrame(rows).rename(columns={"mean_a": "placebo", "mean_b": "raw"})
    t["p_holm"] = t.groupby("algorithm")["p"].transform(lambda s: holm(s.to_numpy()))
    return t


def main() -> None:
    repo = Path(__file__).resolve().parents[1]
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--results", type=Path, default=repo / "results")
    ap.add_argument("--bakeoff", type=Path, default=repo / "data" / "bakeoff")
    ap.add_argument("--kgmtp-reference", type=Path, default=None)
    args = ap.parse_args()
    out = args.results / "paper_numbers"
    out.mkdir(parents=True, exist_ok=True)
    redux = read_list(repo, "redux30.txt")
    W = dataset_level(args.results)

    tables = {}
    if args.bakeoff.exists():
        tables["published_check"] = published_check(W, args.bakeoff, args.kgmtp_reference,
                                                    redux)
    else:
        print(f"{args.bakeoff} not found (scripts/download_bakeoff.py): published check "
              "skipped")
    tables["baselines"] = baselines(W)
    tables["selection"] = selection(args.results)
    tables["headroom"] = headroom(W)
    if (args.results / "output/raw").exists():
        tables["interaction"] = interaction(args.results, redux)
    if (args.results / "placebo/raw").exists():
        tables["placebo"] = placebo(args.results)

    with pd.option_context("display.width", 200, "display.max_columns", 30):
        for name, t in tables.items():
            t.to_csv(out / f"{name}.csv", index=False)
            print(f"\n== {name}\n{t.round(3).to_string(index=False)}")
    print(f"\nwritten to {out}")


if __name__ == "__main__":
    main()
