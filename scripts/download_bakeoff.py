"""Download the bake-off results used for the comparison with published results.

Usage: python scripts/download_bakeoff.py [<directory>]

Fetches the per-resample test accuracies of QUANT, RDST, WEASEL 2.0, MultiRocket and Hydra
from the repository of Middlehurst et al. (2024), "Bake off redux", at a fixed commit,
into ``data/bakeoff/`` by default (not versioned). Used by ``scripts/paper_numbers.py``
(Appendix A of the paper).
"""

from __future__ import annotations

import sys
import urllib.request
from pathlib import Path

REPO = "time-series-machine-learning/tsc-bakeoff-2024"
COMMIT = "779ee0c4aaef3eee5952abd291873044da9f97c3"
FILES = [
    "best/QUANT_accuracy.csv",
    "best/RDST_accuracy.csv",
    "best/WEASEL-2_accuracy.csv",
    "convolution/MR_accuracy.csv",
    "convolution/Hydra_accuracy.csv",
]


def main(out: Path) -> None:
    for name in FILES:
        url = f"https://raw.githubusercontent.com/{REPO}/{COMMIT}/results/{name}"
        dest = out / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(url) as r:
            dest.write_bytes(r.read())
        print(f"{dest} ({dest.stat().st_size // 1024} kB)")


if __name__ == "__main__":
    repo = Path(__file__).resolve().parents[1]
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else repo / "data" / "bakeoff")
