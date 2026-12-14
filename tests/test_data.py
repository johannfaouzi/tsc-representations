from pathlib import Path

import numpy as np
import pytest

from tsrep.data import check_dataset, load_dataset, resample, resolve_dataset_files

HEADER = ("@problemName {name}\n@univariate true\n@equalLength {eq}\n"
          "@classLabel true 0 1\n@data\n")


def _write_ts(path: Path, name: str, rows: list[list[float | str]], labels, eq=True):
    body = "".join(",".join(map(str, r)) + f":{c}\n"
                   for r, c in zip(rows, labels, strict=True))
    path.write_text(HEADER.format(name=name, eq=str(eq).lower()) + body)


@pytest.fixture
def data(tmp_path):
    root = tmp_path / "datasets"
    rng = np.random.default_rng(0)
    # Plain equal-length dataset: 4 train, 6 test cases of length 8.
    d = root / "Plain"
    d.mkdir(parents=True)
    tr = rng.normal(size=(4, 8)).round(3).tolist()
    te = rng.normal(size=(6, 8)).round(3).tolist()
    _write_ts(d / "Plain_TRAIN.ts", "Plain", tr, [0, 1, 0, 1])
    _write_ts(d / "Plain_TEST.ts", "Plain", te, [0, 1, 0, 1, 0, 1])
    # Unequal-length original with an equal-length variant.
    d = root / "Ragged"
    d.mkdir()
    _write_ts(d / "Ragged_TRAIN.ts", "Ragged", [[1, 2, 3], [1, 2]], [0, 1], eq=False)
    _write_ts(d / "Ragged_TEST.ts", "Ragged", [[1, 2], [1, 2, 3, 4]], [0, 1], eq=False)
    _write_ts(d / "Ragged_eq_TRAIN.ts", "Ragged", [[1, 2, 3, 0], [1, 2, 0, 0]], [0, 1])
    _write_ts(d / "Ragged_eq_TEST.ts", "Ragged", [[1, 2, 0, 0], [1, 2, 3, 4]], [0, 1])
    # tsml-eval style indices for Plain: resample 1 swaps train and part of test.
    idx = tmp_path / "PythonResampleIndices" / "Plain"
    idx.mkdir(parents=True)
    (idx / "resample0Indices_TRAIN.txt").write_text("0\n1\n2\n3\n")
    (idx / "resample0Indices_TEST.txt").write_text("4\n5\n6\n7\n8\n9\n")
    (idx / "resample1Indices_TRAIN.txt").write_text("9\n4\n2\n7\n")
    (idx / "resample1Indices_TEST.txt").write_text("0\n1\n3\n5\n6\n8\n")
    (idx / "resample2Indices_TRAIN.txt").write_text("0\n1\n2\n3\n")
    (idx / "resample2Indices_TEST.txt").write_text("3\n5\n6\n7\n8\n9\n")  # overlaps train
    return root, tmp_path / "PythonResampleIndices", np.array(tr + te)


def test_variant_resolution(data):
    root, _, _ = data
    assert [c[0] for c in resolve_dataset_files(root, "Ragged")] == ["Ragged", "Ragged_eq"]
    ds = load_dataset("Ragged", root)
    assert ds.file_stem == "Ragged_eq" and ds.X_train.shape == (2, 1, 4)
    assert load_dataset("Plain", root).file_stem == "Plain"
    with pytest.raises(FileNotFoundError):
        load_dataset("Missing", root)


def test_resample_from_indices(data):
    root, idx, X_all = data
    ds = load_dataset("Plain", root)
    Xtr, ytr, Xte, yte = resample(ds, 0, idx)
    np.testing.assert_allclose(Xtr[:, 0], X_all[:4])
    Xtr, ytr, Xte, yte = resample(ds, 1, idx)
    np.testing.assert_allclose(Xtr[:, 0], X_all[[9, 4, 2, 7]])
    np.testing.assert_allclose(Xte[:, 0], X_all[[0, 1, 3, 5, 6, 8]])
    with pytest.raises(ValueError, match="partition"):
        resample(ds, 2, idx)
    with pytest.raises(FileNotFoundError):
        resample(ds, 5, idx)


def test_check_dataset_reports_instead_of_raising(data):
    root, idx, _ = data
    assert check_dataset("Plain", root, idx, [0, 1])["status"] == "ok"
    bad = check_dataset("Plain", root, idx, [0, 1, 2])
    assert bad["status"] == "error" and "partition" in bad["problem"]
