import numpy as np
import pytest

from tsrep.cores import QuantCore
from tsrep.representations import get_representation

RNG = np.random.default_rng(0)


def test_quant_budget_subsamples_features():
    X = RNG.normal(size=(5, 1, 120))
    full = QuantCore().fit(X).transform(X)
    core = QuantCore(budget=50, random_state=3).fit(X)
    sub = core.transform(X)
    assert sub.shape == (5, 50) and full.shape[1] > 50
    np.testing.assert_allclose(sub, full[:, core.keep_])


def test_quant_core_equals_own_quant_per_representation():
    from tsrep.impl.quant import QuantTransformer

    X = RNG.normal(size=(6, 1, 77))
    ref = QuantTransformer().fit(X).transform(X)
    ours = np.hstack([
        QuantCore().fit(R).transform(R)
        for R in (get_representation(n)(X)
                  for n in ("raw", "diff1_smooth", "diff2", "fft_abs"))
    ])
    np.testing.assert_allclose(ours, ref, rtol=1e-6, atol=1e-6)


def test_own_quant_matches_aeon_reference():
    pytest.importorskip("torch")
    from aeon.transformations.collection.interval_based import QUANTTransformer

    from tsrep.impl.quant import QuantTransformer

    X = RNG.normal(size=(6, 1, 77))
    ref = QUANTTransformer().fit(X).transform(X)
    ours = QuantTransformer().fit(X).transform(X)
    np.testing.assert_allclose(ours, ref, rtol=1e-4, atol=1e-4)


def test_sparse_scaler_matches_definition():
    from tsrep.cores import SparseScaler

    Z = np.abs(RNG.normal(size=(20, 5)))
    Z[:5, 0] = 0
    out = SparseScaler().fit(Z).transform(Z)
    S = np.sqrt(Z)
    eps = (S == 0).mean(0) ** 4 + 1e-8
    expected = (S - S.mean(0)) / (S.std(0, ddof=1) + eps) * (S != 0)
    np.testing.assert_allclose(out, expected, rtol=1e-5, atol=1e-6)


def test_hydra_core_shapes_and_determinism():
    pytest.importorskip("torch")
    from tsrep.cores import HydraCore

    X = RNG.normal(size=(6, 1, 100))
    a = HydraCore(budget=4, random_state=1).fit(X).transform(X)
    b = HydraCore(budget=4, random_state=1).fit(X).transform(X)
    c = HydraCore(budget=4, random_state=2).fit(X).transform(X)
    n_dilations = int(np.log2(99 / 8)) + 1
    assert a.shape == (6, 2 * 8 * 4 * n_dilations)
    np.testing.assert_array_equal(a, b)
    assert not np.array_equal(a, c)


def test_kgmtp_core_equals_own_kgmtp_branches():
    """Three KG-MTP cores (raw, Hilbert, difference) reproduce the own KGMTP class when
    they use the same random draws, up to the float32 rounding KGMTP applies to the
    Hilbert transform."""
    from tsrep.cores import KGMTPCore
    from tsrep.impl.kg_mtp import KGMTP, _KGMTPBranch

    X = RNG.normal(size=(10, 1, 64))
    ref = KGMTP(num_features=3_000, random_state=0).fit_transform(X)

    rng = np.random.default_rng(0)
    x = X[:, 0]
    reps = [x, -np.imag(__import__("scipy").signal.hilbert(x, axis=1))
            .astype(np.float32).astype(np.float64), np.diff(x, 1)]
    branches = [_KGMTPBranch(1_000).fit(np.ascontiguousarray(r), rng) for r in reps]
    pooled = np.hstack([b.transform(np.ascontiguousarray(r))[0]
                        for b, r in zip(branches, reps, strict=True)])
    assert ref.shape[1] > pooled.shape[1]
    np.testing.assert_allclose(ref[:, : pooled.shape[1]], pooled, rtol=1e-5, atol=1e-5)

    core = KGMTPCore(budget=1_000, random_state=1).fit(X)
    Z = core.transform(X)
    assert Z.shape[0] == 10 and np.isfinite(Z).all()
