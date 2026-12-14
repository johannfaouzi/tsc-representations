"""Algorithm specifications and the multi-representation feature pipeline.

An algorithm here is a feature extractor ("core") plus the information the study needs
about it: its family, its total feature budget, the representations it uses by default
and its default downstream classifier.
"""

from __future__ import annotations

import time
import zlib
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

import numpy as np

from .cores import (
    HydraCore,
    HydraPublished,
    KGMTPCore,
    KGMTPPublished,
    MultiRocketCore,
    QuantCore,
    QuantPublished,
    RDSTCore,
    WeaselV2Core,
)
from .representations import get_representation, pad_to_length

__all__ = ["AlgorithmSpec", "ALGORITHMS", "get_algorithm", "RepresentationPipeline",
           "core_seed"]


def core_seed(base_seed: int, representation: str) -> int:
    """Seed for one representation's core.

    It depends on the representation's name, not its position in the arm, so the raw
    series gets the same random kernels/shapelets in every arm and comparisons between
    arms stay paired.
    """
    return (int(base_seed) * 7919 + zlib.crc32(representation.encode())) % (2**31 - 1)


@dataclass(frozen=True)
class AlgorithmSpec:
    name: str
    family: str
    make_core: Callable[..., object]
    total_budget: int | None  # None: budget derived from the data (QUANT)
    default_representations: tuple[str, ...]
    default_classifier: str
    min_length: int = 1
    reference: str = ""
    # Published configuration, when it is not "default representations at an even split
    # of the total budget". Returns a fitted-on-call transformer for the raw series.
    make_published: Callable[..., object] | None = None
    notes: str = ""
    extra: dict = field(default_factory=dict)
    # True when the transform uses the class labels (RDST, WEASEL 2.0): validation on
    # the training set then refits the transform in each fold (tsrep.validation).
    supervised_transform: bool = False


class _WeaselPublished:
    """aeon's default WEASEL 2.0 transform (raw/differenced input drawn per member)."""

    def __init__(self, random_state=None, n_jobs=1, budget_scale=1.0):
        self.core = WeaselV2Core(budget=int(round(30_000 * budget_scale)),
                                 random_state=random_state,
                                 n_jobs=n_jobs, first_differences=True)

    def fit(self, X, y=None):
        self.core.fit(pad_to_length(np.asarray(X, float), WeaselV2Core.min_length), y)
        return self

    def transform(self, X):
        return self.core.transform(
            pad_to_length(np.asarray(X, float), WeaselV2Core.min_length))


ALGORITHMS: dict[str, AlgorithmSpec] = {
    "quant": AlgorithmSpec(
        name="quant",
        family="interval",
        make_core=lambda budget, random_state, n_jobs=1: QuantCore(
            budget=budget, random_state=random_state),
        total_budget=None,
        default_representations=("raw", "diff1_smooth", "diff2", "fft_abs"),
        default_classifier="extratrees",
        min_length=1,
        reference="Dempster, Schmidt and Webb (2024)",
        make_published=lambda random_state, n_jobs=1, budget_scale=1.0: QuantPublished(
            random_state=random_state),
        notes="Own implementation (tsrep.impl.quant). Budget = number of features QUANT "
              "produces on the raw series alone; each representation's features are "
              "randomly subsampled to its share.",
    ),
    "multirocket": AlgorithmSpec(
        name="multirocket",
        family="convolution",
        make_core=lambda budget, random_state, n_jobs=1: MultiRocketCore(
            budget=budget, random_state=random_state, n_jobs=n_jobs),
        total_budget=49_728,
        default_representations=("raw", "diff1"),
        default_classifier="ridge",
        min_length=MultiRocketCore.min_length,
        reference="Tan et al. (2022)",
    ),
    "rdst": AlgorithmSpec(
        name="rdst",
        family="shapelet",
        make_core=lambda budget, random_state, n_jobs=1: RDSTCore(
            budget=budget, random_state=random_state, n_jobs=n_jobs),
        total_budget=30_000,
        default_representations=("raw",),
        default_classifier="ridge_rdst",  # aeon RDSTClassifier's own ridge classifier
        min_length=RDSTCore.min_length,
        supervised_transform=True,
        reference="Guillaume, Vrain and Elloumi (2022)",
    ),
    "weasel2": AlgorithmSpec(
        name="weasel2",
        family="dictionary",
        make_core=lambda budget, random_state, n_jobs=1: WeaselV2Core(
            budget=budget, random_state=random_state, n_jobs=n_jobs),
        total_budget=30_000,
        default_representations=("raw", "diff1"),
        default_classifier="ridge_weasel",  # aeon WEASEL_V2's own ridge classifier
        min_length=WeaselV2Core.min_length,
        supervised_transform=True,
        reference="Schafer and Leser (2023)",
        make_published=lambda random_state, n_jobs=1, budget_scale=1.0:
            _WeaselPublished(random_state=random_state, n_jobs=n_jobs,
                             budget_scale=budget_scale),
        notes="The published arm uses aeon's own mixing of raw and differenced input "
              "within one dictionary; matched arms use one dictionary per "
              "representation.",
    ),
    "hydra": AlgorithmSpec(
        name="hydra",
        family="convolution",
        make_core=lambda budget, random_state, n_jobs=1: HydraCore(
            budget=budget, random_state=random_state, n_jobs=n_jobs),
        total_budget=64,
        default_representations=("raw", "diff1"),
        default_classifier="ridge_hydra",  # aeon HydraClassifier's own ridge classifier
        min_length=HydraCore.min_length,
        reference="Dempster, Schmidt and Webb (2023)",
        make_published=lambda random_state, n_jobs=1, budget_scale=1.0: HydraPublished(
            random_state=random_state, n_jobs=n_jobs, budget_scale=budget_scale),
        notes="Budget in kernel groups (8 kernels each); features grow with the number "
              "of dilations. Published arm: aeon's HydraTransformer.",
    ),
    "kgmtp": AlgorithmSpec(
        name="kgmtp",
        family="convolution",
        make_core=lambda budget, random_state, n_jobs=1: KGMTPCore(
            budget=budget, random_state=random_state, n_jobs=n_jobs),
        total_budget=50_000,
        default_representations=("raw", "hilbert", "diff1"),
        default_classifier="ridge",
        min_length=KGMTPCore.min_length,
        reference="Wang, Wu, Wei and Li (2025)",
        make_published=lambda random_state, n_jobs=1, budget_scale=1.0: KGMTPPublished(
            random_state=random_state, budget_scale=budget_scale),
        notes="Own implementation (tsrep.impl.kg_mtp). Budget in pooled features; "
              "kernel response counts come on top.",
    ),
}


def get_algorithm(name: str) -> AlgorithmSpec:
    try:
        return ALGORITHMS[name]
    except KeyError:
        raise KeyError(f"unknown algorithm {name!r}; available: {sorted(ALGORITHMS)}") \
            from None


class RepresentationPipeline:
    """Apply several representations, one core each, and concatenate the features.

    Parameters
    ----------
    spec : AlgorithmSpec
    representations : sequence of str
        Representation names. ``"raw"`` is not added implicitly.
    budget : "matched", "additive", "native" or int
        ``"matched"``: the algorithm's total budget split evenly across the
        representations. ``"additive"``: every representation gets the full total
        budget of the raw-only arm, so k representations give k times its features
        (QUANT: up to the raw series' native feature count each). ``"native"``: each
        core at its own default size (cores are built with ``budget=None`` for QUANT
        and the per-representation default for the others). An int sets the total
        budget explicitly.
    budget_scale : float
        Multiplies the total budget (used for quick smoke runs, never in the study).
    random_state : int
        Base seed; each representation's core gets ``core_seed(random_state, name)``.
    """

    def __init__(self, spec: AlgorithmSpec, representations: Sequence[str],
                 budget="matched", budget_scale: float = 1.0, random_state: int = 0,
                 n_jobs: int = 1):
        if not representations:
            raise ValueError("an arm needs at least one representation")
        self.spec = spec
        self.representations = tuple(representations)
        self.budget = budget
        self.budget_scale = budget_scale
        self.random_state = random_state
        self.n_jobs = n_jobs

    def _total_budget(self, X: np.ndarray) -> int | None:
        if self.budget == "native":
            return None
        if isinstance(self.budget, int | np.integer):
            total = int(self.budget)
        elif self.spec.total_budget is None:  # QUANT: native size on the raw series
            total = QuantCore().fit(X[:1]).n_native_features_
        else:
            total = self.spec.total_budget
        return max(len(self.representations), int(round(total * self.budget_scale)))

    def fit(self, X, y=None):
        X = np.asarray(X, dtype=np.float64)
        total = self._total_budget(X)
        k = len(self.representations)
        # Additive: every representation gets the whole budget of the raw-only arm.
        share = None if total is None else (total if self.budget == "additive"
                                            else total // k)
        if self.budget not in ("matched", "native", "additive") and not isinstance(
                self.budget, int | np.integer):
            raise ValueError(f"unknown budget {self.budget!r}")
        self.cores_, self.n_features_, self.fit_seconds_ = [], {}, {}
        for name in self.representations:
            t0 = time.perf_counter()
            R = pad_to_length(get_representation(name)(X), self.spec.min_length)
            if share is None:
                native = (None if self.spec.total_budget is None
                          else int(round(self.spec.total_budget * self.budget_scale /
                                         max(1, len(self.spec.default_representations)))))
                b = native
            else:
                b = share
            core = self.spec.make_core(budget=b,
                                       random_state=core_seed(self.random_state, name),
                                       n_jobs=self.n_jobs)
            core.fit(R, y)
            self.cores_.append((name, core))
            self.fit_seconds_[name] = time.perf_counter() - t0
        return self

    def transform(self, X) -> np.ndarray:
        X = np.asarray(X, dtype=np.float64)
        blocks = []
        for name, core in self.cores_:
            R = pad_to_length(get_representation(name)(X), self.spec.min_length)
            Z = core.transform(R)
            self.n_features_[name] = Z.shape[1]
            blocks.append(Z)
        return np.hstack(blocks)


class PublishedPipeline:
    """Wrap an algorithm's published transformer so it behaves like the pipeline."""

    def __init__(self, spec: AlgorithmSpec, random_state: int = 0, n_jobs: int = 1,
                 budget_scale: float = 1.0):
        self.spec = spec
        self.random_state = random_state
        self.n_jobs = n_jobs
        self.budget_scale = budget_scale

    def fit(self, X, y=None):
        if self.spec.make_published is not None:
            self.inner_ = self.spec.make_published(random_state=self.random_state,
                                                   n_jobs=self.n_jobs,
                                                   budget_scale=self.budget_scale)
        else:
            self.inner_ = RepresentationPipeline(
                self.spec, self.spec.default_representations, budget="native",
                budget_scale=self.budget_scale, random_state=self.random_state,
                n_jobs=self.n_jobs)
        self.inner_.fit(X, y)
        return self

    def transform(self, X) -> np.ndarray:
        Z = self.inner_.transform(X)
        self.n_features_ = {"published": Z.shape[1]}
        return Z
