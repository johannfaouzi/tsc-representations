"""Dataset loading and train/test resampling.

Datasets are read from ``<data_dir>/<Name>/<file>_TRAIN.ts`` and ``_TEST.ts``. For the
bake off redux datasets that are unequal-length or have missing values in their
original form, the equal-length (``_eq``) or no-missing-values (``_nmv``) variant in the
same folder is used, as in the bake off redux.

Resamples are taken from tsml-eval's ``PythonResampleIndices`` files when a resample
directory is configured: ``<resample_dir>/<Name>/resample<k>Indices_TRAIN.txt`` and
``_TEST.txt`` hold indices into the default train set followed by the default test set.
Without such a directory, a seeded stratified resample is used instead.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np

__all__ = [
    "Dataset",
    "load_dataset",
    "resolve_dataset_files",
    "load_resample_indices",
    "resample",
    "stratified_resample",
    "read_dataset_list",
    "VARIANT_SUFFIXES",
    "check_dataset",
]

VARIANT_SUFFIXES = ("", "_eq", "_nmv")


@dataclass
class Dataset:
    name: str
    file_stem: str  # e.g. "AllGestureWiimoteX_eq"
    X_train: np.ndarray
    y_train: np.ndarray
    X_test: np.ndarray
    y_test: np.ndarray


def read_dataset_list(path: str | Path) -> list[str]:
    """Read one dataset name per line; blank lines and ``#`` comments are ignored."""
    names = []
    for line in Path(path).read_text().splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            names.append(line)
    return names


def resolve_dataset_files(data_dir: str | Path, name: str) -> list[tuple[str, Path, Path]]:
    """Candidate ``(stem, train_file, test_file)`` triples, in order of preference."""
    folder = Path(data_dir) / name
    out = []
    for suffix in VARIANT_SUFFIXES:
        stem = f"{name}{suffix}"
        tr, te = folder / f"{stem}_TRAIN.ts", folder / f"{stem}_TEST.ts"
        if tr.exists() and te.exists():
            out.append((stem, tr, te))
    return out


def _usable(X) -> bool:
    return isinstance(X, np.ndarray) and X.ndim == 3 and np.isfinite(X).all()


def load_dataset(name: str, data_dir: str | Path | None = None) -> Dataset:
    """Load the default train/test split of an equal-length dataset without missing
    values. With ``data_dir``, the first usable variant (``""``, ``_eq``, ``_nmv``) is
    taken; otherwise aeon's bundled data or download is used."""
    from aeon.datasets import load_classification, load_from_ts_file

    if data_dir is not None:
        candidates = resolve_dataset_files(data_dir, name)
        if not candidates:
            raise FileNotFoundError(f"{name}: no <stem>_TRAIN.ts/_TEST.ts under "
                                    f"{Path(data_dir) / name}")
        for stem, tr, te in candidates:
            X_train, y_train = load_from_ts_file(str(tr))
            X_test, y_test = load_from_ts_file(str(te))
            if _usable(X_train) and _usable(X_test):
                return Dataset(name, stem, X_train.astype(np.float64), np.asarray(y_train),
                               X_test.astype(np.float64), np.asarray(y_test))
        raise ValueError(f"{name}: no equal-length variant without missing values among "
                         f"{[c[0] for c in candidates]}")
    X_train, y_train = load_classification(name, split="train")
    X_test, y_test = load_classification(name, split="test")
    if not (_usable(X_train) and _usable(X_test)):
        raise ValueError(f"{name}: unequal-length series or missing values")
    return Dataset(name, name, X_train.astype(np.float64), np.asarray(y_train),
                   X_test.astype(np.float64), np.asarray(y_test))


def load_resample_indices(resample_dir: str | Path, name: str, resample_id: int):
    """Train and test indices of one tsml-eval resample."""
    folder = Path(resample_dir) / name
    out = []
    for split in ("TRAIN", "TEST"):
        f = folder / f"resample{resample_id}Indices_{split}.txt"
        if not f.exists():
            raise FileNotFoundError(f"missing resample file {f}")
        out.append(np.loadtxt(f, dtype=np.int64, ndmin=1))
    return out[0], out[1]


def resample(ds: Dataset, resample_id: int, resample_dir: str | Path | None = None):
    """Return ``X_train, y_train, X_test, y_test`` for one resample.

    With ``resample_dir``, tsml-eval's indices are applied to the default train set
    followed by the default test set; the indices must form a partition of all cases.
    Without it, :func:`stratified_resample` is used.
    """
    if resample_dir is None:
        return stratified_resample(ds.X_train, ds.y_train, ds.X_test, ds.y_test,
                                   resample_id)
    tr, te = load_resample_indices(resample_dir, ds.name, resample_id)
    X = np.concatenate([ds.X_train, ds.X_test])
    y = np.concatenate([ds.y_train, ds.y_test])
    n = len(y)
    if (len(tr) + len(te) != n or np.intersect1d(tr, te).size
            or tr.min(initial=0) < 0 or max(tr.max(initial=0), te.max(initial=0)) >= n):
        raise ValueError(f"{ds.name} resample {resample_id}: indices do not partition the "
                         f"{n} cases")
    return X[tr], y[tr], X[te], y[te]


def stratified_resample(X_train, y_train, X_test, y_test, resample_id: int):
    """Seeded stratified resample, used only when no tsml-eval indices are available.

    ``resample_id = 0`` returns the default split. Otherwise train and test are pooled
    and, for each class, as many cases as the original training set holds are drawn
    without replacement into the new training set, using
    ``numpy.random.RandomState(resample_id)``. This does not reproduce tsml-eval's
    splits.
    """
    if resample_id == 0:
        return X_train, y_train, X_test, y_test
    rng = np.random.RandomState(resample_id)
    X = np.concatenate([X_train, X_test])
    y = np.concatenate([y_train, y_test])
    classes, train_counts = np.unique(y_train, return_counts=True)
    train_idx = []
    for c, k in zip(classes, train_counts, strict=True):
        pool = np.flatnonzero(y == c)
        train_idx.append(rng.choice(pool, size=k, replace=False))
    train_idx = np.sort(np.concatenate(train_idx))
    mask = np.zeros(len(y), dtype=bool)
    mask[train_idx] = True
    return X[mask], y[mask], X[~mask], y[~mask]


def check_dataset(name: str, data_dir: str | Path, resample_dir: str | Path | None,
                  resamples: list[int]) -> dict:
    """Load a dataset and every requested resample; report problems instead of raising."""
    row = {"dataset": name, "status": "ok", "file": "", "n_train": None, "n_test": None,
           "length": None, "n_classes": None, "problem": ""}
    try:
        ds = load_dataset(name, data_dir)
        row.update(file=ds.file_stem, n_train=len(ds.y_train), n_test=len(ds.y_test),
                   length=ds.X_train.shape[-1],
                   n_classes=len(np.unique(np.concatenate([ds.y_train, ds.y_test]))))
        for k in resamples:
            _, ytr, _, _ = resample(ds, k, resample_dir)
            if len(np.unique(ytr)) < 2:
                raise ValueError(f"resample {k}: fewer than 2 classes in train")
    except Exception as e:
        row.update(status="error", problem=f"{type(e).__name__}: {e}")
    return row
