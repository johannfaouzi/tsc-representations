"""Balanced accuracy of the full study and of the output run (Appendix J).

Usage, from the repository root:

    python scripts/balanced_accuracy.py

Writes ``results/paper_facts/balanced_accuracy_full.csv`` and
``results/paper_facts/balanced_accuracy_output.csv``: balanced accuracy and accuracy
averaged over resamples, per algorithm, arm (and classifier for the output run) and
dataset, from ``results/full/raw`` and ``results/output/raw``.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tsrep.analysis import load_results  # noqa: E402

OUT = Path("results/paper_facts")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for run, keys in [("full", ["algorithm", "arm"]),
                      ("output", ["algorithm", "arm", "classifier"])]:
        root = Path("results") / run
        if not (root / "raw").exists():
            print(f"skipping {run}: no results/{run}/raw")
            continue
        df = load_results(root)
        df = df[df["status"] == "ok"]
        g = (df.groupby([*keys, "dataset"])
               .agg(balanced_accuracy=("balanced_accuracy", "mean"),
                    accuracy=("accuracy", "mean"),
                    n_resamples=("resample", "nunique"))
               .reset_index())
        g.to_csv(OUT / f"balanced_accuracy_{run}.csv", index=False)
        print(f"{run}: {len(g)} rows")


if __name__ == "__main__":
    main()
