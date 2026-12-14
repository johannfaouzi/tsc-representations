# Confirmation of the local Hilbert filter: hypotheses

These hypotheses and criteria were written down on 12 November 2026, before the
confirmation run (`configs/fir.toml`) was started. They are reproduced here unchanged.
Section 5.6 of the paper reports the results.


`configs/fir.toml` tests the 33-tap filter (`hilbert_fir16`) on resamples 10-29, which
played no part in choosing it, for the six algorithms with their default classifiers on
the 142 datasets (`scripts/analyse_fir.py`). Hypotheses and the criteria for calling
each one confirmed (paired Wilcoxon tests over datasets, Holm-corrected within each
algorithm, all 142 datasets; the 30 hold-out datasets are reported alongside):

| Hypothesis | Comparison | Confirmed if |
| --- | --- | --- |
| C1: the filter beats the first difference | raw + filter vs raw + first difference | mean difference positive for at least 5 of 6 algorithms, significant for at least 3 |
| C2: the filter beats the full Hilbert transform for interval and dictionary methods | raw + filter vs raw + Hilbert, QUANT and WEASEL 2.0 | positive and significant for both |
| C3: swapping the first difference for the filter in the published defaults loses nothing, and gains for QUANT and WEASEL 2.0 | MultiRocket, Hydra, WEASEL 2.0: raw + filter vs published; QUANT: its smoothed first difference replaced, vs published; KG-MTP: raw + filter + Hilbert vs raw + first difference + Hilbert (matched budget) | no significant loss for any algorithm, and a significant gain for QUANT and WEASEL 2.0 |
| C4: the same swap in the recommended configurations | raw + filter + Hilbert vs raw + first difference + Hilbert: MultiRocket, Hydra, RDST, WEASEL 2.0 | positive for at least 3 of 4, none significantly negative |

The kernel-length scan (17, 33 and 65 taps) is descriptive: it shows where the band
should start, and will not be used to replace the 33-tap filter in these tests.
