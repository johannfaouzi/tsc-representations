"""Small summary files for the paper: compute, feature counts, datasets, environment.

Usage, from the repository root, on the machine that ran the experiments:

    python scripts/paper_facts.py

Reads ``results/<run>/raw`` for every run that exists (full, q3, hilbert, fir, output,
placebo) and writes small files to ``results/paper_facts/`` (a few hundred kB in all):

- ``compute.csv``: per run and algorithm, the number of result rows and tasks, the
  CPU-hours (sum of the transform, classifier and validation times recorded per task;
  each task runs on one thread) and the first and last timestamps;
- ``n_features.csv``: per algorithm and arm (full study), the mean total number of
  features and the mean number per representation, with their range over datasets;
- ``datasets.csv``: per dataset, the training and test sizes, length and number of
  classes;
- ``environment.txt``: CPU model, cores, memory, Python and package versions of the
  machine it runs on.
"""

from __future__ import annotations

import platform
import subprocess
from pathlib import Path

import pandas as pd

RUNS = ["full", "q3", "hilbert", "fir", "output", "placebo"]
TIME_COLS = ["fit_transform_s", "test_transform_s", "classifier_fit_s", "val_s"]
USECOLS = ["dataset", "resample", "algorithm", "arm", "classifier", "status",
           "n_features", "features_per_representation", "n_train", "n_test", "length",
           "n_classes", "timestamp", *TIME_COLS]


def load(run: Path) -> pd.DataFrame:
    files = sorted((run / "raw").rglob("*.csv"))
    frames = []
    for f in files:
        d = pd.read_csv(f, usecols=lambda c: c in USECOLS)
        d["task_file"] = str(f.relative_to(run))
        frames.append(d)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def compute_rows(name: str, df: pd.DataFrame) -> list[dict]:
    rows = []
    # Timings are recorded per result row. The rows of one arm share its transform (several
    # classifiers or combinations on the same features), so the transform times are
    # counted once per task file and arm, the classifier and validation times per row.
    for alg, g in df.groupby("algorithm"):
        per_arm = g.groupby(["task_file", "arm"])[["fit_transform_s",
                                                   "test_transform_s"]].max()
        seconds = per_arm.fillna(0).to_numpy().sum()
        for col in ("classifier_fit_s", "val_s"):
            if col in g:
                seconds += g[col].fillna(0).sum()
        ts = pd.to_datetime(g["timestamp"], errors="coerce")
        rows.append(dict(run=name, algorithm=alg, rows=len(g),
                         tasks=g["task_file"].nunique(),
                         datasets=g["dataset"].nunique(),
                         resamples=g["resample"].nunique(),
                         cpu_hours=round(seconds / 3600, 1),
                         first=ts.min(), last=ts.max()))
    return rows


def main() -> None:
    out = Path("results/paper_facts")
    out.mkdir(parents=True, exist_ok=True)
    comp, full = [], None
    for name in RUNS:
        run = Path("results") / name
        if not (run / "raw").exists():
            print(f"skipping {name}: no results/{name}/raw")
            continue
        df = load(run)
        print(f"{name}: {len(df)} rows")
        comp += compute_rows(name, df)
        if name == "full":
            full = df
    c = pd.DataFrame(comp)
    tot = c.groupby("run").agg(rows=("rows", "sum"), tasks=("tasks", "sum"),
                               cpu_hours=("cpu_hours", "sum"), first=("first", "min"),
                               last=("last", "max")).reset_index().assign(algorithm="all")
    pd.concat([c, tot], ignore_index=True).to_csv(out / "compute.csv", index=False)

    if full is not None:
        ok = full[full["status"] == "ok"]
        nf = ok.groupby(["algorithm", "arm"]).agg(
            n_features_mean=("n_features", "mean"), n_features_min=("n_features", "min"),
            n_features_max=("n_features", "max"),
            per_representation=("features_per_representation",
                                lambda s: s.astype(str).value_counts().index[0]))
        nf.round(1).to_csv(out / "n_features.csv")
        ds = ok.groupby("dataset")[["n_train", "n_test", "length", "n_classes"]].first()
        ds.to_csv(out / "datasets.csv")

    def sh(cmd: str) -> str:
        try:
            return subprocess.run(cmd, shell=True, capture_output=True, text=True,
                                  timeout=60).stdout.strip()
        except Exception as e:  # noqa: BLE001
            return f"(failed: {e})"

    lines = ["# CPU", sh("lscpu | grep -E 'Model name|^CPU\\(s\\)|Thread|Socket|MHz'"),
             "", "# Memory", sh("free -g | head -2"),
             "", "# OS", platform.platform(),
             "", "# Python", platform.python_version(),
             "", "# Packages",
             sh("pip list 2>/dev/null | grep -iE "
                "'^(numpy|scipy|scikit-learn|numba|aeon|pandas|joblib|statsmodels) '")]
    (out / "environment.txt").write_text("\n".join(lines) + "\n")
    print(f"written to {out}")


if __name__ == "__main__":
    main()
