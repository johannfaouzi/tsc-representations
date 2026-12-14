"""Classifier settings per algorithm."""

import numpy as np

from tsrep.algorithms import get_algorithm
from tsrep.classifiers import make_classifier


def test_default_classifiers_follow_aeon():
    expected = {"weasel2": "ridge_weasel", "rdst": "ridge_rdst", "hydra": "ridge_hydra",
                "multirocket": "ridge", "kgmtp": "ridge", "quant": "extratrees"}
    for name, clf in expected.items():
        assert get_algorithm(name).default_classifier == clf


def test_ridge_weasel_matches_aeon_weasel_v2_classifier():
    """Same predictions as the RidgeClassifierCV that aeon's WEASEL_V2 fits on its words."""
    from sklearn.linear_model import RidgeClassifierCV

    rng = np.random.default_rng(0)
    Z = rng.poisson(1.0, size=(60, 300)).astype(np.float64)
    y = np.repeat([0, 1, 2], 20)
    Z[y == 1, :20] += 2
    Z[y == 2, 20:40] += 2
    ours = make_classifier("ridge_weasel").fit(Z, y)
    ref = RidgeClassifierCV(alphas=np.logspace(-1, 5, 10)).fit(Z.astype(np.float32), y)
    assert ours[-1].alpha_ == ref.alpha_
    np.testing.assert_array_equal(ours.predict(Z), ref.predict(Z.astype(np.float32)))
    assert not hasattr(ours, "predict_proba")  # scored by its decision function


def _toy(seed=0, n=60, p=300):
    rng = np.random.default_rng(seed)
    Z = rng.poisson(1.0, size=(n, p)).astype(np.float64)
    y = np.repeat([0, 1, 2], n // 3)
    Z[y == 1, :20] += 2
    Z[y == 2, 20:40] += 2
    return Z, y


def test_ridge_rdst_matches_aeon_rdst_classifier():
    """Same predictions as the pipeline that aeon's RDSTClassifier fits on its features."""
    from sklearn.linear_model import RidgeClassifierCV
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    Z, y = _toy(1)
    ours = make_classifier("ridge_rdst").fit(Z, y)
    ref = make_pipeline(StandardScaler(with_mean=True),
                        RidgeClassifierCV(alphas=np.logspace(-4, 4, 20))).fit(Z, y)
    assert ours[-1].alpha_ == ref[-1].alpha_
    np.testing.assert_array_equal(ours.predict(Z), ref.predict(Z))


def test_ridge_hydra_matches_aeon_hydra_classifier():
    """Our Hydra core (sparse scaler) followed by ``ridge_hydra`` gives the same
    predictions as aeon's HydraClassifier pipeline (_SparseScaler and ridge) on the
    same counts."""
    import pytest

    torch = pytest.importorskip("torch")
    from aeon.classification.convolution_based._hydra import _SparseScaler
    from sklearn.linear_model import RidgeClassifierCV

    from tsrep.cores import SparseScaler

    Z, y = _toy(2)
    Z[:, ::7] = 0  # Hydra counts have many zeros
    ours = make_classifier("ridge_hydra").fit(SparseScaler().fit(Z).transform(Z), y)
    aeon_scaler = _SparseScaler()
    Zt = torch.as_tensor(Z, dtype=torch.float32)
    aeon_scaler.fit(Zt)
    Za = aeon_scaler.transform(Zt).numpy()
    ref = RidgeClassifierCV(alphas=np.logspace(-3, 3, 10)).fit(Za, y)
    assert ours[-1].alpha_ == ref.alpha_
    np.testing.assert_allclose(SparseScaler().fit(Z).transform(Z), Za, atol=1e-5)
    np.testing.assert_array_equal(ours.predict(SparseScaler().fit(Z).transform(Z)),
                                  ref.predict(Za))
