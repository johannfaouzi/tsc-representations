"""Run an experiment: datasets x resamples x algorithms x arms x classifiers.

Work is split into tasks, one per (dataset, resample, algorithm). Each task writes one
CSV file, so runs can be resumed, sharded across cluster jobs (``task_index`` /
``n_tasks``) and merged later by :mod:`tsrep.analysis`.
"""

from __future__ import annotations

import json
import os
import platform
import shutil
import time
import traceback
from dataclasses import dataclass
from datetime import UTC, datetime
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, balanced_accuracy_score, log_loss

from .algorithms import PublishedPipeline, RepresentationPipeline, get_algorithm
from .classifiers import RIDGE_CLASSIFIERS, make_classifier
from .combination import average, calibrated_proba
from .config import ExperimentConfig
from .data import load_dataset, resample
from .validation import classifier_cv_accuracy, refit_cv_accuracy, ridge_loo_accuracy

__all__ = ["Task", "list_tasks", "run_task", "run_experiment", "RESULT_COLUMNS"]

RESULT_COLUMNS = [
    "dataset", "dataset_file", "resample", "resampling", "algorithm", "family", "arm",
    "arm_group", "budget",
    "representations", "classifier", "status", "accuracy", "balanced_accuracy",
    "log_loss", "n_features", "features_per_representation", "fit_transform_s",
    "test_transform_s", "classifier_fit_s", "n_train", "n_test", "n_channels",
    "length", "n_classes", "budget_scale", "seed", "val_accuracy", "val_method", "val_s",
    "error", "timestamp",
]


@dataclass(frozen=True)
class Task:
    dataset: str
    resample: int
    algorithm: str

    def output_path(self, root: Path, kind: str = "raw") -> Path:
        """``kind="raw"``: the result CSV; ``kind="proba"``: the saved probabilities."""
        suffix = "csv" if kind == "raw" else "npz"
        name = f"resample{self.resample}.{suffix}"
        return root / kind / self.algorithm / self.dataset / name


def list_tasks(cfg: ExperimentConfig) -> list[Task]:
    return [Task(d, r, a) for d in cfg.datasets for r in cfg.resamples
            for a in cfg.algorithms]


@lru_cache(maxsize=4)
def _cached_dataset(name: str, data_dir: str | None):
    return load_dataset(name, data_dir)


def _seed(cfg: ExperimentConfig, resample: int) -> int:
    return cfg.seed * 1000 + resample


def run_task(cfg: ExperimentConfig, task: Task, overwrite: bool = False) -> Path:
    out = task.output_path(cfg.output_dir)
    if out.exists() and not overwrite:
        return out
    out.parent.mkdir(parents=True, exist_ok=True)

    ds = _cached_dataset(task.dataset, cfg.data_dir)
    Xtr, ytr, Xte, yte = resample(ds, task.resample, cfg.resample_dir)
    spec = get_algorithm(task.algorithm)
    arms = cfg.arms_for(task.algorithm)
    seed = _seed(cfg, task.resample)
    base = dict(dataset=task.dataset, dataset_file=ds.file_stem, resample=task.resample,
                resampling="tsml-eval" if cfg.resample_dir else "seeded",
                algorithm=spec.name,
                family=spec.family, n_train=len(ytr), n_test=len(yte),
                n_channels=Xtr.shape[1], length=Xtr.shape[2],
                n_classes=len(np.unique(ytr)), budget_scale=cfg.budget_scale, seed=seed)
    rows = []
    # "<arm>|<model>": calibrated test probabilities; "oof|<arm>|<model>": out-of-fold
    # training scores (for stacking)
    probas: dict[str, np.ndarray] = {}
    for arm in arms:
        arm_info = dict(arm=arm.name, arm_group=arm.group, representations=arm.label(),
                        budget="published" if arm.is_published else arm.budget)
        def make_pipe(arm=arm):
            if arm.is_published:
                return PublishedPipeline(spec, random_state=seed,
                                         budget_scale=cfg.budget_scale)
            return RepresentationPipeline(spec, arm.representations, budget=arm.budget,
                                          budget_scale=cfg.budget_scale,
                                          random_state=seed)

        try:
            pipe = make_pipe()
            t0 = time.perf_counter()
            pipe.fit(Xtr, ytr)
            Ztr = pipe.transform(Xtr)
            t_fit = time.perf_counter() - t0
            t0 = time.perf_counter()
            Zte = pipe.transform(Xte)
            t_test = time.perf_counter() - t0
            per_rep = json.dumps(pipe.n_features_)
        except Exception as e:  # record and continue with the next arm
            for clf_name in cfg.algorithms[task.algorithm]:
                rows.append({**base, **arm_info, "classifier": clf_name,
                             "status": "error",
                             "error": f"{type(e).__name__}: {e}"[:500]})
            traceback.print_exc()
            continue
        fitted = {}
        for clf_name in cfg.algorithms[task.algorithm]:
            row = {**base, **arm_info, "classifier": clf_name,
                   "n_features": Ztr.shape[1], "features_per_representation": per_rep,
                   "fit_transform_s": t_fit, "test_transform_s": t_test}
            try:
                clf = make_classifier(clf_name, random_state=seed)
                t0 = time.perf_counter()
                clf.fit(Ztr, ytr)
                row["classifier_fit_s"] = time.perf_counter() - t0
                pred = clf.predict(Zte)
                row["accuracy"] = accuracy_score(yte, pred)
                row["balanced_accuracy"] = balanced_accuracy_score(yte, pred)
                if hasattr(clf, "predict_proba"):
                    row["log_loss"] = log_loss(yte, clf.predict_proba(Zte),
                                               labels=clf.classes_)
                row["status"] = "ok"
                fitted[clf_name] = clf
            except Exception as e:
                row.update(status="error", error=f"{type(e).__name__}: {e}"[:500])
            if cfg.validation is not None and row["status"] == "ok":
                # A failed validation leaves the test result in place.
                t0 = time.perf_counter()
                try:
                    row.update(_validate(cfg, spec, make_pipe, clf_name, clf, Xtr, ytr,
                                         Ztr, seed))
                except Exception as e:
                    row.update(val_method="error",
                               error=f"validation: {type(e).__name__}: {e}"[:500])
                    traceback.print_exc()
                row["val_s"] = time.perf_counter() - t0
            rows.append(row)
        if cfg.output is not None and fitted:
            common = {**base, **arm_info, "n_features": Ztr.shape[1],
                      "features_per_representation": per_rep,
                      "fit_transform_s": t_fit, "test_transform_s": t_test}
            rows += _output_side(cfg, task, arm, pipe, fitted, Ztr, ytr, Zte, yte, seed,
                                 common, probas)

    if cfg.output is not None and cfg.output.save_probabilities and probas:
        classes = np.unique(ytr)
        path = task.output_path(cfg.output_dir, kind="proba")
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.stem + ".tmp.npz")
        arrays = {k: v.astype(np.float32 if k.startswith("oof|") else np.float16)
                  for k, v in probas.items()}
        np.savez_compressed(tmp, classes=classes.astype(str),
                            y_test=np.searchsorted(classes, yte),
                            y_train=np.searchsorted(classes, ytr), **arrays)
        os.replace(tmp, path)

    stamp = datetime.now(UTC).isoformat(timespec="seconds")
    df = pd.DataFrame(rows).assign(timestamp=stamp).reindex(columns=RESULT_COLUMNS)
    tmp = out.with_suffix(".csv.tmp")
    df.to_csv(tmp, index=False)
    os.replace(tmp, out)
    return out


def _scored_row(common: dict, model: str, P: np.ndarray, classes, yte, seconds) -> dict:
    pred = classes[P.argmax(axis=1)]
    return {**common, "classifier": model, "status": "ok",
            "accuracy": accuracy_score(yte, pred),
            "balanced_accuracy": balanced_accuracy_score(yte, pred),
            "log_loss": log_loss(yte, np.clip(P, 1e-15, 1), labels=classes),
            "classifier_fit_s": seconds}


def _output_side(cfg, task, arm, pipe, fitted, Ztr, ytr, Zte, yte, seed, common,
                 probas) -> list[dict]:
    """Calibrated probabilities, their averages, and one model per representation.

    Rows: ``ensemble`` (average of the calibrated probabilities of the algorithm's first
    two classifiers: ridge and extra trees, as in PULSAR), ``ensemble_all`` (all its
    classifiers, when there are more than two) and ``blocks:<classifier>`` (one model
    per representation's block of features, with the algorithm's first classifier,
    probabilities averaged). Every model's calibrated test probabilities and
    out-of-fold training scores go to ``probas``.
    """
    o = cfg.output
    classes = np.unique(ytr)
    rows = []
    try:
        t0 = time.perf_counter()
        own = {}
        for name, clf in fitted.items():
            own[name], oof = calibrated_proba(name, clf, Ztr, ytr, Zte, seed,
                                              o.calibration_folds)
            probas[f"{arm.name}|{name}"] = own[name]
            probas[f"oof|{arm.name}|{name}"] = oof
        names = cfg.algorithms[task.algorithm]
        if o.combine and all(n in own for n in names[:2]) and len(names) > 1:
            rows.append(_scored_row(common, "ensemble",
                                    average([own[n] for n in names[:2]]),
                                    classes, yte, time.perf_counter() - t0))
        if o.combine and len(names) > 2 and all(n in own for n in names):
            rows.append(_scored_row(common, "ensemble_all",
                                    average([own[n] for n in names]),
                                    classes, yte, time.perf_counter() - t0))
        sizes = getattr(pipe, "n_features_", {})
        if o.blocks and not arm.is_published and len(sizes) > 1:
            t0 = time.perf_counter()
            name = cfg.algorithms[task.algorithm][0]
            bounds = np.cumsum([0, *sizes.values()])
            parts = []
            for rep, a, b in zip(sizes, bounds[:-1], bounds[1:], strict=True):
                clf = make_classifier(name, random_state=seed).fit(Ztr[:, a:b], ytr)
                P, oof = calibrated_proba(name, clf, Ztr[:, a:b], ytr, Zte[:, a:b], seed,
                                          o.calibration_folds)
                probas[f"{arm.name}|block:{rep}|{name}"] = P
                probas[f"oof|{arm.name}|block:{rep}|{name}"] = oof
                parts.append(P)
            rows.append(_scored_row(common, f"blocks:{name}", average(parts), classes,
                                    yte, time.perf_counter() - t0))
    except Exception as e:
        rows.append({**common, "classifier": "ensemble", "status": "error",
                     "error": f"output side: {type(e).__name__}: {e}"[:500]})
        traceback.print_exc()
    return rows


def _validate(cfg, spec, make_pipe, clf_name, clf, Xtr, ytr, Ztr, seed) -> dict:
    """Validation accuracy of one arm on the training set (see tsrep.validation)."""
    v = cfg.validation
    if spec.supervised_transform:
        acc = refit_cv_accuracy(make_pipe, clf_name, Xtr, ytr, seed, v.refit_folds)
        return dict(val_accuracy=acc, val_method=f"refit_{v.refit_folds}fold")
    if clf_name in RIDGE_CLASSIFIERS:
        return dict(val_accuracy=ridge_loo_accuracy(clf, Ztr, ytr), val_method="ridge_loo")
    acc = classifier_cv_accuracy(clf_name, Ztr, ytr, seed, v.folds)
    return dict(val_accuracy=acc, val_method=f"classifier_{v.folds}fold")


def _environment() -> dict:
    import aeon
    import numba
    import scipy
    import sklearn

    return {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "processor": platform.processor() or platform.machine(),
        "cpu_count": os.cpu_count(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "scikit-learn": sklearn.__version__,
        "pandas": pd.__version__,
        "aeon": aeon.__version__,
        "numba": numba.__version__,
        "started": datetime.now(UTC).isoformat(timespec="seconds"),
    }


def run_experiment(cfg: ExperimentConfig, task_index: int | None = None,
                   n_tasks: int | None = None, overwrite: bool = False,
                   n_jobs: int | None = None, verbose: bool = True) -> list[Path]:
    tasks = list_tasks(cfg)
    if n_tasks:
        tasks = tasks[task_index::n_tasks]
    root = cfg.output_dir
    root.mkdir(parents=True, exist_ok=True)
    if cfg.source is not None:
        shutil.copyfile(cfg.source, root / "config.toml")
    env_file = root / "environment.json"
    if not env_file.exists():
        env_file.write_text(json.dumps(_environment(), indent=2))

    n_jobs = cfg.n_jobs if n_jobs is None else n_jobs
    all_paths = [t.output_path(root) for t in tasks]
    if not overwrite:
        # Finished tasks are dropped before dispatch: otherwise joblib sees thousands of
        # instant tasks, grows its batches, and sends the remaining slow tasks to one
        # worker as a single batch.
        tasks = [t for t in tasks if not t.output_path(root).exists()]
        if verbose:
            print(f"{len(all_paths) - len(tasks)} tasks already done, {len(tasks)} to run",
                  flush=True)
    if n_jobs == 1:
        for i, t in enumerate(tasks, 1):
            t0 = time.perf_counter()
            run_task(cfg, t, overwrite)
            if verbose:
                print(f"[{i}/{len(tasks)}] {t.dataset} r{t.resample} {t.algorithm} "
                      f"({time.perf_counter() - t0:.1f}s)", flush=True)
        return all_paths
    from joblib import Parallel, delayed

    # One task per batch: tasks take seconds to hours, so dispatch overhead is
    # negligible, and the last (often slowest) tasks spread over all workers.
    Parallel(n_jobs=n_jobs, batch_size=1, verbose=10 if verbose else 0)(
        delayed(run_task)(cfg, t, overwrite) for t in tasks)
    return all_paths
