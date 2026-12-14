"""Training-set properties of each dataset, used in Section 5.3, Section 5.5 and Appendix G.

Usage, from the repository root:

    python scripts/dataset_properties.py                    # writes results/full/...
    python scripts/dataset_properties.py --compare OLD.csv  # also reports the changes

Each property is computed on every series of the default training set, as loaded by
``tsrep.data.load_dataset`` (so on the equal-length or no-missing-values variant that
the classifiers see), and averaged over the series:

- spectral entropy: Shannon entropy of the normalized power spectrum of the
  z-normalized series, without the zero frequency, divided by log K, where K is the
  number of non-zero frequencies (0: one frequency, 1: white noise);
- low-frequency power: share of the power (z-normalized series, without the zero
  frequency) in the lowest ceil(0.05 K) frequencies;
- roughness: var(diff(x)) / var(x), on the raw series (about 2 for white noise, close to
  0 for smooth series);
- trend R^2: R^2 of the least-squares line of the z-normalized series on time.

Constant series (zero variance) are left out of the averages.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tsrep.data import read_dataset_list  # noqa: E402

DATA_DIR = "datasets"
LISTS = ["configs/dataset_lists/ucr112.txt", "configs/dataset_lists/redux30.txt"]
OUT = Path("results/full/dataset_properties.csv")
PROPS = ["spectral_entropy", "low_freq_power", "roughness", "trend_r2"]


def properties(X: np.ndarray) -> dict:
    """The four properties of a set of equal-length series, shape (n, m)."""
    X = np.asarray(X, dtype=np.float64)
    sd = X.std(axis=1)
    X = X[sd > 0]
    m = X.shape[1]
    Z = (X - X.mean(axis=1, keepdims=True)) / X.std(axis=1, keepdims=True)

    P = np.abs(np.fft.rfft(Z, axis=1))[:, 1:] ** 2  # power without the zero frequency
    K = P.shape[1]
    p = P / P.sum(axis=1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        h = -np.where(p > 0, p * np.log(p), 0.0).sum(axis=1)
    entropy = h / np.log(K) if K > 1 else np.zeros(len(Z))
    low = P[:, :int(np.ceil(0.05 * K))].sum(axis=1) / P.sum(axis=1)

    rough = np.var(np.diff(X, axis=1), axis=1) / np.var(X, axis=1)

    t = np.arange(m) - (m - 1) / 2
    beta = Z @ t / (t @ t)
    r2 = 1 - (Z - beta[:, None] * t).var(axis=1) / Z.var(axis=1)

    return dict(spectral_entropy=entropy.mean(), low_freq_power=low.mean(),
                roughness=rough.mean(), trend_r2=r2.mean())


def _load(name: str):
    try:
        from tsrep.data import load_dataset
        ds = load_dataset(name, DATA_DIR)
        return ds.X_train, ds.y_train
    except ImportError:  # no aeon: minimal reader, same variant order as load_dataset
        return _load_without_aeon(name)


def _read_ts(path: Path):
    X, y, data = [], [], False
    for line in path.read_text(errors="replace").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.lower().startswith("@data"):
            data = True
            continue
        if data:
            *dims, label = line.split(":")
            X.append([np.nan if v in ("?", "NaN", "nan") else float(v)
                      for v in dims[0].split(",")])
            y.append(label)
    lengths = {len(x) for x in X}
    return (np.array(X) if len(lengths) == 1 else None), np.array(y)


def _load_without_aeon(name: str):
    folder = Path(DATA_DIR) / name
    for suffix in ("", "_eq", "_nmv"):
        tr, te = folder / f"{name}{suffix}_TRAIN.ts", folder / f"{name}{suffix}_TEST.ts"
        if not (tr.exists() and te.exists()):
            continue
        X, y = _read_ts(tr)
        Xt, _ = _read_ts(te)
        ok = X is not None and Xt is not None
        if ok and np.isfinite(X).all() and np.isfinite(Xt).all():
            return X[:, None, :], y
    raise ValueError(f"{name}: no equal-length variant without missing values")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--compare", help="earlier dataset_properties.csv to compare with")
    ap.add_argument("--datasets", nargs="*", help="only these datasets (for checks)")
    args = ap.parse_args()

    names = args.datasets or [n for f in LISTS for n in read_dataset_list(f)]
    rows = []
    for name in names:
        X, y = _load(name)
        X2 = X.reshape(len(X), -1)
        rows.append(dict(dataset=name, n_train=len(X2), length=X2.shape[1],
                         n_classes=len(np.unique(y)), **properties(X2)))
    df = pd.DataFrame(rows).round(4)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    print(f"{len(df)} datasets written to {out}")

    if args.compare:
        old = pd.read_csv(args.compare).set_index("dataset")
        new = df.set_index("dataset")
        common = new.index.intersection(old.index)
        diff = (new.loc[common, PROPS] - old.loc[common, PROPS]).abs()
        changed = diff[(diff > 1e-3).any(axis=1)].index
        print(f"{len(common) - len(changed)} datasets unchanged (within 1e-3), "
              f"{len(changed)} changed:")
        cols = ["length", *PROPS]
        print(pd.concat({"old": old.loc[changed, cols], "new": new.loc[changed, cols]},
                        axis=1).round(3).to_string())


if __name__ == "__main__":
    main()
