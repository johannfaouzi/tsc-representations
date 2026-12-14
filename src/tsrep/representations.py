"""Series-to-series input representations.

Every representation maps a collection of shape ``(n_cases, n_channels, n_timepoints)``
to a collection of shape ``(n_cases, n_channels, n_timepoints')``. Each one is applied
independently to every series; none of them is fitted on the training data.

Representations are grouped into linear filters (``linear=True``) and nonlinear
transforms, because the comparison of algorithm groups (Section 5.3 of the paper)
depends on that split: a linear filter applied before a convolution is equivalent to a
different kernel applied to the raw series, a nonlinear transform is not.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np
from scipy.linalg import solve_toeplitz
from scipy.signal import fftconvolve, hilbert

__all__ = [
    "Representation",
    "REPRESENTATIONS",
    "get_representation",
    "list_representations",
    "pad_to_length",
]


@dataclass(frozen=True)
class Representation:
    """A named series-to-series transform."""

    name: str
    func: Callable[[np.ndarray], np.ndarray]
    linear: bool
    description: str

    def __call__(self, X: np.ndarray) -> np.ndarray:
        X = np.asarray(X, dtype=np.float64)
        if X.ndim != 3:
            raise ValueError(f"expected a 3D array, got shape {X.shape}")
        out = self.func(X)
        return np.ascontiguousarray(np.nan_to_num(out, nan=0.0, posinf=0.0, neginf=0.0))


# --------------------------------------------------------------------------------------
# Linear filters
# --------------------------------------------------------------------------------------
def _raw(X: np.ndarray) -> np.ndarray:
    return X.copy()


def _diff1(X: np.ndarray) -> np.ndarray:
    return np.diff(X, n=1, axis=-1)


def _diff1_smooth(X: np.ndarray, window: int = 5) -> np.ndarray:
    """First difference smoothed by a 5-point moving average, exactly as in QUANT.

    QUANT pads the difference by two replicated values on each side, then average-pools
    with a window of 5 and stride 1, so the output keeps the difference's length.
    """
    d = np.diff(X, n=1, axis=-1)
    half = window // 2
    p = np.pad(d, [(0, 0), (0, 0), (half, half)], mode="edge")
    c = np.cumsum(np.pad(p, [(0, 0), (0, 0), (1, 0)]), axis=-1)
    return (c[..., window:] - c[..., :-window]) / window


def _diff2(X: np.ndarray) -> np.ndarray:
    return np.diff(X, n=2, axis=-1)


def _hilbert(X: np.ndarray) -> np.ndarray:
    """Hilbert quadrature, FFT-based, with KG-MTP's sign convention.

    ``-scipy.signal.hilbert(X).imag``, which equals ``scipy.fftpack.hilbert(X)`` as
    used by the official KG-MTP code (checked to machine precision).
    ``scipy.signal.hilbert`` returns the analytic signal, whose imaginary part is the
    Hilbert transform; it assumes periodicity, so every output value depends on the
    whole series.
    """
    return -np.imag(hilbert(X, axis=-1))


def _hilbert_direct(X: np.ndarray) -> np.ndarray:
    """Hilbert transform by the direct sum printed in the KG-MTP and FT-FVC papers.

    ``H(x)[k] = (1 / pi) * sum_{t != k} x[t] / (k - t)``, a convolution of the series
    with ``h[n] = 1 / (pi * n)`` (``h[0] = 0``) without periodic wrap-around. Used as a
    sensitivity check against the FFT-based definition.
    """
    m = X.shape[-1]
    n = np.arange(-(m - 1), m, dtype=np.float64)
    h = np.zeros_like(n)
    nz = n != 0
    h[nz] = 1.0 / (np.pi * n[nz])
    full = fftconvolve(X, h[None, None, :], mode="full", axes=-1)
    return full[..., m - 1 : 2 * m - 1]


def _haar(X: np.ndarray) -> np.ndarray:
    """All Haar wavelet coefficients (approximation followed by details, coarse to fine).

    The series is edge-padded to the next power of two first.
    """
    m = X.shape[-1]
    size = 1 << int(np.ceil(np.log2(max(m, 2))))
    a = np.pad(X, [(0, 0), (0, 0), (0, size - m)], mode="edge")
    details = []
    while a.shape[-1] > 1:
        even, odd = a[..., 0::2], a[..., 1::2]
        details.append((even - odd) / np.sqrt(2.0))
        a = (even + odd) / np.sqrt(2.0)
    return np.concatenate([a] + details[::-1], axis=-1)


# --------------------------------------------------------------------------------------
# Nonlinear transforms
# --------------------------------------------------------------------------------------
def _envelope(X: np.ndarray) -> np.ndarray:
    """Envelope: magnitude of the analytic signal."""
    return np.abs(hilbert(X, axis=-1))


def _fft_abs(X: np.ndarray) -> np.ndarray:
    """Magnitude of the real FFT, as in QUANT (length ``m // 2 + 1``)."""
    return np.abs(np.fft.rfft(X, axis=-1))


def _acf(X: np.ndarray) -> np.ndarray:
    """Sample autocorrelation at lags ``1 .. max(1, m // 2)``."""
    m = X.shape[-1]
    n_lags = max(1, m // 2)
    Xc = X - X.mean(axis=-1, keepdims=True)
    nfft = 1 << int(np.ceil(np.log2(2 * m)))
    f = np.fft.rfft(Xc, n=nfft, axis=-1)
    ac = np.fft.irfft(f * np.conj(f), n=nfft, axis=-1)[..., : n_lags + 1]
    denom = ac[..., :1]
    with np.errstate(divide="ignore", invalid="ignore"):
        ac = np.where(denom > 0, ac / denom, 0.0)
    return ac[..., 1:]


def _ar_order(m: int) -> int:
    """Lag order used by R-STSF and RIST: ``12 * (m / 100) ** 0.25``, at least 1."""
    return int(max(1, min(m - 1, np.floor(12 * (m / 100) ** 0.25))))


def _ar(X: np.ndarray) -> np.ndarray:
    """Autoregressive coefficients estimated by Yule-Walker, one vector per series."""
    m = X.shape[-1]
    p = _ar_order(m)
    Xc = X - X.mean(axis=-1, keepdims=True)
    out = np.zeros(X.shape[:-1] + (p,))
    for idx in np.ndindex(X.shape[:-1]):
        s = Xc[idx]
        r = np.array([s[: m - k] @ s[k:] for k in range(p + 1)]) / m
        if r[0] <= 0:
            continue
        try:
            out[idx] = solve_toeplitz(r[:p], r[1 : p + 1])
        except np.linalg.LinAlgError:
            continue
    return out


# --------------------------------------------------------------------------------------
# Hilbert mechanism study: variants that each keep or remove one property of the
# Hilbert transform (Section 3.2 of the paper)
# --------------------------------------------------------------------------------------
def _allpass_random(X: np.ndarray) -> np.ndarray:
    """Same magnitude spectrum as the series, random phases (control for any
    same-spectrum second view). The phases depend only on the series length (seeded),
    so every series of a dataset gets the same filter."""
    m = X.shape[-1]
    F = np.fft.rfft(X, axis=-1)
    rng = np.random.default_rng(1_000_003 + m)
    phase = rng.uniform(-np.pi, np.pi, F.shape[-1])
    phase[0] = 0.0
    if m % 2 == 0:
        phase[-1] = 0.0  # the Nyquist coefficient must stay real
    return np.fft.irfft(F * np.exp(1j * phase), n=m, axis=-1)


def _phase45(X: np.ndarray) -> np.ndarray:
    """Every frequency shifted by 45 degrees instead of 90 (same direction as
    ``hilbert``): (x + H(x)) / sqrt(2)."""
    return (X - np.imag(hilbert(X, axis=-1))) / np.sqrt(2.0)


def _hilbert_fir(X: np.ndarray, half_width: int) -> np.ndarray:
    """Local Hilbert transform: the ideal discrete kernel 2 / (pi n) (odd n), truncated
    to |n| <= half_width and Hamming-windowed, applied to the edge-padded series and
    negated to follow the sign convention of ``hilbert`` (KG-MTP's). Tests whether the
    gain needs the non-local kernel."""
    n = np.arange(-half_width, half_width + 1)
    h = np.zeros(n.shape)
    odd = n % 2 != 0
    h[odd] = 2.0 / (np.pi * n[odd])
    h *= np.hamming(len(n))
    Xp = np.pad(X, [(0, 0), (0, 0), (half_width, half_width)], mode="edge")
    return -fftconvolve(Xp, h[None, None, :], mode="valid", axes=-1)


def _hilbert_fir4(X: np.ndarray) -> np.ndarray:
    return _hilbert_fir(X, 4)


def _hilbert_fir8(X: np.ndarray) -> np.ndarray:
    return _hilbert_fir(X, 8)


def _hilbert_fir16(X: np.ndarray) -> np.ndarray:
    return _hilbert_fir(X, 16)


def _hilbert_fir32(X: np.ndarray) -> np.ndarray:
    return _hilbert_fir(X, 32)


def _phase_cos(X: np.ndarray) -> np.ndarray:
    """Cosine of the instantaneous phase: the series divided by its envelope."""
    a = hilbert(X, axis=-1)
    env = np.abs(a)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(env > 0, X / env, 0.0)


def _inst_freq(X: np.ndarray) -> np.ndarray:
    """Instantaneous frequency (cycles per sample): difference of the unwrapped phase of
    the analytic signal of the centred series."""
    Xc = X - X.mean(axis=-1, keepdims=True)
    phase = np.unwrap(np.angle(hilbert(Xc, axis=-1)), axis=-1)
    return np.diff(phase, axis=-1) / (2.0 * np.pi)


REPRESENTATIONS: dict[str, Representation] = {
    r.name: r
    for r in [
        Representation("raw", _raw, True, "Raw series"),
        Representation("diff1", _diff1, True, "First difference"),
        Representation(
            "diff1_smooth", _diff1_smooth, True, "First difference, 5-point moving average"
        ),
        Representation("diff2", _diff2, True, "Second difference"),
        Representation("hilbert", _hilbert, True, "Hilbert quadrature (FFT, KG-MTP sign)"),
        Representation(
            "hilbert_direct", _hilbert_direct, True, "Hilbert quadrature (direct sum)"
        ),
        Representation("haar", _haar, True, "Haar wavelet coefficients"),
        Representation("envelope", _envelope, False, "Envelope of the analytic signal"),
        Representation("fft_abs", _fft_abs, False, "FFT magnitude"),
        Representation("acf", _acf, False, "Autocorrelation, lags 1..m/2"),
        Representation("ar", _ar, False, "Autoregressive coefficients (Yule-Walker)"),
        # Hilbert mechanism study
        Representation("allpass_random", _allpass_random, True,
                       "Same magnitude spectrum, random phases"),
        Representation("phase45", _phase45, True, "All frequencies shifted by 45 degrees"),
        Representation("hilbert_fir4", _hilbert_fir4, True,
                       "Local Hilbert kernel, half-width 4"),
        Representation("hilbert_fir8", _hilbert_fir8, True,
                       "Local Hilbert kernel, half-width 8"),
        Representation("hilbert_fir16", _hilbert_fir16, True,
                       "Local Hilbert kernel, half-width 16"),
        Representation("hilbert_fir32", _hilbert_fir32, True,
                       "Local Hilbert kernel, half-width 32"),
        Representation("phase_cos", _phase_cos, False, "Cosine of the instantaneous phase"),
        Representation("inst_freq", _inst_freq, False, "Instantaneous frequency"),
    ]
}


def get_representation(name: str) -> Representation:
    """Look up a representation; a ``#suffix`` (e.g. ``raw#2``) names a copy of it.

    Copies are the same transform, but a core's random seed depends on the full name,
    so ``raw#2`` gets differently seeded kernels or shapelets than ``raw``. This is how
    the placebo arm adds a second set of raw-series features.
    """
    base = name.split("#", 1)[0]
    try:
        return REPRESENTATIONS[base]
    except KeyError:
        raise KeyError(
            f"unknown representation {name!r}; available: {sorted(REPRESENTATIONS)}"
        ) from None


def list_representations() -> list[str]:
    return list(REPRESENTATIONS)


def pad_to_length(X: np.ndarray, min_length: int) -> np.ndarray:
    """Edge-pad series shorter than ``min_length`` at the end."""
    m = X.shape[-1]
    if m >= min_length:
        return X
    return np.pad(X, [(0, 0), (0, 0), (0, min_length - m)], mode="edge")
