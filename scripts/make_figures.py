"""Figures of the paper.

Usage: python scripts/make_figures.py [<output directory>]

Reads the summaries of the full study and of the Hilbert variants and writes, to
``results/figures/`` by default:

- ``fig_q1.pdf``: gain over the raw series from adding each representation (Section 5.1);
- ``fig_mechanism.pdf``: gain from each variant of the Hilbert transform (Section 5.5);
- ``fig_filters.pdf``: frequency responses of the linear filters (Section 3.2).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm  # noqa: E402

plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})
CMAP = LinearSegmentedColormap.from_list(
    "div", ["#c0392b", "#e8a39b", "#f2f1ef", "#9ec3e6", "#2e6fb5"])
ALGS = ["multirocket", "hydra", "kgmtp", "quant", "rdst", "weasel2"]
NAMES = ["MultiRocket", "Hydra", "KG-MTP", "QUANT", "RDST", "WEASEL 2.0"]
REPS = ["diff1", "diff2", "hilbert", "haar", "envelope", "fft_abs", "acf", "ar"]


def heatmap(M, S, cols, path, split=None, vmax=2.0):
    """Gains (rows: algorithms, columns: arms); bold where significant."""
    fig, ax = plt.subplots(figsize=(7.2, 2.5))
    ax.imshow(np.clip(M, -vmax, vmax), cmap=CMAP, norm=TwoSlopeNorm(0, -vmax, vmax),
              aspect="auto")
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M[i, j]
            if np.isnan(v):
                continue
            ax.text(j, i, f"{v:+.2f}".replace("-", "−"), ha="center", va="center",
                    fontsize=7.5, fontweight="bold" if S[i, j] else "normal",
                    color="white" if abs(v) > 1.3 else "#1f1f1f")
    ax.set_xticks(range(len(cols)), cols, fontsize=7)
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(NAMES)), NAMES, fontsize=7.5)
    ax.tick_params(length=0)
    ax.set_xticks(np.arange(-0.5, len(cols)), minor=True)
    ax.set_yticks(np.arange(-0.5, len(NAMES)), minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    for s in ax.spines.values():
        s.set_visible(False)
    if split:
        ax.axvline(split - 0.5, color="#4a4a4a", linewidth=1)
    fig.tight_layout(pad=0.2)
    fig.savefig(path)
    plt.close(fig)


def fig_q1(results: Path, out: Path) -> None:
    c = pd.read_csv(results / "full/summary/comparisons_accuracy.csv")
    c = c[(c["reference"] == "raw") & (c["arm_group"] == "raw_plus_each")]
    M = np.full((6, 8), np.nan)
    S = np.zeros((6, 8), bool)
    for i, a in enumerate(ALGS):
        for j, r in enumerate(REPS):
            row = c[(c["algorithm"] == a) & (c["arm"] == f"raw+{r}")]
            if len(row):
                M[i, j] = row["mean_delta"].iloc[0] * 100
                S[i, j] = row["p_holm"].iloc[0] < 0.05
    cols = ["First\ndifference", "Second\ndifference", "Hilbert", "Haar\nwavelet",
            "Envelope", "Fourier\nmagnitude", "Auto-\ncorrelation", "AR\ncoefficients"]
    heatmap(M, S, cols, out / "fig_q1.pdf", split=4)


def fig_mechanism(results: Path, out: Path) -> None:
    md = (results / "hilbert/summary/hilbert_summary.md").read_text()
    M = np.full((6, 9), np.nan)
    S = np.zeros((6, 9), bool)
    for line in md.splitlines():
        cells = [x.strip() for x in line.strip("|").split("|")]
        if cells and cells[0] in ALGS and len(cells) == 10 and "(" in cells[1]:
            i = ALGS.index(cells[0])
            for j, v in enumerate(cells[1:]):
                m = re.match(r"([+-][\d.]+)(\*?)", v)
                M[i, j] = float(m.group(1))
                S[i, j] = bool(m.group(2))
    cols = ["Hilbert", "45°\nshift", "Random\nphases", "33-tap\nfilter", "9-tap\nfilter",
            "Envelope", "Phase\nonly", "Inst.\nfrequency", "First\ndifference"]
    heatmap(M, S, cols, out / "fig_mechanism.pdf")


def fig_filters(out: Path) -> None:
    f = np.linspace(0, 0.5, 1001)
    w = 2 * np.pi * f

    def fir(half_width):
        n = np.arange(-half_width, half_width + 1)
        h = np.zeros(n.shape)
        odd = n % 2 != 0
        h[odd] = 2 / (np.pi * n[odd])
        h *= np.hamming(len(n))
        return np.abs([np.sum(-h * np.exp(-1j * wi * n)) for wi in w])

    fig, ax = plt.subplots(figsize=(6.2, 2.6))
    ax.plot(f, 2 * np.abs(np.sin(np.pi * f)), color="#c0392b", lw=1.6,
            label="First difference")
    ax.plot(f, 4 * np.sin(np.pi * f) ** 2, color="#e08e0b", lw=1.6, ls="--",
            label="Second difference")
    ax.plot(f, np.where(f > 0, 1, 0), color="#2e6fb5", lw=1.8, label="Hilbert transform")
    ax.plot(f, fir(16), color="#5b8c3a", lw=1.6, label="33-tap Hilbert filter")
    ax.plot(f, fir(4), color="#7d5ba6", lw=1.4, ls=":", label="9-tap Hilbert filter")
    ax.set_xlabel("Frequency (cycles per sample)", fontsize=8)
    ax.set_ylabel("Gain", fontsize=8)
    ax.set_ylim(0, 2.2)
    ax.set_xlim(0, 0.5)
    ax.tick_params(labelsize=7)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    ax.grid(color="#e5e5e5", lw=0.6)
    ax.legend(fontsize=7, frameon=False, loc="upper left")
    fig.tight_layout(pad=0.3)
    fig.savefig(out / "fig_filters.pdf")
    plt.close(fig)


def main(results: Path, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    fig_q1(results, out)
    fig_mechanism(results, out)
    fig_filters(out)
    print(f"figures written to {out}")


if __name__ == "__main__":
    results = Path(__file__).resolve().parents[1] / "results"
    main(results, Path(sys.argv[1]) if len(sys.argv) > 1 else results / "figures")
