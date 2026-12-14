"""Combinations computed from the output run's saved probabilities (configs/output.toml).

Usage, with ``results/output/proba`` extracted from the Zenodo archive:

    python scripts/analyse_probabilities.py results/output [--across] [--n-jobs 40]

Each task saved, in ``results/output/proba/<algorithm>/<dataset>/resample<k>.npz``:
``<arm>|<model>`` (calibrated test probabilities), ``classes`` and ``y_test``; the tasks
of 61 or 62 datasets per algorithm also saved ``oof|<arm>|<model>`` (out-of-fold
training scores from the calibration folds) and ``y_train``. Combinations that need the
training side (weights, stacking) are computed only for those tasks, the others for
every task.

Combinations, per arm (``default`` and ``alt`` are the algorithm's first two classifiers,
``nb`` its Naive Bayes, ``blocks`` its per-representation models):

- ``avg:default+alt``: equal-weight average (the run's ``ensemble``, recomputed as a
  check) and ``avg:default+alt+nb`` (``ensemble_all``);
- ``wavg:default+alt``: weighted by out-of-fold accuracy to the 4th power, the weighting
  of RDST's ensemble version (convst ``R_DST_Ensemble``, ``a_w=4``);
- ``stack:default+alt`` and ``stack:default+alt+nb``: a multinomial logistic regression
  trained on the calibrated out-of-fold probabilities (the calibration sigmoids are
  refitted on the saved out-of-fold scores, as the run did) and applied to the
  calibrated test probabilities;
- ``avg:blocks`` (the run's ``blocks:<classifier>``, as a check), ``wavg:blocks``
  (RDST Ensemble style) and ``avg:default+alt+blocks``.

With ``--across``, the ``avg:default+alt`` probabilities are also averaged across
algorithms on the same dataset and resample: MultiRocket + Hydra (as in MR-Hydra) and all
six algorithms, once on the published arms and once on the arms with Hilbert.

Writes to ``<output>/summary/``: ``combinations_by_task.csv``,
``combinations_vs_reference.csv`` (each combination against the default classifier and
against ``avg:default+alt``, paired over datasets after averaging over resamples) and
``combinations_summary.md``.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy.stats import wilcoxon
from sklearn.linear_model import LogisticRegression

from tsrep.analysis import _md_table
from tsrep.combination import _apply_sigmoids, _fit_sigmoids

DEFAULT = {"quant": "extratrees", "weasel2": "ridge_weasel", "rdst": "ridge_rdst",
           "hydra": "ridge_hydra"}
ALT = {"quant": "ridge"}
NB = {"rdst": "mixednb_rdst", "weasel2": "multinomialnb", "quant": "gaussiannb"}
WITH_HILBERT = {"multirocket": "default+hilbert", "hydra": "default+hilbert",
                "weasel2": "default+hilbert", "rdst": "raw+diff1+hilbert",
                "quant": "default+hilbert@native", "kgmtp": "published"}
ALGS = ["multirocket", "hydra", "kgmtp", "quant", "rdst", "weasel2"]
TOL = 1e-9


def models_of(alg: str) -> tuple[str, str, str]:
    return (DEFAULT.get(alg, "ridge"), ALT.get(alg, "extratrees50"),
            NB.get(alg, "gaussiannb"))


def _acc(P: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean(P.argmax(axis=1) == y))


def _calibrated_oof(oof: np.ndarray, y: np.ndarray, n_classes: int) -> np.ndarray:
    classes = np.arange(n_classes)
    return _apply_sigmoids(_fit_sigmoids(oof, y, classes), oof)


def _stack(oofs: list[np.ndarray], tests: list[np.ndarray], y_train: np.ndarray,
           n_classes: int) -> np.ndarray:
    Xtr = np.hstack([_calibrated_oof(o, y_train, n_classes) for o in oofs])
    Xte = np.hstack(tests)
    present = np.unique(y_train)
    lr = LogisticRegression(C=1.0, max_iter=2000).fit(Xtr, y_train)
    P = np.zeros((len(Xte), n_classes))
    P[:, present] = lr.predict_proba(Xte)
    return P


def one_task(path: Path) -> list[dict]:
    alg, dataset, resample = path.parts[-3], path.parts[-2], int(path.stem[8:])
    z = np.load(path)
    y = z["y_test"]
    n_classes = len(z["classes"])
    has_oof = "y_train" in z.files and any(k.startswith("oof|") for k in z.files)
    ytr = z["y_train"] if has_oof else None
    d, a, nb = models_of(alg)
    arms = sorted({k.split("|")[0] for k in z.files
                   if "|" in k and not k.startswith("oof|")})
    rows = []

    def add(arm, combo, P):
        rows.append(dict(algorithm=alg, dataset=dataset, resample=resample, arm=arm,
                         combo=combo, accuracy=_acc(P, y), has_oof=has_oof))

    def get(arm, model):
        k = f"{arm}|{model}"
        return z[k].astype(np.float64) if k in z.files else None

    def get_oof(arm, model):
        k = f"oof|{arm}|{model}"
        return z[k].astype(np.float64) if has_oof and k in z.files else None

    for arm in arms:
        P = {m: get(arm, m) for m in (d, a, nb)}
        for m in (d, a, nb):
            if P[m] is not None:
                add(arm, f"single:{m}", P[m])
        if P[d] is not None and P[a] is not None:
            add(arm, "avg:default+alt", (P[d] + P[a]) / 2)
            if P[nb] is not None:
                add(arm, "avg:default+alt+nb", (P[d] + P[a] + P[nb]) / 3)
            oof = {m: get_oof(arm, m) for m in (d, a, nb)}
            if oof[d] is not None and oof[a] is not None:
                w = [np.mean(oof[m].argmax(axis=1) == ytr) ** 4 for m in (d, a)]
                if sum(w) > 0:
                    add(arm, "wavg:default+alt", (w[0] * P[d] + w[1] * P[a]) / sum(w))
                add(arm, "stack:default+alt",
                    _stack([oof[d], oof[a]], [P[d], P[a]], ytr, n_classes))
                if P[nb] is not None and oof[nb] is not None:
                    add(arm, "stack:default+alt+nb",
                        _stack([oof[d], oof[a], oof[nb]], [P[d], P[a], P[nb]], ytr,
                               n_classes))
        block_keys = sorted(k for k in z.files
                            if k.startswith(f"{arm}|block:") and k.endswith(f"|{d}"))
        if block_keys:
            B = [z[k].astype(np.float64) for k in block_keys]
            add(arm, "avg:blocks", np.mean(B, axis=0))
            if P[d] is not None and P[a] is not None:
                add(arm, "avg:default+alt+blocks", np.mean([P[d], P[a], *B], axis=0))
            if has_oof:
                OB = [z.get("oof|" + k) for k in block_keys]
                if all(o is not None for o in OB):
                    w = np.array([np.mean(o.argmax(axis=1) == ytr) ** 4 for o in OB])
                    if w.sum() > 0:
                        add(arm, "wavg:blocks",
                            np.tensordot(w / w.sum(), np.array(B), axes=1))
    return rows


def across_algorithms(root: Path, datasets, resamples) -> list[dict]:
    """Average of each algorithm's avg:default+alt across algorithms."""
    rows = []
    groups = {"multirocket+hydra": ["multirocket", "hydra"], "all six": ALGS}
    for ds in datasets:
        for k in resamples:
            files = {a: root / "proba" / a / ds / f"resample{k}.npz" for a in ALGS}
            if not all(f.exists() for f in files.values()):
                continue
            zs = {a: np.load(f) for a, f in files.items()}
            y = zs[ALGS[0]]["y_test"]
            for setting in ("published", "with Hilbert"):
                probs = {}
                for a, z in zs.items():
                    arm = "published" if setting == "published" else WITH_HILBERT[a]
                    d, alt, _ = models_of(a)
                    pd_, pa = f"{arm}|{d}", f"{arm}|{alt}"
                    if pd_ in z.files and pa in z.files:
                        probs[a] = (z[pd_].astype(float) + z[pa].astype(float)) / 2
                for name, members in groups.items():
                    if all(m in probs for m in members):
                        P = np.mean([probs[m] for m in members], axis=0)
                        rows.append(dict(algorithm=f"across: {name}", dataset=ds,
                                         resample=k, arm=setting, combo="avg",
                                         accuracy=_acc(P, y), has_oof=False))
    return rows


def paired(d: pd.Series) -> dict:
    d = d.dropna()
    nz = d[d.abs() > TOL]
    return dict(n=len(d), mean_delta=d.mean(), wins=int((d > TOL).sum()),
                losses=int((d < -TOL).sum()),
                p=wilcoxon(nz).pvalue if len(nz) > 1 else np.nan)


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


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("root", type=Path)
    ap.add_argument("--across", action="store_true")
    ap.add_argument("--n-jobs", type=int, default=1)
    args = ap.parse_args()
    out = args.root / "summary"
    out.mkdir(parents=True, exist_ok=True)
    files = sorted((args.root / "proba").rglob("resample*.npz"))
    if not files:
        raise SystemExit(f"no probability files under {args.root / 'proba'}")
    rows = Parallel(n_jobs=args.n_jobs, batch_size=8)(delayed(one_task)(f) for f in files)
    df = pd.DataFrame([r for task in rows for r in task])
    if args.across:
        df = pd.concat([df, pd.DataFrame(across_algorithms(
            args.root, sorted(df["dataset"].unique()),
            sorted(df["resample"].unique())))], ignore_index=True)
    df.to_csv(out / "combinations_by_task.csv", index=False)

    # Dataset level, then paired comparisons.
    A = df.groupby(["algorithm", "arm", "combo", "dataset"])["accuracy"].mean() * 100
    comp = []
    for alg in [a for a in ALGS if a in A.index.get_level_values(0)]:
        d = models_of(alg)[0]
        res = []
        for arm in A.loc[alg].index.get_level_values(0).unique():
            g = A.loc[(alg, arm)]
            combos = g.index.get_level_values(0).unique()
            for c in combos:
                if c.startswith("single:"):
                    continue
                for ref in (f"single:{d}", "avg:default+alt"):
                    if ref in combos and ref != c:
                        res.append(dict(algorithm=alg, arm=arm, combo=c, reference=ref,
                                        **paired(g.loc[c] - g.loc[ref])))
        for r, p in zip(res, holm([x["p"] for x in res]), strict=True):
            r["p_holm"] = p
        comp += res
    across = [a for a in A.index.get_level_values(0).unique() if a.startswith("across")]
    for name in across:
        g = A.loc[name]
        if {"published", "with Hilbert"} <= set(g.index.get_level_values(0)):
            r = dict(algorithm=name, arm="with Hilbert", combo="avg",
                     reference="published", **paired(g.loc[("with Hilbert", "avg")]
                                                     - g.loc[("published", "avg")]))
            r["p_holm"] = r["p"]
            comp.append(r)
    comp = pd.DataFrame(comp)
    comp.to_csv(out / "combinations_vs_reference.csv", index=False)

    n_oof = df.loc[df["has_oof"], "dataset"].nunique()
    means = A.groupby(["algorithm", "arm", "combo"]).mean().unstack().round(2)
    lines = ["# Combinations from the saved probabilities", "",
             f"{len(files)} task files; combinations needing the training side "
             f"(wavg, stack) cover {n_oof} datasets. Differences in accuracy points, "
             "each on the datasets where both sides exist; Holm correction within each "
             "algorithm.", "",
             "## Mean accuracy per combination", "", _md_table(means.reset_index()), "",
             "## Against the default classifier and the equal-weight ensemble", "",
             _md_table(comp.round(4)), ""]
    (out / "combinations_summary.md").write_text("\n".join(lines))
    print(f"summary written to {out}")


if __name__ == "__main__":
    main()
