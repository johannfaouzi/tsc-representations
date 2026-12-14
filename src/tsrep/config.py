"""Experiment configuration (TOML files in ``configs/``)."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from pathlib import Path

from .algorithms import get_algorithm
from .arms import ARM_GROUPS, Arm, build_arms
from .classifiers import CLASSIFIERS
from .data import read_dataset_list
from .representations import get_representation

__all__ = ["ExperimentConfig", "AlgorithmOptions", "ValidationOptions", "OutputOptions",
           "load_config"]


@dataclass
class AlgorithmOptions:
    """Arms run for one algorithm only, on top of the shared ``[arms]`` section.

    TOML, under ``[algorithms.<name>]``::

        extra_candidates = ["diff1_smooth"]   # also in raw_plus_each, default_plus_each
        extra_groups = ["default_plus_each", "default_minus_each"]
        group_budgets = { default_plus_each = "native", default_minus_each = "native" }

        [algorithms.<name>.custom]
        "default+hilbert" = ["raw", "diff1", "hilbert"]
    """

    extra_candidates: list[str] = field(default_factory=list)
    extra_groups: list[str] = field(default_factory=list)
    group_budgets: dict[str, str] = field(default_factory=dict)
    custom_arms: dict[str, list[str]] = field(default_factory=dict)


@dataclass
class ValidationOptions:
    """Validation accuracy on the training set for every arm (per-dataset selection,
    Section 5.4 of the paper).

    TOML::

        [validation]
        folds = 5          # k-fold for non-ridge classifiers on fixed features
        refit_folds = 3    # k-fold with the transform refitted (RDST, WEASEL 2.0)

    Ridge on label-free features uses exact leave-one-out (``tsrep.validation``).
    """

    folds: int = 5
    refit_folds: int = 3


@dataclass
class OutputOptions:
    """The output side: calibrated probabilities and their combination.

    TOML::

        [output]
        calibration_folds = 3      # internal folds for the sigmoid calibration
        combine = true             # "ensemble": average of the algorithm's classifiers
        blocks = true              # "blocks:<clf>": one model per representation
        save_probabilities = true  # results/<name>/proba/<alg>/<dataset>/resample<k>.npz
    """

    calibration_folds: int = 3
    combine: bool = True
    blocks: bool = True
    save_probabilities: bool = True


@dataclass
class ExperimentConfig:
    name: str
    datasets: list[str]
    resamples: list[int]
    algorithms: dict[str, list[str]]  # algorithm -> classifiers
    candidates: list[str]
    arm_groups: list[str]
    custom_arms: dict[str, list[str]] = field(default_factory=dict)
    algorithm_options: dict[str, AlgorithmOptions] = field(default_factory=dict)
    validation: ValidationOptions | None = None
    output: OutputOptions | None = None
    results_dir: Path = Path("results")
    data_dir: str | None = None
    resample_dir: str | None = None
    budget_scale: float = 1.0
    seed: int = 0
    n_jobs: int = 1
    source: Path | None = None

    @property
    def output_dir(self) -> Path:
        return self.results_dir / self.name

    def arms_for(self, algorithm: str) -> list[Arm]:
        """All arms of one algorithm: shared groups, then its extra groups and arms."""
        opts = self.algorithm_options.get(algorithm, AlgorithmOptions())
        groups = list(dict.fromkeys([*self.arm_groups, *opts.extra_groups]))
        custom = {**self.custom_arms, **opts.custom_arms}
        return build_arms(get_algorithm(algorithm), self.candidates, groups, custom,
                          extra_candidates=opts.extra_candidates,
                          group_budgets=opts.group_budgets)


def load_config(path: str | Path) -> ExperimentConfig:
    path = Path(path)
    raw = tomllib.loads(path.read_text())
    exp = raw.get("experiment", {})
    base = path.parent

    if "datasets" in exp:
        datasets = list(exp["datasets"])
    elif "dataset_list" in exp:
        lists = exp["dataset_list"]
        lists = [lists] if isinstance(lists, str) else list(lists)
        datasets = [d for f in lists for d in read_dataset_list((base / f).resolve())]
        datasets = list(dict.fromkeys(datasets))
    else:
        raise ValueError("experiment needs 'datasets' or 'dataset_list'")
    if not datasets:
        raise ValueError("the dataset list is empty")

    if "resamples" in exp:
        resamples = [int(r) for r in exp["resamples"]]
    else:
        resamples = list(range(int(exp.get("n_resamples", 1))))

    algos: dict[str, list[str]] = {}
    algo_opts: dict[str, AlgorithmOptions] = {}
    for name, opts in raw.get("algorithms", {}).items():
        spec = get_algorithm(name)
        clfs = list(opts.get("classifiers", [spec.default_classifier]))
        for c in clfs:
            if c not in CLASSIFIERS:
                raise ValueError(f"{name}: unknown classifier {c!r}")
        algos[name] = clfs
        known = {"classifiers", "extra_candidates", "extra_groups", "group_budgets",
                 "custom"}
        if set(opts) - known:
            raise ValueError(f"{name}: unknown options {sorted(set(opts) - known)}")
        algo_opts[name] = AlgorithmOptions(
            extra_candidates=list(opts.get("extra_candidates", [])),
            extra_groups=list(opts.get("extra_groups", [])),
            group_budgets=dict(opts.get("group_budgets", {})),
            custom_arms={k: list(v) for k, v in opts.get("custom", {}).items()},
        )
    if not algos:
        raise ValueError("no [algorithms.<name>] section")

    reps = raw.get("representations", {})
    candidates = list(reps.get("candidates", []))
    for c in candidates:
        get_representation(c)

    arms = raw.get("arms", {})
    groups = list(arms.get("groups", ["raw", "raw_plus_each", "published"]))
    bad = set(groups) - set(ARM_GROUPS)
    if bad:
        raise ValueError(f"unknown arm groups: {sorted(bad)}")

    # Relative paths are relative to the repository root (the parent of configs/).
    root = base.parent

    def _path(value):
        if not value:
            return None
        p = Path(value).expanduser()
        return str(p if p.is_absolute() else (root / p).resolve())

    results_dir = Path(_path(exp.get("results_dir", "results")))

    cfg = ExperimentConfig(
        name=exp.get("name", path.stem),
        datasets=datasets,
        resamples=resamples,
        algorithms=algos,
        candidates=candidates,
        arm_groups=groups,
        custom_arms={k: list(v) for k, v in arms.get("custom", {}).items()},
        algorithm_options=algo_opts,
        validation=(ValidationOptions(**raw["validation"]) if "validation" in raw
                    else None),
        output=OutputOptions(**raw["output"]) if "output" in raw else None,
        results_dir=results_dir,
        data_dir=_path(exp.get("data_dir")),
        resample_dir=_path(exp.get("resample_dir")),
        budget_scale=float(exp.get("budget_scale", 1.0)),
        seed=int(exp.get("seed", 0)),
        n_jobs=int(exp.get("n_jobs", 1)),
        source=path.resolve(),
    )
    for name in cfg.algorithms:
        cfg.arms_for(name)  # fails early on unknown groups, budgets or representations
    return cfg
