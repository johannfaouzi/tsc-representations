"""Single-representation feature extractors ("cores"), one per algorithm family.

A core turns one collection of series into a feature matrix and never adds a
representation of its own. Algorithms that normally compute several representations
internally (QUANT, MultiRocket, WEASEL 2.0) are therefore wrapped so that they see only
the series they are given; the study controls representations from the outside.

Every core takes a ``budget`` (the feature share it is allowed) and a ``random_state``.
"""

from __future__ import annotations

import numpy as np

__all__ = ["QuantCore", "QuantPublished", "MultiRocketCore", "RDSTCore", "WeaselV2Core",
           "HydraCore", "HydraPublished", "KGMTPCore", "KGMTPPublished", "SparseScaler"]


def _as_dense(Z) -> np.ndarray:
    if hasattr(Z, "toarray"):
        Z = Z.toarray()
    return np.asarray(Z, dtype=np.float32)


# --------------------------------------------------------------------------------------
# Interval family: QUANT (own implementation, tsrep/impl/quant.py)
# --------------------------------------------------------------------------------------
def _single_representation_quant():
    from .impl.quant import QuantTransformer

    class _SingleRepresentationQuant(QuantTransformer):
        """QUANT with its four internal representations replaced by the input itself."""

        @classmethod
        def _representation_funcs(cls):
            return (cls._repr_raw,)

        def _representation_lengths(self):
            return (self.n_timepoints_,)

    return _SingleRepresentationQuant


class QuantCore:
    """QUANT's quantile features on fixed dyadic intervals, for one representation.

    Uses the own QUANT implementation (``tsrep.impl.quant``, checked against aeon's
    reference implementation in ``tests/test_cores.py``) with its four internal
    representations replaced by the series it is given.

    Parameters
    ----------
    budget : int or None
        Maximum number of features. QUANT's feature count is fixed by the series length,
        so when it exceeds the budget a random subset of features (seeded) is kept.
        ``None`` keeps every feature (published behaviour).
    """

    min_length = 1

    def __init__(self, budget=None, interval_depth=6, quantile_divisor=4,
                 random_state=None):
        self.budget = budget
        self.interval_depth = interval_depth
        self.quantile_divisor = quantile_divisor
        self.random_state = random_state

    def fit(self, X, y=None):
        X = np.asarray(X, dtype=np.float64)
        self.tf_ = _single_representation_quant()(depth=self.interval_depth,
                                                  div=self.quantile_divisor).fit(X)
        n_native = self.tf_.n_output_features_
        self.n_native_features_ = n_native
        if self.budget is not None and n_native > self.budget:
            rng = np.random.default_rng(self.random_state)
            self.keep_ = np.sort(rng.choice(n_native, size=int(self.budget),
                                            replace=False))
        else:
            self.keep_ = None
        return self

    def transform(self, X):
        F = self.tf_.transform(np.asarray(X, dtype=np.float64))
        if self.keep_ is not None:
            F = F[:, self.keep_]
        return F.astype(np.float32)


class QuantPublished:
    """The own QUANT implementation at its defaults (four representations)."""

    def __init__(self, random_state=None, n_jobs=1, budget_scale=1.0):
        self.random_state = random_state

    def fit(self, X, y=None):
        from .impl.quant import QuantTransformer

        self.tf_ = QuantTransformer().fit(np.asarray(X, dtype=np.float64))
        return self

    def transform(self, X):
        Z = self.tf_.transform(np.asarray(X, dtype=np.float64)).astype(np.float32)
        self.n_features_ = {"published": Z.shape[1]}
        return Z


# --------------------------------------------------------------------------------------
# Convolution family: MultiRocket
# --------------------------------------------------------------------------------------
class MultiRocketCore:
    """MultiRocket features from one representation only.

    aeon's ``MultiRocket`` always convolves the input and its first difference and
    writes the features of the input in the first half of its output. This core fits
    aeon's transformer on the given series and keeps that first half, so the first
    difference never enters. The discarded half costs compute but not correctness.

    ``budget`` is the number of pooled features (4 pooling operators per kernel and
    dilation), e.g. 24,864 per representation at MultiRocket's default.
    """

    min_length = 10  # the discarded difference needs at least 9 points

    def __init__(self, budget=24_864, random_state=None, n_jobs=1):
        self.budget = budget
        self.random_state = random_state
        self.n_jobs = n_jobs

    def fit(self, X, y=None):
        from aeon.transformations.collection.convolution_based import MultiRocket

        n_kernels = max(84, int(self.budget) // 4)
        self.tf_ = MultiRocket(n_kernels=n_kernels, random_state=self.random_state,
                               n_jobs=self.n_jobs)
        self.tf_.fit(np.asarray(X, dtype=np.float32))
        return self

    def transform(self, X):
        Z = _as_dense(self.tf_.transform(np.asarray(X, dtype=np.float32)))
        return Z[:, : Z.shape[1] // 2]


# --------------------------------------------------------------------------------------
# Shapelet family: RDST
# --------------------------------------------------------------------------------------
class RDSTCore:
    """Random Dilated Shapelet Transform (aeon). ``budget`` counts features (3 per
    shapelet); the default 30,000 corresponds to RDST's 10,000 shapelets."""

    min_length = 3

    def __init__(self, budget=30_000, random_state=None, n_jobs=1):
        self.budget = budget
        self.random_state = random_state
        self.n_jobs = n_jobs

    def fit(self, X, y=None):
        from aeon.transformations.collection.shapelet_based import (
            RandomDilatedShapeletTransform,
        )

        self.tf_ = RandomDilatedShapeletTransform(
            max_shapelets=max(1, int(self.budget) // 3),
            random_state=self.random_state,
            n_jobs=self.n_jobs,
        )
        self.tf_.fit(np.asarray(X, dtype=np.float64), y)
        return self

    def transform(self, X):
        return _as_dense(self.tf_.transform(np.asarray(X, dtype=np.float64)))


# --------------------------------------------------------------------------------------
# Dictionary family: WEASEL 2.0
# --------------------------------------------------------------------------------------
class WeaselV2Core:
    """WEASEL 2.0's dictionary transform (aeon) on one representation.

    First differences are switched off (``use_first_differences=(False,)``); the
    dictionary size (``max_feature_count``, chi-squared top-k selection) is the budget.
    With ``first_differences=True`` the transformer reproduces aeon's default, which
    draws raw or differenced input at random for each ensemble member.
    """

    min_length = 16

    def __init__(self, budget=30_000, random_state=None, n_jobs=1,
                 first_differences=False):
        self.budget = budget
        self.random_state = random_state
        self.n_jobs = n_jobs
        self.first_differences = first_differences

    def fit(self, X, y=None):
        from aeon.classification.dictionary_based._weasel_v2 import (
            WEASELTransformerV2,
        )

        use_diff = (True, False) if self.first_differences else (False,)
        self.tf_ = WEASELTransformerV2(
            use_first_differences=use_diff,
            max_feature_count=max(1, int(self.budget)),
            random_state=self.random_state,
            n_jobs=self.n_jobs,
        )
        # aeon's WEASEL 2.0 transformer only exposes fit_transform and transform.
        self.tf_.fit_transform(np.asarray(X, dtype=np.float64), y)
        return self

    def transform(self, X):
        return _as_dense(self.tf_.transform(np.asarray(X, dtype=np.float64)))


# --------------------------------------------------------------------------------------
# Shared: Hydra's sparse scaler
# --------------------------------------------------------------------------------------
class SparseScaler:
    """Hydra's feature scaler (Dempster, Schmidt and Webb, 2023), in NumPy.

    Counts are clipped at zero and square-rooted, then standardised; with ``mask``,
    zero counts stay zero. Fitted on the training features only.
    """

    def __init__(self, mask: bool = True, exponent: int = 4):
        self.mask = mask
        self.exponent = exponent

    def fit(self, Z):
        Z = np.sqrt(np.clip(np.asarray(Z, dtype=np.float64), 0, None))
        self.epsilon_ = (Z == 0).mean(0) ** self.exponent + 1e-8
        self.mu_ = Z.mean(0)
        std = Z.std(0, ddof=1) if len(Z) > 1 else np.ones(Z.shape[1])
        self.sigma_ = std + self.epsilon_
        return self

    def transform(self, Z):
        Z = np.sqrt(np.clip(np.asarray(Z, dtype=np.float64), 0, None))
        out = (Z - self.mu_) / self.sigma_
        if self.mask:
            out = out * (Z != 0)
        return out.astype(np.float32)


# --------------------------------------------------------------------------------------
# Convolution / dictionary family: Hydra
# --------------------------------------------------------------------------------------
class HydraCore:
    """Hydra's competing-kernel counts on one representation.

    Follows the reference design (aeon's ``_HydraInternal``): groups of ``k = 8``
    random kernels of length 9 (normalised weights, no bias), exponential dilations
    up to the series length, zero padding, soft counting of the maximum response and
    hard counting of the minimum response. Unlike the reference, which assigns half of
    its 64 groups to the first difference internally, every group here sees the given
    series only; the study adds representations from the outside.

    ``budget`` is the number of groups (64 in the published algorithm). Features are
    scaled with Hydra's :class:`SparseScaler`, fitted on the training data. Requires
    PyTorch.
    """

    min_length = 10

    def __init__(self, budget=64, k=8, random_state=None, n_jobs=1, batch_size=256):
        self.budget = budget
        self.k = k
        self.random_state = random_state
        self.n_jobs = n_jobs
        self.batch_size = batch_size

    def _counts(self, X):
        import torch
        import torch.nn.functional as F

        X = torch.as_tensor(np.asarray(X, dtype=np.float32))
        n = X.shape[0]
        out = []
        for start in range(0, n, self.batch_size):
            xb = X[start:start + self.batch_size]
            Z = []
            for W, d in zip(self.W_, self.dilations_, strict=True):
                p = (9 - 1) * d // 2
                c = F.conv1d(xb, W, dilation=d, padding=p)
                c = c.view(len(xb), self.g_, self.k, -1)
                max_values, max_indices = c.max(2)
                count_max = torch.zeros(len(xb), self.g_, self.k)
                count_max.scatter_add_(-1, max_indices, max_values)
                _, min_indices = c.min(2)
                count_min = torch.zeros(len(xb), self.g_, self.k)
                count_min.scatter_add_(-1, min_indices, torch.ones_like(max_values))
                Z += [count_max, count_min]
            out.append(torch.cat(Z, 1).reshape(len(xb), -1))
        return torch.cat(out).numpy()

    def fit(self, X, y=None):
        try:
            import torch
        except ImportError as e:  # pragma: no cover
            raise ImportError("HydraCore needs PyTorch: pip install 'tsrep[torch]'") from e

        X = np.asarray(X)
        if X.shape[1] != 1:
            raise ValueError("HydraCore supports univariate series only")
        self.g_ = max(1, int(self.budget))
        m = X.shape[-1]
        max_exponent = np.log2((m - 1) / (9 - 1))
        self.dilations_ = [int(2**e) for e in range(int(max_exponent) + 1)]
        gen = torch.Generator().manual_seed(int(self.random_state or 0))
        torch.set_num_threads(max(1, int(self.n_jobs)))
        self.W_ = []
        for _ in self.dilations_:
            W = torch.randn(self.k * self.g_, 1, 9, generator=gen)
            W = W - W.mean(-1, keepdim=True)
            W = W / W.abs().sum(-1, keepdim=True)
            self.W_.append(W)
        self.scaler_ = SparseScaler().fit(self._counts(X))
        return self

    def transform(self, X):
        return self.scaler_.transform(self._counts(X))


class HydraPublished:
    """aeon's ``HydraTransformer`` at its defaults (64 groups, half on the first
    difference) followed by Hydra's sparse scaler."""

    def __init__(self, random_state=None, n_jobs=1, budget_scale=1.0):
        self.random_state = random_state
        self.n_jobs = n_jobs
        self.budget_scale = budget_scale

    def fit(self, X, y=None):
        from aeon.transformations.collection.convolution_based import HydraTransformer

        from .representations import pad_to_length

        X = pad_to_length(np.asarray(X, dtype=np.float64), HydraCore.min_length)
        self.tf_ = HydraTransformer(n_groups=max(2, int(round(64 * self.budget_scale))),
                                    random_state=self.random_state, n_jobs=self.n_jobs,
                                    output_type="numpy")
        self.tf_.fit(X)
        self.scaler_ = SparseScaler().fit(self.tf_.transform(X))
        return self

    def transform(self, X):
        from .representations import pad_to_length

        X = pad_to_length(np.asarray(X, dtype=np.float64), HydraCore.min_length)
        Z = self.scaler_.transform(self.tf_.transform(X))
        self.n_features_ = {"published": Z.shape[1]}
        return Z


# --------------------------------------------------------------------------------------
# Convolution family: KG-MTP (own implementation, tsrep/impl/kg_mtp.py)
# --------------------------------------------------------------------------------------
class KGMTPCore:
    """KG-MTP on one representation: one ``_KGMTPBranch`` of the own implementation.

    KG-MTP fits one branch per representation (raw, Hilbert, first difference), each
    with a third of the 50,000 pooled features, and concatenates the pooled features
    with Hydra-style kernel response counts scaled by a sparse scaler. This core is one
    such branch and its scaler.

    ``budget`` is the number of pooled features (5 pooling operators per kernel and
    dilation). The kernel response counts (2 x 62 per dilation) come on top.
    """

    min_length = 8

    def __init__(self, budget=16_666, random_state=None, n_jobs=1):
        self.budget = budget
        self.random_state = random_state
        self.n_jobs = n_jobs

    def fit(self, X, y=None):
        from .impl.kg_mtp import _KGMTPBranch

        X = np.asarray(X, dtype=np.float64)
        if X.shape[1] != 1:
            raise ValueError("KGMTPCore supports univariate series only")
        X2 = np.ascontiguousarray(X[:, 0])
        rng = np.random.default_rng(self.random_state)
        self.branch_ = _KGMTPBranch(int(self.budget)).fit(X2, rng)
        _, counts = self.branch_.transform(X2)
        self.scaler_ = SparseScaler().fit(counts)
        return self

    def transform(self, X):
        X = np.asarray(X, dtype=np.float64)
        pooled, counts = self.branch_.transform(np.ascontiguousarray(X[:, 0]))
        return np.hstack([np.asarray(pooled, dtype=np.float32),
                          self.scaler_.transform(counts)])


class KGMTPPublished:
    """The own KG-MTP implementation at its defaults (raw, Hilbert, first difference)."""

    def __init__(self, random_state=None, n_jobs=1, budget_scale=1.0):
        self.random_state = random_state
        self.budget_scale = budget_scale

    def fit(self, X, y=None):
        from .impl.kg_mtp import KGMTP
        from .representations import pad_to_length

        X = pad_to_length(np.asarray(X, dtype=np.float64), KGMTPCore.min_length)
        self.tf_ = KGMTP(num_features=int(round(50_000 * self.budget_scale)),
                         random_state=self.random_state).fit(X)
        return self

    def transform(self, X):
        from .representations import pad_to_length

        X = pad_to_length(np.asarray(X, dtype=np.float64), KGMTPCore.min_length)
        Z = np.asarray(self.tf_.transform(X), dtype=np.float32)
        self.n_features_ = {"published": Z.shape[1]}
        return Z
