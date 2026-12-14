# Per-dataset selection of representations on the training set

142 datasets, 10 resamples, 6 algorithms. Rows without a validation accuracy: 0. Accuracy differences in points.

## All datasets

| algorithm | rule | reference | best_fixed_arm | n | mean_delta | median_delta | wins | losses | p_wilcoxon |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | selected | published | default+hilbert | 142 | 0.7295 | 0.1321 | 81 | 44 | 0.0000 |
| hydra | margin | published | default+hilbert | 142 | 0.6609 | 0.0000 | 64 | 32 | 0.0001 |
| hydra | selected | best_fixed | default+hilbert | 142 | 0.2605 | 0.0000 | 70 | 64 | 0.5750 |
| hydra | oracle | published | default+hilbert | 142 | 2.1857 | 1.4600 | 136 | 0 | 0.0000 |
| kgmtp | selected | published | published | 142 | 0.1480 | 0.0000 | 54 | 68 | 0.9115 |
| kgmtp | margin | published | published | 142 | 0.1712 | 0.0000 | 42 | 39 | 0.3003 |
| kgmtp | selected | best_fixed | published | 142 | 0.1480 | 0.0000 | 54 | 68 | 0.9115 |
| kgmtp | oracle | published | published | 142 | 1.3460 | 0.8701 | 132 | 0 | 0.0000 |
| multirocket | selected | published | default+hilbert | 142 | 0.4222 | 0.0000 | 64 | 63 | 0.2193 |
| multirocket | margin | published | default+hilbert | 142 | 0.4401 | 0.0000 | 45 | 36 | 0.0286 |
| multirocket | selected | best_fixed | default+hilbert | 142 | 0.1377 | -0.0909 | 46 | 84 | 0.0570 |
| multirocket | oracle | published | default+hilbert | 142 | 1.8229 | 1.2136 | 133 | 0 | 0.0000 |
| quant | selected | published | default+acf@native | 142 | 0.1052 | 0.0000 | 67 | 64 | 0.7469 |
| quant | margin | published | default+acf@native | 142 | 0.0722 | 0.0000 | 46 | 48 | 0.9850 |
| quant | selected | best_fixed | default+acf@native | 142 | -0.1724 | -0.0607 | 56 | 76 | 0.0701 |
| quant | oracle | published | default+acf@native | 142 | 1.8978 | 1.3741 | 135 | 0 | 0.0000 |
| rdst | selected | published | raw+diff1+hilbert | 142 | 0.8115 | 0.3948 | 91 | 38 | 0.0000 |
| rdst | margin | published | raw+diff1+hilbert | 142 | 0.6959 | 0.0607 | 75 | 25 | 0.0000 |
| rdst | selected | best_fixed | raw+diff1+hilbert | 142 | 0.2807 | 0.0000 | 63 | 70 | 0.5768 |
| rdst | oracle | published | raw+diff1+hilbert | 142 | 2.0782 | 1.5564 | 135 | 0 | 0.0000 |
| weasel2 | selected | published | all | 142 | 0.1916 | 0.0000 | 67 | 60 | 0.2193 |
| weasel2 | margin | published | all | 142 | 0.1519 | 0.0000 | 53 | 35 | 0.1402 |
| weasel2 | selected | best_fixed | all | 142 | 0.0103 | -0.1388 | 55 | 80 | 0.0112 |
| weasel2 | oracle | published | all | 142 | 1.5654 | 1.1524 | 137 | 0 | 0.0000 |

## Hold-out datasets (redux30)

| algorithm | rule | reference | best_fixed_arm | n | mean_delta | median_delta | wins | losses | p_wilcoxon |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | selected | published | default+hilbert | 30 | 1.2272 | 0.5643 | 23 | 6 | 0.0003 |
| hydra | margin | published | default+hilbert | 30 | 1.0631 | 0.2707 | 18 | 6 | 0.0028 |
| hydra | selected | best_fixed | default+hilbert | 30 | 0.4698 | 0.1805 | 19 | 9 | 0.0358 |
| hydra | oracle | published | default+hilbert | 30 | 3.1022 | 2.9956 | 30 | 0 | 0.0000 |
| kgmtp | selected | published | published | 30 | 0.3151 | 0.1715 | 18 | 11 | 0.2053 |
| kgmtp | margin | published | published | 30 | 0.2648 | 0.0000 | 13 | 9 | 0.1560 |
| kgmtp | selected | best_fixed | published | 30 | 0.3151 | 0.1715 | 18 | 11 | 0.2053 |
| kgmtp | oracle | published | published | 30 | 1.8643 | 1.6462 | 30 | 0 | 0.0000 |
| multirocket | selected | published | default+hilbert | 30 | 0.7591 | 0.1850 | 19 | 11 | 0.1048 |
| multirocket | margin | published | default+hilbert | 30 | 0.6440 | 0.0000 | 14 | 9 | 0.3146 |
| multirocket | selected | best_fixed | default+hilbert | 30 | 0.2105 | -0.0782 | 14 | 16 | 0.9263 |
| multirocket | oracle | published | default+hilbert | 30 | 2.5097 | 1.8828 | 30 | 0 | 0.0000 |
| quant | selected | published | default+acf@native | 30 | 0.3815 | 0.0330 | 17 | 12 | 0.3250 |
| quant | margin | published | default+acf@native | 30 | 0.2923 | 0.0000 | 11 | 8 | 0.1336 |
| quant | selected | best_fixed | default+acf@native | 30 | 0.3167 | 0.0326 | 17 | 13 | 0.5291 |
| quant | oracle | published | default+acf@native | 30 | 2.2572 | 1.8562 | 30 | 0 | 0.0000 |
| rdst | selected | published | raw+diff1+hilbert | 30 | 1.2976 | 1.0391 | 22 | 6 | 0.0007 |
| rdst | margin | published | raw+diff1+hilbert | 30 | 1.0639 | 0.3092 | 20 | 3 | 0.0007 |
| rdst | selected | best_fixed | raw+diff1+hilbert | 30 | 0.5252 | 0.1680 | 18 | 11 | 0.0480 |
| rdst | oracle | published | raw+diff1+hilbert | 30 | 2.8494 | 2.7208 | 30 | 0 | 0.0000 |
| weasel2 | selected | published | all | 30 | 0.3539 | 0.0000 | 14 | 13 | 0.6480 |
| weasel2 | margin | published | all | 30 | 0.2415 | 0.0000 | 10 | 11 | 0.9729 |
| weasel2 | selected | best_fixed | all | 30 | -0.0587 | -0.0996 | 12 | 16 | 0.3684 |
| weasel2 | oracle | published | all | 30 | 2.0375 | 1.8571 | 30 | 0 | 0.0000 |

## Most often selected arms

| algorithm | selected_arm | share |
| --- | --- | --- |
| hydra | published | 0.2680 |
| hydra | raw | 0.1180 |
| hydra | raw+hilbert | 0.1130 |
| hydra | all | 0.0810 |
| hydra | default+hilbert | 0.0750 |
| kgmtp | published | 0.3730 |
| kgmtp | raw | 0.1040 |
| kgmtp | raw+diff1 | 0.0920 |
| kgmtp | all | 0.0750 |
| kgmtp | raw+envelope | 0.0730 |
| multirocket | published | 0.2800 |
| multirocket | raw | 0.1190 |
| multirocket | raw+hilbert | 0.1090 |
| multirocket | default+hilbert | 0.0850 |
| multirocket | all | 0.0800 |
| quant | published | 0.2280 |
| quant | default+acf@native | 0.0850 |
| quant | default+hilbert@native | 0.0800 |
| quant | all | 0.0620 |
| quant | default+diff1@native | 0.0540 |
| rdst | published | 0.2260 |
| rdst | raw+diff1 | 0.1510 |
| rdst | all | 0.1180 |
| rdst | raw+hilbert | 0.1080 |
| rdst | raw+fft_abs | 0.0810 |
| weasel2 | published | 0.3200 |
| weasel2 | all | 0.1770 |
| weasel2 | raw+diff1 | 0.0840 |
| weasel2 | raw+hilbert | 0.0770 |
| weasel2 | raw | 0.0710 |

## Reproducibility

112180 rows matched with the full study; test accuracies differ in 0 of them (largest difference 0.0000).
