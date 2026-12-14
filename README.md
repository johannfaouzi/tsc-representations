# tsc-representations

Code and results for the paper

> Johann Faouzi and Anthony Bagnall. *Which input representations help time series
> classifiers, and why?* Manuscript submitted for publication, 2026.

The study measures how much feeding a classifier the first difference, the Hilbert
transform, the Fourier magnitude or another transform of the series, alongside or
instead of the raw series, changes its accuracy. It covers six algorithms (MultiRocket,
Hydra, KG-MTP, QUANT, RDST and WEASEL 2.0) on the 142 univariate datasets of the bake
off redux (Middlehurst et al., 2024), with 30 resamples each.

This repository holds the code (the `tsrep` package), the configuration of every
experiment, the summaries of the results, and the scripts that produce every table,
figure and number of the paper. The per-task results (about 420 MB) and the saved
probabilities of the output-side experiment (5.6 GB) are archived on Zenodo:
**DOI: [10.5281/zenodo.25192729](https://doi.org/10.5281/zenodo.25192729)**.

## Contents

```
├── configs/                  # one TOML file per experiment, and the dataset lists
├── docs/
│   └── confirmation_hypotheses.md   # hypotheses of the confirmation run (Section 5.6)
├── results/
│   ├── <experiment>/
│   │   ├── config.toml       # the configuration that produced the results
│   │   ├── environment.json  # package versions and machine
│   │   ├── raw/              # per-task results (Zenodo, not in this repository)
│   │   └── summary/          # tables written by the analysis scripts
│   ├── checks/               # own KG-MTP against the official implementation
│   ├── paper_facts/          # compute, feature counts, datasets, balanced accuracy
│   ├── paper_numbers/        # remaining numbers of the paper (scripts/paper_numbers.py)
│   └── figures/              # figures of the paper (scripts/make_figures.py)
├── scripts/                  # analyses, tables and figures of the paper
├── src/tsrep/                # the package
├── tests/
├── requirements-lock.txt     # exact versions used for the experiments
└── pyproject.toml
```

| Module (`src/tsrep/`) | What it does |
| --- | --- |
| `representations.py` | the representations (series-to-series transforms) |
| `cores.py` | each algorithm's feature extractor, applied to one representation |
| `impl/` | own implementations of QUANT and KG-MTP |
| `algorithms.py` | algorithm specifications and the multi-representation pipeline |
| `arms.py` | the configurations compared (arms) |
| `classifiers.py` | downstream classifiers |
| `validation.py` | validation accuracy on the training set (per-dataset selection) |
| `combination.py` | calibrated probabilities and their combination (output side) |
| `data.py`, `config.py`, `runner.py`, `analysis.py`, `cli.py` | data loading, configuration, execution, summaries and the `tsrep` command |

## Installation

Python 3.11 or later. The experiments ran with Python 3.13.5 and the versions in
`requirements-lock.txt`.

```bash
git clone https://github.com/johannfaouzi/tsc-representations
cd tsc-representations
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-lock.txt      # exact versions
pip install -e ".[dev,torch]" --no-deps    # the tsrep package itself
pytest                                     # a few minutes
```

`requirements-lock.txt` pins the CUDA build of PyTorch. On a machine without a GPU,
install the CPU build first (`pip install torch==2.14.1 --index-url
https://download.pytorch.org/whl/cpu`) and remove the `torch` and `nvidia-*` lines from
the file. Without the lock file, `pip install -e ".[dev,torch]"` installs compatible
versions. PyTorch is needed for Hydra.

## Data

The experiments read local files, which are not versioned:

```
datasets/<Name>/<Name>_TRAIN.ts, <Name>_TEST.ts                       # and _eq / _nmv variants
PythonResampleIndices/<Name>/resample<k>Indices_TRAIN.txt, _TEST.txt  # k = 0..29
```

- The 112 UCR datasets are from the [UCR Time Series Classification Archive
  2018](https://doi.org/10.5281/zenodo.11198697), and the 30 newer datasets from the
  [Time Series Classification Bakeoff Redux Datasets
  2024](https://doi.org/10.5281/zenodo.11206358).
- The resample indices are the Python ones released with the bake off redux (links in
  the README of [tsc-bakeoff-2024](https://github.com/time-series-machine-learning/tsc-bakeoff-2024)).
  They index the default training set followed by the default test set, and resample 0
  is the default split.
- When the original files have unequal lengths or missing values, the loader uses the
  `_eq` (equal length) or `_nmv` (no missing values) files, as the bake off redux did
  (18 of the 142 datasets). The file used is recorded in every result row.

`tsrep check-data configs/full.toml` checks that every dataset and resample loads.
`configs/smoke.toml` uses datasets bundled with aeon and needs no data.

## Running an experiment

```bash
tsrep list                            # representations and algorithms
tsrep tasks configs/full.toml         # tasks and arms of an experiment
tsrep run configs/full.toml --n-jobs 40
tsrep analyse results/full            # summary tables
```

Each task (one algorithm, dataset and resample) runs on one thread and writes
`results/<experiment>/raw/<algorithm>/<dataset>/resample<k>.csv`. Finished tasks are
skipped, so the same command resumes an interrupted run, and `--task-index i --n-tasks n`
runs every n-th task only, to split an experiment across machines. `tsrep run` with
`--n-jobs N > 1` limits each process to one thread (numba, PyTorch and BLAS).

| Configuration | Paper | Datasets, resamples | CPU-hours |
| --- | --- | --- | --- |
| `full.toml` | Sections 5.1 to 5.3, Appendices G, H and J | 142, 0 to 29 | 7,217 |
| `q3.toml` | Section 5.4 (per-dataset selection) | 142, 0 to 9 | 4,326 |
| `hilbert.toml` | Section 5.5 (mechanism of the Hilbert gain) | 142, 0 to 9 | 1,112 |
| `fir.toml` | Section 5.6 (confirmation), Appendix I | 142, 10 to 29 | 1,856 |
| `output.toml` | Section 5.7 and Appendix D (output side) | 142, 0 to 9 | 2,237 |
| `placebo.toml` | Appendix B (placebo arm) | 40, 0 to 4 | 62 |
| `smoke.toml` | none: checks that every arm runs (budgets at 10%) | 5 bundled, 0 to 2 | < 1 |

## Reproducing the paper

From the per-task results, either recomputed or downloaded from Zenodo and extracted
into `results/`:

```bash
# Summaries of each experiment
tsrep analyse results/full
tsrep analyse results/q3
tsrep analyse results/output
tsrep analyse results/placebo
python scripts/dataset_properties.py                       # needs datasets/
python scripts/analyse_full.py results/full
python scripts/analyse_q3.py results/q3 results/full
python scripts/analyse_hilbert.py results/hilbert results/full
python scripts/analyse_fir.py results/fir results/full
python scripts/analyse_output.py results/output results/full
python scripts/analyse_probabilities.py results/output     # needs results/output/proba

# Remaining numbers, tables and figures
python scripts/paper_facts.py           # compute, feature counts, datasets
python scripts/balanced_accuracy.py
python scripts/download_bakeoff.py      # reference results of the bake off redux
python scripts/paper_numbers.py
python scripts/make_figures.py
```

| Paper | Source |
| --- | --- |
| Figure 1 (frequency responses) | `scripts/make_figures.py` |
| Figure 2, Tables J9 and J10 (gain of each representation) | `results/full/summary/comparisons_accuracy.csv`, `results/full/summary/extra/q1_by_split.csv`, `specific_arms.csv` |
| Section 5.2 (Hilbert in the published configurations) | `results/full/summary/extra/specific_arms.csv` |
| Section 5.3, Appendix G (groups of algorithms, dataset properties) | `results/full/summary/extra/h2a.csv`, `h2b_spearman.csv` |
| Section 5.4 (per-dataset selection) | `results/q3/summary/`, `results/paper_numbers/selection.csv`, `headroom.csv` |
| Section 5.5, Figure 3 (mechanism) | `results/hilbert/summary/` |
| Section 5.6, Appendix I (confirmation, kernel length) | `results/fir/summary/` |
| Section 5.7, Appendix D (output side) | `results/output/summary/`, `results/paper_numbers/interaction.csv` |
| Appendix A (implementations) | `results/checks/`, `results/paper_numbers/published_check.csv` |
| Appendix B (feature budgets, placebo) | `results/paper_facts/n_features.csv`, `results/paper_numbers/placebo.csv` |
| Appendices E and F (datasets, compute) | `results/paper_facts/` |
| Appendix H (mean accuracies) | `results/paper_numbers/baselines.csv` |
| Appendix J (balanced accuracy) | `results/paper_facts/balanced_accuracy_*.csv` |

The KG-MTP row of the comparison with published results uses the results of the
official KG-MTP code on the 142 datasets, which `scripts/paper_numbers.py` reads with
`--kgmtp-reference <csv>` (same format as the bake-off files).
`scripts/compare_kgmtp_official.py` compares the own KG-MTP with the official code on
five datasets (`results/checks/`); the official code has no licence, so it is not
included.

## Representations and algorithms

| Name | Type | Definition |
| --- | --- | --- |
| `raw` | linear | the series |
| `diff1`, `diff2` | linear | first and second differences |
| `diff1_smooth` | linear | first difference with a 5-point moving average (QUANT) |
| `hilbert` | linear | Hilbert transform, `-scipy.signal.hilbert(x).imag` |
| `haar` | linear | Haar wavelet coefficients, length padded to a power of 2 |
| `envelope` | nonlinear | magnitude of the analytic signal |
| `fft_abs` | nonlinear | magnitude of the real Fourier transform |
| `acf` | nonlinear | autocorrelation, lags 1 to m/2 |
| `ar` | nonlinear | Yule-Walker autoregressive coefficients |

`tsrep list` also shows the variants of the Hilbert transform used in Sections 5.5 and
5.6. An **arm** is a list of representations: each representation gets its own copy of
the algorithm's feature extractor, and the features are concatenated before the
classifier. In every arm except `published` (the algorithm's published configuration)
and the arms marked `@native`, the algorithm's feature budget is split evenly across
the representations, so "raw + Hilbert" has about as many features as "raw" alone. The
seed of each extractor depends on the representation, not on its position, so the raw
series gets the same kernels or shapelets in every arm.

| Name | Algorithm | Feature extractor | Default classifier |
| --- | --- | --- | --- |
| `multirocket` | MultiRocket | aeon | ridge, standardised features |
| `hydra` | Hydra | aeon | ridge, settings of aeon's classifier |
| `kgmtp` | KG-MTP | own implementation | ridge, standardised features |
| `quant` | QUANT | own implementation | extra trees (200 trees) |
| `rdst` | RDST | aeon | ridge, settings of aeon's classifier |
| `weasel2` | WEASEL 2.0 | aeon | ridge, settings of aeon's classifier |

Appendix A of the paper describes the settings. The own QUANT matches aeon's to float32
precision (tests), and the own KG-MTP reproduces the official code.

## Result format

One CSV per task, one row per arm and classifier, with the arm and its representations,
the classifier, the test accuracy, balanced accuracy and log loss, the feature counts
(total and per representation), the timings, the dataset file and shape, and, where
computed, the validation accuracy on the training set. `results/README.md` describes
the folders.

## Licence and citation

BSD 3-Clause License (`LICENSE`). If you use this code or these results, please cite
the paper (`CITATION.cff`).
