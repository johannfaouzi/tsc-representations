import numpy as np
import pytest

from tsrep.representations import REPRESENTATIONS, get_representation, pad_to_length

RNG = np.random.default_rng(0)
X = RNG.normal(size=(4, 2, 64))


@pytest.mark.parametrize("name", list(REPRESENTATIONS))
def test_shapes_and_finite(name):
    Z = get_representation(name)(X)
    assert Z.ndim == 3 and Z.shape[:2] == X.shape[:2]
    assert Z.shape[-1] >= 1
    assert np.isfinite(Z).all()


@pytest.mark.parametrize("name", [n for n, r in REPRESENTATIONS.items() if r.linear])
def test_linear_representations_are_linear(name):
    r = get_representation(name)
    Y = RNG.normal(size=X.shape)
    np.testing.assert_allclose(r(2.0 * X - 3.0 * Y), 2.0 * r(X) - 3.0 * r(Y),
                               atol=1e-9)


def test_lengths():
    m = X.shape[-1]
    assert get_representation("diff1")(X).shape[-1] == m - 1
    assert get_representation("diff1_smooth")(X).shape[-1] == m - 1
    assert get_representation("diff2")(X).shape[-1] == m - 2
    assert get_representation("fft_abs")(X).shape[-1] == m // 2 + 1
    assert get_representation("acf")(X).shape[-1] == m // 2
    assert get_representation("haar")(X[..., :50]).shape[-1] == 64


def test_hilbert_of_cosine_is_minus_sine_with_kgmtp_sign():
    t = np.arange(256)
    x = np.cos(2 * np.pi * 8 * t / 256)[None, None, :]
    h = get_representation("hilbert")(x)[0, 0]
    np.testing.assert_allclose(h, -np.sin(2 * np.pi * 8 * t / 256), atol=1e-10)


def test_direct_hilbert_agrees_with_fft_away_from_edges():
    t = np.arange(1024)
    x = np.cos(2 * np.pi * 20 * t / 1024)[None, None, :]
    fft_h = -get_representation("hilbert")(x)[0, 0]  # undo KG-MTP's sign
    direct = get_representation("hilbert_direct")(x)[0, 0]
    mid = slice(256, 768)
    assert np.max(np.abs(direct[mid] - fft_h[mid])) < 0.05


def test_envelope_recovers_amplitude():
    t = np.arange(512)
    amp = 1.0 + 0.5 * np.sin(2 * np.pi * 2 * t / 512)
    x = (amp * np.cos(2 * np.pi * 64 * t / 512))[None, None, :]
    env = get_representation("envelope")(x)[0, 0]
    assert np.max(np.abs(env[64:-64] - amp[64:-64])) < 0.05


def test_diff1_smooth_matches_quant_definition():
    x = RNG.normal(size=(1, 1, 30))
    d = np.diff(x[0, 0])
    p = np.concatenate([[d[0]] * 2, d, [d[-1]] * 2])
    expected = np.convolve(p, np.ones(5) / 5, mode="valid")
    np.testing.assert_allclose(get_representation("diff1_smooth")(x)[0, 0], expected)


def test_haar_preserves_energy():
    x = RNG.normal(size=(3, 1, 128))
    h = get_representation("haar")(x)
    np.testing.assert_allclose((h**2).sum(-1), (x**2).sum(-1))


def test_ar_recovers_ar2_coefficients():
    rng = np.random.default_rng(1)
    n, phi = 5000, (0.6, -0.3)
    s = np.zeros(n)
    e = rng.normal(size=n)
    for i in range(2, n):
        s[i] = phi[0] * s[i - 1] + phi[1] * s[i - 2] + e[i]
    a = get_representation("ar")(s[None, None, :])[0, 0]
    np.testing.assert_allclose(a[:2], phi, atol=0.05)
    assert np.max(np.abs(a[2:])) < 0.05


def test_pad_to_length():
    assert pad_to_length(X, 10).shape == X.shape
    Z = pad_to_length(X[..., :5], 9)
    assert Z.shape[-1] == 9 and np.all(Z[..., 5:] == Z[..., 4:5])


# Hilbert mechanism variants --------------------------------------------------------------
def _cosine(m=256, cycles=8):
    t = np.arange(m)
    return np.cos(2 * np.pi * cycles * t / m)[None, None, :], t


def test_allpass_keeps_magnitude_spectrum_and_is_shared():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(4, 1, 101))
    Y = get_representation("allpass_random")(X)
    np.testing.assert_allclose(np.abs(np.fft.rfft(Y, axis=-1)),
                               np.abs(np.fft.rfft(X, axis=-1)), atol=1e-9)
    # one filter per length: linear, so the transform of a sum is the sum of transforms
    np.testing.assert_allclose(get_representation("allpass_random")(X[:1] + X[1:2]),
                               Y[:1] + Y[1:2], atol=1e-9)


def test_local_hilbert_matches_full_one_inside_the_series():
    x, _ = _cosine()
    full = get_representation("hilbert")(x)[0, 0, 20:-20]
    for name in ["hilbert_fir4", "hilbert_fir16"]:
        local = get_representation(name)(x)[0, 0, 20:-20]
        assert local.shape == full.shape
        assert np.corrcoef(local, full)[0, 1] > 0.999  # same phase and sign


def test_phase45_and_analytic_signal_parts():
    x, t = _cosine()
    w = 2 * np.pi * 8 * t / 256
    h = get_representation("hilbert")(x)[0, 0]
    p45 = get_representation("phase45")(x)[0, 0]
    # halfway between the series and its Hilbert transform
    np.testing.assert_allclose(p45, (x[0, 0] + h) / np.sqrt(2), atol=1e-9)
    assert np.corrcoef(p45, np.cos(w + np.pi / 4))[0, 1] > 0.999
    np.testing.assert_allclose(get_representation("phase_cos")(x)[0, 0], np.cos(w),
                               atol=1e-6)
    f = get_representation("inst_freq")(x)[0, 0]
    assert f.shape == (255,) and np.median(f) == pytest.approx(8 / 256, abs=1e-4)
