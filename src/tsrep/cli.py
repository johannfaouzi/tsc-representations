"""Command-line interface: ``tsrep run | analyse | tasks | list``."""

from __future__ import annotations

import argparse
import sys

from .algorithms import ALGORITHMS
from .config import load_config
from .representations import REPRESENTATIONS

_THREAD_VARIABLES = ("NUMBA_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                     "OPENBLAS_NUM_THREADS")


def _cmd_run(args) -> int:
    import os

    cfg = load_config(args.config)
    n_jobs = cfg.n_jobs if args.n_jobs is None else args.n_jobs
    if n_jobs != 1:
        # One thread per worker process: numba (KG-MTP, MultiRocket), PyTorch (Hydra)
        # and BLAS would otherwise each start one thread per logical core in every
        # worker. Workers start after this, so they inherit the setting; values already
        # set in the environment are kept.
        for var in _THREAD_VARIABLES:
            os.environ.setdefault(var, "1")
    from .runner import run_experiment

    if args.n_tasks and args.task_index is None:
        print("--n-tasks requires --task-index", file=sys.stderr)
        return 2
    paths = run_experiment(cfg, task_index=args.task_index, n_tasks=args.n_tasks,
                           overwrite=args.overwrite, n_jobs=args.n_jobs)
    print(f"{len(paths)} task files under {cfg.output_dir / 'raw'}")
    return 0


def _cmd_tasks(args) -> int:
    from .runner import list_tasks

    cfg = load_config(args.config)
    tasks = list_tasks(cfg)
    done = sum(t.output_path(cfg.output_dir).exists() for t in tasks)
    print(f"{len(tasks)} tasks ({done} done) = {len(cfg.datasets)} datasets x "
          f"{len(cfg.resamples)} resamples x {len(cfg.algorithms)} algorithms")
    for name in cfg.algorithms:
        arms = cfg.arms_for(name)
        print(f"  {name}: {len(arms)} arms x {len(cfg.algorithms[name])} classifiers "
              f"-> " + ", ".join(a.name for a in arms))
    return 0


def _cmd_check_data(args) -> int:
    import pandas as pd

    from .data import check_dataset

    cfg = load_config(args.config)
    if cfg.data_dir is None:
        print("the configuration has no data_dir", file=sys.stderr)
        return 2
    rows = []
    for i, name in enumerate(cfg.datasets, 1):
        rows.append(check_dataset(name, cfg.data_dir, cfg.resample_dir, cfg.resamples))
        if rows[-1]["status"] != "ok" or args.verbose:
            print(f"[{i}/{len(cfg.datasets)}] {name}: {rows[-1]['status']} "
                  f"{rows[-1]['file']} {rows[-1]['problem']}", flush=True)
    df = pd.DataFrame(rows)
    if args.output:
        df.to_csv(args.output, index=False)
    bad = df[df["status"] != "ok"]
    variants = df[(df["status"] == "ok") & (df["file"] != df["dataset"])]
    print(f"{len(df) - len(bad)}/{len(df)} datasets usable with resamples "
          f"{cfg.resamples[0]}..{cfg.resamples[-1]} "
          f"({'tsml-eval indices' if cfg.resample_dir else 'seeded resampling'}); "
          f"{len(variants)} use an _eq/_nmv variant")
    return 1 if len(bad) else 0


def _cmd_analyse(args) -> int:
    from .analysis import summarise

    out = summarise(args.results, metric=args.metric)
    print(f"summary written to {out}")
    return 0


def _cmd_list(_args) -> int:
    print("Representations:")
    for r in REPRESENTATIONS.values():
        kind = "linear" if r.linear else "nonlinear"
        print(f"  {r.name:<15} {kind:<10} {r.description}")
    print("\nAlgorithms:")
    for a in ALGORITHMS.values():
        budget = a.total_budget if a.total_budget else "data-dependent"
        print(f"  {a.name:<12} {a.family:<12} budget={budget!s:<15} "
              f"default={'+'.join(a.default_representations)}  "
              f"classifier={a.default_classifier}")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="tsrep", description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)

    r = sub.add_parser("run", help="run (or resume) an experiment")
    r.add_argument("config")
    r.add_argument("--task-index", type=int, help="shard index (0-based)")
    r.add_argument("--n-tasks", type=int, help="number of shards")
    r.add_argument("--n-jobs", type=int, help="parallel tasks (overrides config)")
    r.add_argument("--overwrite", action="store_true")
    r.set_defaults(func=_cmd_run)

    t = sub.add_parser("tasks", help="show the tasks and arms of an experiment")
    t.add_argument("config")
    t.set_defaults(func=_cmd_tasks)

    c = sub.add_parser("check-data", help="check that every dataset and resample loads")
    c.add_argument("config")
    c.add_argument("--output", help="write the per-dataset report to this CSV")
    c.add_argument("-v", "--verbose", action="store_true")
    c.set_defaults(func=_cmd_check_data)

    a = sub.add_parser("analyse", help="summarise results of an experiment")
    a.add_argument("results", help="results/<experiment>")
    a.add_argument("--metric", default="accuracy",
                   choices=["accuracy", "balanced_accuracy", "log_loss"])
    a.set_defaults(func=_cmd_analyse)

    li = sub.add_parser("list", help="list representations and algorithms")
    li.set_defaults(func=_cmd_list)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
