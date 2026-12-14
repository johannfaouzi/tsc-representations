# Summary: output

142 datasets, 10 resamples, 6 algorithms, 214260 result rows (0 errors). Metric: accuracy, averaged over resamples per dataset; deltas are in accuracy (0-1 scale).

## Raw + one representation vs raw only (mean delta)

![grid](grid_mean_delta_accuracy.png)

| row | hilbert |
| --- | --- |
| hydra / ensemble | 0.0017 |
| hydra / ensemble_all | 0.0010 |
| hydra / extratrees50 | 0.0021 |
| hydra / gaussiannb | 0.0056 |
| hydra / ridge_hydra | 0.0028 |
| kgmtp / ensemble | 0.0014 |
| kgmtp / ensemble_all | 0.0014 |
| kgmtp / extratrees50 | 0.0013 |
| kgmtp / gaussiannb | 0.0074 |
| kgmtp / ridge | 0.0024 |
| multirocket / ensemble | 0.0014 |
| multirocket / ensemble_all | 0.0018 |
| multirocket / extratrees50 | 0.0011 |
| multirocket / gaussiannb | 0.0041 |
| multirocket / ridge | 0.0015 |
| quant / ensemble | 0.0050 |
| quant / ensemble_all | 0.0086 |
| quant / extratrees | 0.0053 |
| quant / gaussiannb | 0.0311 |
| quant / ridge | 0.0148 |
| rdst / ensemble | 0.0019 |
| rdst / ensemble_all | 0.0013 |
| rdst / extratrees50 | 0.0012 |
| rdst / mixednb_rdst | 0.0128 |
| rdst / ridge_rdst | 0.0033 |
| weasel2 / ensemble | 0.0051 |
| weasel2 / ensemble_all | 0.0043 |
| weasel2 / extratrees50 | 0.0070 |
| weasel2 / multinomialnb | 0.0056 |
| weasel2 / ridge_weasel | 0.0053 |

## Default plus or minus one, and custom arms, vs published

Arms with an `@native` suffix keep each representation at its native size, so they differ from the published default by one representation only.

| algorithm | classifier | reference | arm | n_datasets | mean_arm | mean_delta | wins | draws | losses | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | ensemble | published | default+hilbert | 142 | 0.8673 | 0.0027 | 76 | 11 | 55 | 0.0085 |
| hydra | ensemble | published | all | 142 | 0.8642 | -0.0005 | 62 | 10 | 70 | 0.7030 |
| hydra | ensemble_all | published | default+hilbert | 142 | 0.8598 | 0.0024 | 76 | 9 | 57 | 0.0378 |
| hydra | ensemble_all | published | all | 142 | 0.8582 | 0.0008 | 64 | 8 | 70 | 1.0000 |
| hydra | extratrees50 | published | default+hilbert | 142 | 0.8482 | 0.0040 | 84 | 5 | 53 | 0.0021 |
| hydra | extratrees50 | published | all | 142 | 0.8450 | 0.0009 | 66 | 6 | 70 | 1.0000 |
| hydra | gaussiannb | published | default+hilbert | 142 | 0.6851 | 0.0063 | 86 | 1 | 55 | 0.0023 |
| hydra | gaussiannb | published | all | 142 | 0.6479 | -0.0309 | 55 | 1 | 86 | 0.0026 |
| hydra | ridge_hydra | published | default+hilbert | 142 | 0.8621 | 0.0047 | 90 | 11 | 41 | 0.0000 |
| hydra | ridge_hydra | published | all | 142 | 0.8595 | 0.0021 | 59 | 9 | 74 | 1.0000 |
| kgmtp | ensemble | published | raw+diff1+hilbert | 142 | 0.8760 | -0.0009 | 56 | 14 | 72 | 0.0203 |
| kgmtp | ensemble | published | all | 142 | 0.8729 | -0.0039 | 42 | 10 | 90 | 0.0003 |
| kgmtp | ensemble_all | published | raw+diff1+hilbert | 62 | 0.8732 | -0.0005 | 25 | 7 | 30 | 0.3207 |
| kgmtp | ensemble_all | published | all | 62 | 0.8723 | -0.0014 | 19 | 2 | 41 | 0.1372 |
| kgmtp | extratrees50 | published | raw+diff1+hilbert | 142 | 0.8620 | -0.0002 | 63 | 14 | 65 | 0.3643 |
| kgmtp | extratrees50 | published | all | 142 | 0.8599 | -0.0023 | 43 | 13 | 86 | 0.0057 |
| kgmtp | gaussiannb | published | all | 62 | 0.6727 | 0.0088 | 38 | 0 | 24 | 0.3005 |
| kgmtp | gaussiannb | published | raw+diff1+hilbert | 62 | 0.6648 | 0.0009 | 29 | 2 | 31 | 1.0000 |
| kgmtp | ridge | published | raw+diff1+hilbert | 142 | 0.8754 | -0.0000 | 53 | 34 | 55 | 0.8891 |
| kgmtp | ridge | published | all | 142 | 0.8707 | -0.0048 | 37 | 12 | 93 | 0.0002 |
| multirocket | ensemble | published | default+hilbert | 142 | 0.8712 | 0.0025 | 83 | 9 | 50 | 0.0007 |
| multirocket | ensemble | published | all | 142 | 0.8692 | 0.0005 | 60 | 9 | 73 | 0.9544 |
| multirocket | ensemble_all | published | all | 62 | 0.8680 | 0.0034 | 27 | 2 | 33 | 1.0000 |
| multirocket | ensemble_all | published | default+hilbert | 62 | 0.8677 | 0.0031 | 39 | 2 | 21 | 0.0270 |
| multirocket | extratrees50 | published | default+hilbert | 142 | 0.8578 | 0.0027 | 86 | 9 | 47 | 0.0002 |
| multirocket | extratrees50 | published | all | 142 | 0.8562 | 0.0011 | 61 | 12 | 69 | 0.8323 |
| multirocket | gaussiannb | published | all | 62 | 0.6649 | 0.0300 | 44 | 0 | 18 | 0.0001 |
| multirocket | gaussiannb | published | default+hilbert | 62 | 0.6468 | 0.0119 | 46 | 1 | 15 | 0.0001 |
| multirocket | ridge | published | default+hilbert | 142 | 0.8702 | 0.0028 | 83 | 12 | 47 | 0.0002 |
| multirocket | ridge | published | all | 142 | 0.8663 | -0.0011 | 51 | 10 | 81 | 0.1456 |
| quant | ensemble | published | default+hilbert@native | 142 | 0.8542 | 0.0019 | 74 | 17 | 51 | 0.0152 |
| quant | ensemble | published | all | 142 | 0.8505 | -0.0018 | 52 | 3 | 87 | 0.0152 |
| quant | ensemble_all | published | default+hilbert@native | 61 | 0.8490 | 0.0038 | 38 | 2 | 21 | 0.0120 |
| quant | ensemble_all | published | all | 61 | 0.8482 | 0.0031 | 34 | 3 | 24 | 0.0983 |
| quant | extratrees | published | default+hilbert@native | 142 | 0.8557 | 0.0011 | 73 | 10 | 59 | 0.4220 |
| quant | extratrees | published | all | 142 | 0.8504 | -0.0042 | 40 | 6 | 96 | 0.0000 |
| quant | gaussiannb | published | all | 61 | 0.7134 | 0.0203 | 41 | 0 | 20 | 0.0063 |
| quant | gaussiannb | published | default+hilbert@native | 61 | 0.7103 | 0.0172 | 44 | 0 | 17 | 0.0000 |
| quant | ridge | published | all | 142 | 0.8151 | 0.0137 | 84 | 2 | 56 | 0.0029 |
| quant | ridge | published | default+hilbert@native | 142 | 0.8065 | 0.0051 | 94 | 7 | 41 | 0.0000 |
| rdst | ensemble | published | raw+diff1+hilbert | 142 | 0.8700 | 0.0032 | 80 | 7 | 55 | 0.0008 |
| rdst | ensemble | published | all | 142 | 0.8638 | -0.0031 | 66 | 3 | 73 | 0.5427 |
| rdst | ensemble_all | published | raw+diff1+hilbert | 142 | 0.8624 | 0.0026 | 87 | 8 | 47 | 0.0010 |
| rdst | ensemble_all | published | all | 142 | 0.8563 | -0.0035 | 70 | 5 | 67 | 0.6950 |
| rdst | extratrees50 | published | raw+diff1+hilbert | 142 | 0.8584 | 0.0023 | 81 | 11 | 50 | 0.0012 |
| rdst | extratrees50 | published | all | 142 | 0.8574 | 0.0013 | 80 | 7 | 55 | 0.0690 |
| rdst | mixednb_rdst | published | raw+diff1+hilbert | 142 | 0.6744 | 0.0163 | 89 | 2 | 51 | 0.0026 |
| rdst | mixednb_rdst | published | all | 142 | 0.6425 | -0.0155 | 65 | 1 | 76 | 0.1020 |
| rdst | ridge_rdst | published | raw+diff1+hilbert | 142 | 0.8675 | 0.0053 | 87 | 11 | 44 | 0.0000 |
| rdst | ridge_rdst | published | all | 142 | 0.8641 | 0.0019 | 79 | 3 | 60 | 0.0125 |
| weasel2 | ensemble | published | all | 142 | 0.8623 | 0.0041 | 84 | 8 | 50 | 0.0004 |
| weasel2 | ensemble | published | default+hilbert | 142 | 0.8590 | 0.0008 | 66 | 8 | 68 | 0.4814 |
| weasel2 | ensemble_all | published | all | 142 | 0.8512 | 0.0029 | 75 | 6 | 61 | 0.0751 |
| weasel2 | ensemble_all | published | default+hilbert | 142 | 0.8497 | 0.0015 | 69 | 4 | 69 | 0.2217 |
| weasel2 | extratrees50 | published | all | 142 | 0.8372 | 0.0102 | 90 | 5 | 47 | 0.0000 |
| weasel2 | extratrees50 | published | default+hilbert | 142 | 0.8339 | 0.0069 | 95 | 6 | 41 | 0.0000 |
| weasel2 | multinomialnb | published | all | 142 | 0.7741 | 0.0087 | 62 | 1 | 79 | 0.9869 |
| weasel2 | multinomialnb | published | default+hilbert | 142 | 0.7653 | -0.0002 | 51 | 2 | 89 | 0.0801 |
| weasel2 | ridge_weasel | published | all | 142 | 0.8601 | 0.0018 | 80 | 7 | 55 | 0.0109 |
| weasel2 | ridge_weasel | published | default+hilbert | 142 | 0.8586 | 0.0003 | 67 | 5 | 70 | 0.8838 |

## All comparisons

| algorithm | classifier | reference | arm | n_datasets | mean_arm | mean_delta | wins | draws | losses | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | ensemble | raw | default+hilbert | 142 | 0.8673 | 0.0027 | 84 | 6 | 52 | 0.0033 |
| hydra | ensemble | raw | raw+hilbert | 142 | 0.8663 | 0.0017 | 75 | 6 | 61 | 0.4331 |
| hydra | ensemble | raw | published | 142 | 0.8647 | 0.0000 | 75 | 6 | 61 | 0.4687 |
| hydra | ensemble | raw | all | 142 | 0.8642 | -0.0004 | 70 | 7 | 65 | 0.5799 |
| hydra | ensemble_all | raw | default+hilbert | 142 | 0.8598 | 0.0022 | 79 | 6 | 57 | 0.0361 |
| hydra | ensemble_all | raw | raw+hilbert | 142 | 0.8586 | 0.0010 | 67 | 12 | 63 | 0.6422 |
| hydra | ensemble_all | raw | all | 142 | 0.8582 | 0.0006 | 78 | 5 | 59 | 0.5266 |
| hydra | ensemble_all | raw | published | 142 | 0.8574 | -0.0002 | 68 | 6 | 68 | 0.6467 |
| hydra | extratrees50 | raw | default+hilbert | 142 | 0.8482 | 0.0028 | 77 | 5 | 60 | 0.1814 |
| hydra | extratrees50 | raw | raw+hilbert | 142 | 0.8475 | 0.0021 | 68 | 7 | 67 | 0.6176 |
| hydra | extratrees50 | raw | all | 142 | 0.8450 | -0.0004 | 62 | 6 | 74 | 1.0000 |
| hydra | extratrees50 | raw | published | 142 | 0.8441 | -0.0012 | 69 | 7 | 66 | 1.0000 |
| hydra | gaussiannb | raw | default+hilbert | 142 | 0.6851 | 0.0078 | 78 | 0 | 64 | 0.0935 |
| hydra | gaussiannb | raw | raw+hilbert | 142 | 0.6829 | 0.0056 | 87 | 2 | 53 | 0.0014 |
| hydra | gaussiannb | raw | published | 142 | 0.6788 | 0.0015 | 69 | 1 | 72 | 0.9696 |
| hydra | gaussiannb | raw | all | 142 | 0.6479 | -0.0294 | 51 | 2 | 89 | 0.0001 |
| hydra | ridge_hydra | raw | default+hilbert | 142 | 0.8621 | 0.0033 | 83 | 9 | 50 | 0.0006 |
| hydra | ridge_hydra | raw | raw+hilbert | 142 | 0.8616 | 0.0028 | 88 | 7 | 47 | 0.0007 |
| hydra | ridge_hydra | raw | all | 142 | 0.8595 | 0.0007 | 74 | 5 | 63 | 0.5483 |
| hydra | ridge_hydra | raw | published | 142 | 0.8574 | -0.0014 | 71 | 8 | 63 | 0.9239 |
| kgmtp | ensemble | raw | published | 142 | 0.8768 | 0.0035 | 90 | 8 | 44 | 0.0000 |
| kgmtp | ensemble | raw | raw+diff1+hilbert | 142 | 0.8760 | 0.0027 | 87 | 10 | 45 | 0.0001 |
| kgmtp | ensemble | raw | raw+hilbert | 142 | 0.8747 | 0.0014 | 75 | 12 | 55 | 0.0102 |
| kgmtp | ensemble | raw | all | 142 | 0.8729 | -0.0004 | 63 | 9 | 70 | 0.9848 |
| kgmtp | ensemble_all | raw | published | 62 | 0.8738 | 0.0033 | 33 | 2 | 27 | 0.2453 |
| kgmtp | ensemble_all | raw | raw+diff1+hilbert | 62 | 0.8732 | 0.0028 | 34 | 5 | 23 | 0.2453 |
| kgmtp | ensemble_all | raw | all | 62 | 0.8723 | 0.0019 | 27 | 5 | 30 | 0.7597 |
| kgmtp | ensemble_all | raw | raw+hilbert | 62 | 0.8719 | 0.0014 | 30 | 5 | 27 | 0.4574 |
| kgmtp | extratrees50 | raw | published | 142 | 0.8622 | 0.0031 | 75 | 9 | 58 | 0.0258 |
| kgmtp | extratrees50 | raw | raw+diff1+hilbert | 142 | 0.8620 | 0.0029 | 80 | 11 | 51 | 0.0108 |
| kgmtp | extratrees50 | raw | raw+hilbert | 142 | 0.8604 | 0.0013 | 70 | 12 | 60 | 0.1805 |
| kgmtp | extratrees50 | raw | all | 142 | 0.8599 | 0.0008 | 65 | 7 | 70 | 0.9825 |
| kgmtp | gaussiannb | raw | raw+hilbert | 62 | 0.6732 | 0.0074 | 40 | 2 | 20 | 0.0295 |
| kgmtp | gaussiannb | raw | all | 62 | 0.6727 | 0.0068 | 35 | 1 | 26 | 0.8780 |
| kgmtp | gaussiannb | raw | raw+diff1+hilbert | 62 | 0.6648 | -0.0010 | 31 | 1 | 30 | 1.0000 |
| kgmtp | gaussiannb | raw | published | 62 | 0.6639 | -0.0020 | 31 | 0 | 31 | 1.0000 |
| kgmtp | ridge | raw | published | 142 | 0.8754 | 0.0043 | 95 | 11 | 36 | 0.0000 |
| kgmtp | ridge | raw | raw+diff1+hilbert | 142 | 0.8754 | 0.0043 | 96 | 14 | 32 | 0.0000 |
| kgmtp | ridge | raw | raw+hilbert | 142 | 0.8735 | 0.0024 | 81 | 11 | 50 | 0.0001 |
| kgmtp | ridge | raw | all | 142 | 0.8707 | -0.0004 | 68 | 10 | 64 | 0.4001 |
| multirocket | ensemble | raw | default+hilbert | 142 | 0.8712 | 0.0025 | 88 | 11 | 43 | 0.0004 |
| multirocket | ensemble | raw | raw+hilbert | 142 | 0.8700 | 0.0014 | 80 | 12 | 50 | 0.0242 |
| multirocket | ensemble | raw | all | 142 | 0.8692 | 0.0006 | 61 | 8 | 73 | 1.0000 |
| multirocket | ensemble | raw | published | 142 | 0.8687 | 0.0001 | 63 | 14 | 65 | 1.0000 |
| multirocket | ensemble_all | raw | all | 62 | 0.8680 | 0.0026 | 30 | 3 | 29 | 1.0000 |
| multirocket | ensemble_all | raw | default+hilbert | 62 | 0.8677 | 0.0023 | 30 | 6 | 26 | 0.4926 |
| multirocket | ensemble_all | raw | raw+hilbert | 62 | 0.8672 | 0.0018 | 34 | 3 | 25 | 0.4926 |
| multirocket | ensemble_all | raw | published | 62 | 0.8646 | -0.0008 | 29 | 4 | 29 | 1.0000 |
| multirocket | extratrees50 | raw | default+hilbert | 142 | 0.8578 | 0.0025 | 78 | 9 | 55 | 0.0256 |
| multirocket | extratrees50 | raw | raw+hilbert | 142 | 0.8565 | 0.0011 | 78 | 8 | 56 | 0.1469 |
| multirocket | extratrees50 | raw | all | 142 | 0.8562 | 0.0009 | 63 | 9 | 70 | 0.8323 |
| multirocket | extratrees50 | raw | published | 142 | 0.8551 | -0.0002 | 59 | 10 | 73 | 0.8323 |
| multirocket | gaussiannb | raw | all | 62 | 0.6649 | 0.0122 | 40 | 0 | 22 | 0.1293 |
| multirocket | gaussiannb | raw | raw+hilbert | 62 | 0.6568 | 0.0041 | 37 | 1 | 24 | 0.1756 |
| multirocket | gaussiannb | raw | default+hilbert | 62 | 0.6468 | -0.0059 | 26 | 0 | 36 | 0.1756 |
| multirocket | gaussiannb | raw | published | 62 | 0.6349 | -0.0178 | 13 | 0 | 49 | 0.0000 |
| multirocket | ridge | raw | default+hilbert | 142 | 0.8702 | 0.0031 | 93 | 11 | 38 | 0.0000 |
| multirocket | ridge | raw | raw+hilbert | 142 | 0.8686 | 0.0015 | 76 | 13 | 53 | 0.0026 |
| multirocket | ridge | raw | published | 142 | 0.8674 | 0.0003 | 78 | 15 | 49 | 0.2021 |
| multirocket | ridge | raw | all | 142 | 0.8663 | -0.0008 | 61 | 8 | 73 | 0.7198 |
| quant | ensemble | raw | default+hilbert@native | 142 | 0.8542 | 0.0378 | 124 | 2 | 16 | 0.0000 |
| quant | ensemble | raw | published | 142 | 0.8523 | 0.0359 | 117 | 4 | 21 | 0.0000 |
| quant | ensemble | raw | all | 142 | 0.8505 | 0.0341 | 105 | 4 | 33 | 0.0000 |
| quant | ensemble | raw | raw+hilbert | 142 | 0.8214 | 0.0050 | 87 | 8 | 47 | 0.0001 |
| quant | ensemble_all | raw | default+hilbert@native | 61 | 0.8490 | 0.0359 | 46 | 1 | 14 | 0.0000 |
| quant | ensemble_all | raw | all | 61 | 0.8482 | 0.0352 | 46 | 2 | 13 | 0.0000 |
| quant | ensemble_all | raw | published | 61 | 0.8452 | 0.0321 | 42 | 1 | 18 | 0.0000 |
| quant | ensemble_all | raw | raw+hilbert | 61 | 0.8216 | 0.0086 | 39 | 1 | 21 | 0.0029 |
| quant | extratrees | raw | default+hilbert@native | 142 | 0.8557 | 0.0397 | 119 | 8 | 15 | 0.0000 |
| quant | extratrees | raw | published | 142 | 0.8546 | 0.0386 | 115 | 6 | 21 | 0.0000 |
| quant | extratrees | raw | all | 142 | 0.8504 | 0.0344 | 102 | 6 | 34 | 0.0000 |
| quant | extratrees | raw | raw+hilbert | 142 | 0.8213 | 0.0053 | 83 | 7 | 52 | 0.0005 |
| quant | gaussiannb | raw | all | 61 | 0.7134 | 0.0581 | 41 | 0 | 20 | 0.0005 |
| quant | gaussiannb | raw | default+hilbert@native | 61 | 0.7103 | 0.0550 | 43 | 0 | 18 | 0.0005 |
| quant | gaussiannb | raw | published | 61 | 0.6931 | 0.0378 | 35 | 0 | 26 | 0.0424 |
| quant | gaussiannb | raw | raw+hilbert | 61 | 0.6864 | 0.0311 | 39 | 2 | 20 | 0.0008 |
| quant | ridge | raw | all | 142 | 0.8151 | 0.0529 | 116 | 1 | 25 | 0.0000 |
| quant | ridge | raw | default+hilbert@native | 142 | 0.8065 | 0.0443 | 120 | 1 | 21 | 0.0000 |
| quant | ridge | raw | published | 142 | 0.8014 | 0.0392 | 112 | 5 | 25 | 0.0000 |
| quant | ridge | raw | raw+hilbert | 142 | 0.7770 | 0.0148 | 112 | 5 | 25 | 0.0000 |
| rdst | ensemble | raw | raw+diff1+hilbert | 142 | 0.8700 | 0.0032 | 80 | 7 | 55 | 0.0008 |
| rdst | ensemble | raw | raw+hilbert | 142 | 0.8687 | 0.0019 | 74 | 10 | 58 | 0.0855 |
| rdst | ensemble | raw | published | 142 | 0.8668 | 0.0000 | 0 | 142 | 0 |  |
| rdst | ensemble | raw | all | 142 | 0.8638 | -0.0031 | 66 | 3 | 73 | 0.5427 |
| rdst | ensemble_all | raw | raw+diff1+hilbert | 142 | 0.8624 | 0.0026 | 87 | 8 | 47 | 0.0010 |
| rdst | ensemble_all | raw | raw+hilbert | 142 | 0.8610 | 0.0013 | 77 | 7 | 58 | 0.1854 |
| rdst | ensemble_all | raw | published | 142 | 0.8597 | 0.0000 | 0 | 142 | 0 |  |
| rdst | ensemble_all | raw | all | 142 | 0.8563 | -0.0035 | 70 | 5 | 67 | 0.6950 |
| rdst | extratrees50 | raw | raw+diff1+hilbert | 142 | 0.8584 | 0.0023 | 81 | 11 | 50 | 0.0012 |
| rdst | extratrees50 | raw | all | 142 | 0.8574 | 0.0013 | 80 | 7 | 55 | 0.0690 |
| rdst | extratrees50 | raw | raw+hilbert | 142 | 0.8572 | 0.0012 | 74 | 8 | 60 | 0.1081 |
| rdst | extratrees50 | raw | published | 142 | 0.8561 | 0.0000 | 0 | 142 | 0 |  |
| rdst | mixednb_rdst | raw | raw+diff1+hilbert | 142 | 0.6744 | 0.0163 | 89 | 2 | 51 | 0.0026 |
| rdst | mixednb_rdst | raw | raw+hilbert | 142 | 0.6708 | 0.0128 | 86 | 5 | 51 | 0.0026 |
| rdst | mixednb_rdst | raw | published | 142 | 0.6580 | 0.0000 | 0 | 142 | 0 |  |
| rdst | mixednb_rdst | raw | all | 142 | 0.6425 | -0.0155 | 65 | 1 | 76 | 0.1020 |
| rdst | ridge_rdst | raw | raw+diff1+hilbert | 142 | 0.8675 | 0.0053 | 87 | 11 | 44 | 0.0000 |
| rdst | ridge_rdst | raw | raw+hilbert | 142 | 0.8656 | 0.0033 | 85 | 7 | 50 | 0.0001 |
| rdst | ridge_rdst | raw | all | 142 | 0.8641 | 0.0019 | 79 | 3 | 60 | 0.0125 |
| rdst | ridge_rdst | raw | published | 142 | 0.8622 | 0.0000 | 0 | 142 | 0 |  |
| weasel2 | ensemble | raw | all | 142 | 0.8623 | 0.0125 | 103 | 4 | 35 | 0.0000 |
| weasel2 | ensemble | raw | default+hilbert | 142 | 0.8590 | 0.0092 | 105 | 4 | 33 | 0.0000 |
| weasel2 | ensemble | raw | published | 142 | 0.8582 | 0.0084 | 101 | 4 | 37 | 0.0000 |
| weasel2 | ensemble | raw | raw+hilbert | 142 | 0.8549 | 0.0051 | 98 | 11 | 33 | 0.0000 |
| weasel2 | ensemble_all | raw | all | 142 | 0.8512 | 0.0106 | 101 | 3 | 38 | 0.0000 |
| weasel2 | ensemble_all | raw | default+hilbert | 142 | 0.8497 | 0.0091 | 105 | 3 | 34 | 0.0000 |
| weasel2 | ensemble_all | raw | published | 142 | 0.8482 | 0.0076 | 99 | 4 | 39 | 0.0000 |
| weasel2 | ensemble_all | raw | raw+hilbert | 142 | 0.8449 | 0.0043 | 97 | 3 | 42 | 0.0000 |
| weasel2 | extratrees50 | raw | all | 142 | 0.8372 | 0.0119 | 93 | 6 | 43 | 0.0000 |
| weasel2 | extratrees50 | raw | default+hilbert | 142 | 0.8339 | 0.0086 | 103 | 4 | 35 | 0.0000 |
| weasel2 | extratrees50 | raw | raw+hilbert | 142 | 0.8323 | 0.0070 | 99 | 7 | 36 | 0.0000 |
| weasel2 | extratrees50 | raw | published | 142 | 0.8270 | 0.0017 | 75 | 5 | 62 | 0.1846 |
| weasel2 | multinomialnb | raw | all | 142 | 0.7741 | 0.0228 | 96 | 1 | 45 | 0.0000 |
| weasel2 | multinomialnb | raw | published | 142 | 0.7654 | 0.0141 | 107 | 4 | 31 | 0.0000 |
| weasel2 | multinomialnb | raw | default+hilbert | 142 | 0.7653 | 0.0139 | 96 | 2 | 44 | 0.0000 |
| weasel2 | multinomialnb | raw | raw+hilbert | 142 | 0.7569 | 0.0056 | 89 | 2 | 51 | 0.0194 |
| weasel2 | ridge_weasel | raw | all | 142 | 0.8601 | 0.0119 | 99 | 5 | 38 | 0.0000 |
| weasel2 | ridge_weasel | raw | default+hilbert | 142 | 0.8586 | 0.0104 | 107 | 6 | 29 | 0.0000 |
| weasel2 | ridge_weasel | raw | published | 142 | 0.8583 | 0.0101 | 107 | 6 | 29 | 0.0000 |
| weasel2 | ridge_weasel | raw | raw+hilbert | 142 | 0.8535 | 0.0053 | 101 | 5 | 36 | 0.0000 |
| hydra | ensemble | published | default+hilbert | 142 | 0.8673 | 0.0027 | 76 | 11 | 55 | 0.0085 |
| hydra | ensemble | published | raw+hilbert | 142 | 0.8663 | 0.0017 | 66 | 4 | 72 | 0.8259 |
| hydra | ensemble | published | raw | 142 | 0.8647 | -0.0000 | 61 | 6 | 75 | 0.7030 |
| hydra | ensemble | published | all | 142 | 0.8642 | -0.0005 | 62 | 10 | 70 | 0.7030 |
| hydra | ensemble_all | published | default+hilbert | 142 | 0.8598 | 0.0024 | 76 | 9 | 57 | 0.0378 |
| hydra | ensemble_all | published | raw+hilbert | 142 | 0.8586 | 0.0012 | 68 | 5 | 69 | 1.0000 |
| hydra | ensemble_all | published | all | 142 | 0.8582 | 0.0008 | 64 | 8 | 70 | 1.0000 |
| hydra | ensemble_all | published | raw | 142 | 0.8576 | 0.0002 | 68 | 6 | 68 | 1.0000 |
| hydra | extratrees50 | published | default+hilbert | 142 | 0.8482 | 0.0040 | 84 | 5 | 53 | 0.0021 |
| hydra | extratrees50 | published | raw+hilbert | 142 | 0.8475 | 0.0033 | 73 | 9 | 60 | 0.2031 |
| hydra | extratrees50 | published | raw | 142 | 0.8454 | 0.0012 | 66 | 7 | 69 | 1.0000 |
| hydra | extratrees50 | published | all | 142 | 0.8450 | 0.0009 | 66 | 6 | 70 | 1.0000 |
| hydra | gaussiannb | published | default+hilbert | 142 | 0.6851 | 0.0063 | 86 | 1 | 55 | 0.0023 |
| hydra | gaussiannb | published | raw+hilbert | 142 | 0.6829 | 0.0041 | 76 | 0 | 66 | 0.1053 |
| hydra | gaussiannb | published | raw | 142 | 0.6773 | -0.0015 | 72 | 1 | 69 | 0.9696 |
| hydra | gaussiannb | published | all | 142 | 0.6479 | -0.0309 | 55 | 1 | 86 | 0.0026 |
| hydra | ridge_hydra | published | default+hilbert | 142 | 0.8621 | 0.0047 | 90 | 11 | 41 | 0.0000 |
| hydra | ridge_hydra | published | raw+hilbert | 142 | 0.8616 | 0.0043 | 76 | 5 | 61 | 0.1406 |
| hydra | ridge_hydra | published | all | 142 | 0.8595 | 0.0021 | 59 | 9 | 74 | 1.0000 |
| hydra | ridge_hydra | published | raw | 142 | 0.8588 | 0.0014 | 63 | 8 | 71 | 1.0000 |
| kgmtp | ensemble | published | raw+diff1+hilbert | 142 | 0.8760 | -0.0009 | 56 | 14 | 72 | 0.0203 |
| kgmtp | ensemble | published | raw+hilbert | 142 | 0.8747 | -0.0022 | 48 | 10 | 84 | 0.0008 |
| kgmtp | ensemble | published | raw | 142 | 0.8733 | -0.0035 | 44 | 8 | 90 | 0.0000 |
| kgmtp | ensemble | published | all | 142 | 0.8729 | -0.0039 | 42 | 10 | 90 | 0.0003 |
| kgmtp | ensemble_all | published | raw+diff1+hilbert | 62 | 0.8732 | -0.0005 | 25 | 7 | 30 | 0.3207 |
| kgmtp | ensemble_all | published | all | 62 | 0.8723 | -0.0014 | 19 | 2 | 41 | 0.1372 |
| kgmtp | ensemble_all | published | raw+hilbert | 62 | 0.8719 | -0.0019 | 28 | 3 | 31 | 0.3207 |
| kgmtp | ensemble_all | published | raw | 62 | 0.8704 | -0.0033 | 27 | 2 | 33 | 0.2174 |
| kgmtp | extratrees50 | published | raw+diff1+hilbert | 142 | 0.8620 | -0.0002 | 63 | 14 | 65 | 0.3643 |
| kgmtp | extratrees50 | published | raw+hilbert | 142 | 0.8604 | -0.0018 | 56 | 12 | 74 | 0.0172 |
| kgmtp | extratrees50 | published | all | 142 | 0.8599 | -0.0023 | 43 | 13 | 86 | 0.0057 |
| kgmtp | extratrees50 | published | raw | 142 | 0.8591 | -0.0031 | 58 | 9 | 75 | 0.0172 |
| kgmtp | gaussiannb | published | raw+hilbert | 62 | 0.6732 | 0.0093 | 42 | 2 | 18 | 0.0059 |
| kgmtp | gaussiannb | published | all | 62 | 0.6727 | 0.0088 | 38 | 0 | 24 | 0.3005 |
| kgmtp | gaussiannb | published | raw | 62 | 0.6659 | 0.0020 | 31 | 0 | 31 | 1.0000 |
| kgmtp | gaussiannb | published | raw+diff1+hilbert | 62 | 0.6648 | 0.0009 | 29 | 2 | 31 | 1.0000 |
| kgmtp | ridge | published | raw+diff1+hilbert | 142 | 0.8754 | -0.0000 | 53 | 34 | 55 | 0.8891 |
| kgmtp | ridge | published | raw+hilbert | 142 | 0.8735 | -0.0019 | 54 | 11 | 77 | 0.0072 |
| kgmtp | ridge | published | raw | 142 | 0.8711 | -0.0043 | 36 | 11 | 95 | 0.0000 |
| kgmtp | ridge | published | all | 142 | 0.8707 | -0.0048 | 37 | 12 | 93 | 0.0002 |
| multirocket | ensemble | published | default+hilbert | 142 | 0.8712 | 0.0025 | 83 | 9 | 50 | 0.0007 |
| multirocket | ensemble | published | raw+hilbert | 142 | 0.8700 | 0.0013 | 68 | 10 | 64 | 0.9235 |
| multirocket | ensemble | published | all | 142 | 0.8692 | 0.0005 | 60 | 9 | 73 | 0.9544 |
| multirocket | ensemble | published | raw | 142 | 0.8686 | -0.0001 | 65 | 14 | 63 | 0.9544 |
| multirocket | ensemble_all | published | all | 62 | 0.8680 | 0.0034 | 27 | 2 | 33 | 1.0000 |
| multirocket | ensemble_all | published | default+hilbert | 62 | 0.8677 | 0.0031 | 39 | 2 | 21 | 0.0270 |
| multirocket | ensemble_all | published | raw+hilbert | 62 | 0.8672 | 0.0025 | 36 | 2 | 24 | 0.5554 |
| multirocket | ensemble_all | published | raw | 62 | 0.8654 | 0.0008 | 29 | 4 | 29 | 1.0000 |
| multirocket | extratrees50 | published | default+hilbert | 142 | 0.8578 | 0.0027 | 86 | 9 | 47 | 0.0002 |
| multirocket | extratrees50 | published | raw+hilbert | 142 | 0.8565 | 0.0013 | 75 | 10 | 57 | 0.1112 |
| multirocket | extratrees50 | published | all | 142 | 0.8562 | 0.0011 | 61 | 12 | 69 | 0.8323 |
| multirocket | extratrees50 | published | raw | 142 | 0.8553 | 0.0002 | 73 | 10 | 59 | 0.8323 |
| multirocket | gaussiannb | published | all | 62 | 0.6649 | 0.0300 | 44 | 0 | 18 | 0.0001 |
| multirocket | gaussiannb | published | raw+hilbert | 62 | 0.6568 | 0.0219 | 45 | 1 | 16 | 0.0000 |
| multirocket | gaussiannb | published | raw | 62 | 0.6527 | 0.0178 | 49 | 0 | 13 | 0.0000 |
| multirocket | gaussiannb | published | default+hilbert | 62 | 0.6468 | 0.0119 | 46 | 1 | 15 | 0.0001 |
| multirocket | ridge | published | default+hilbert | 142 | 0.8702 | 0.0028 | 83 | 12 | 47 | 0.0002 |
| multirocket | ridge | published | raw+hilbert | 142 | 0.8686 | 0.0012 | 61 | 14 | 67 | 0.9972 |
| multirocket | ridge | published | raw | 142 | 0.8671 | -0.0003 | 49 | 15 | 78 | 0.2021 |
| multirocket | ridge | published | all | 142 | 0.8663 | -0.0011 | 51 | 10 | 81 | 0.1456 |
| quant | ensemble | published | default+hilbert@native | 142 | 0.8542 | 0.0019 | 74 | 17 | 51 | 0.0152 |
| quant | ensemble | published | all | 142 | 0.8505 | -0.0018 | 52 | 3 | 87 | 0.0152 |
| quant | ensemble | published | raw+hilbert | 142 | 0.8214 | -0.0309 | 26 | 2 | 114 | 0.0000 |
| quant | ensemble | published | raw | 142 | 0.8164 | -0.0359 | 21 | 4 | 117 | 0.0000 |
| quant | ensemble_all | published | default+hilbert@native | 61 | 0.8490 | 0.0038 | 38 | 2 | 21 | 0.0120 |
| quant | ensemble_all | published | all | 61 | 0.8482 | 0.0031 | 34 | 3 | 24 | 0.0983 |
| quant | ensemble_all | published | raw+hilbert | 61 | 0.8216 | -0.0235 | 19 | 1 | 41 | 0.0011 |
| quant | ensemble_all | published | raw | 61 | 0.8131 | -0.0321 | 18 | 1 | 42 | 0.0000 |
| quant | extratrees | published | default+hilbert@native | 142 | 0.8557 | 0.0011 | 73 | 10 | 59 | 0.4220 |
| quant | extratrees | published | all | 142 | 0.8504 | -0.0042 | 40 | 6 | 96 | 0.0000 |
| quant | extratrees | published | raw+hilbert | 142 | 0.8213 | -0.0333 | 25 | 6 | 111 | 0.0000 |
| quant | extratrees | published | raw | 142 | 0.8160 | -0.0386 | 21 | 6 | 115 | 0.0000 |
| quant | gaussiannb | published | all | 61 | 0.7134 | 0.0203 | 41 | 0 | 20 | 0.0063 |
| quant | gaussiannb | published | default+hilbert@native | 61 | 0.7103 | 0.0172 | 44 | 0 | 17 | 0.0000 |
| quant | gaussiannb | published | raw+hilbert | 61 | 0.6864 | -0.0066 | 30 | 0 | 31 | 0.7904 |
| quant | gaussiannb | published | raw | 61 | 0.6553 | -0.0378 | 26 | 0 | 35 | 0.0849 |
| quant | ridge | published | all | 142 | 0.8151 | 0.0137 | 84 | 2 | 56 | 0.0029 |
| quant | ridge | published | default+hilbert@native | 142 | 0.8065 | 0.0051 | 94 | 7 | 41 | 0.0000 |
| quant | ridge | published | raw+hilbert | 142 | 0.7770 | -0.0244 | 42 | 2 | 98 | 0.0000 |
| quant | ridge | published | raw | 142 | 0.7622 | -0.0392 | 25 | 5 | 112 | 0.0000 |
| rdst | ensemble | published | raw+diff1+hilbert | 142 | 0.8700 | 0.0032 | 80 | 7 | 55 | 0.0008 |
| rdst | ensemble | published | raw+hilbert | 142 | 0.8687 | 0.0019 | 74 | 10 | 58 | 0.0855 |
| rdst | ensemble | published | raw | 142 | 0.8668 | 0.0000 | 0 | 142 | 0 |  |
| rdst | ensemble | published | all | 142 | 0.8638 | -0.0031 | 66 | 3 | 73 | 0.5427 |
| rdst | ensemble_all | published | raw+diff1+hilbert | 142 | 0.8624 | 0.0026 | 87 | 8 | 47 | 0.0010 |
| rdst | ensemble_all | published | raw+hilbert | 142 | 0.8610 | 0.0013 | 77 | 7 | 58 | 0.1854 |
| rdst | ensemble_all | published | raw | 142 | 0.8597 | 0.0000 | 0 | 142 | 0 |  |
| rdst | ensemble_all | published | all | 142 | 0.8563 | -0.0035 | 70 | 5 | 67 | 0.6950 |
| rdst | extratrees50 | published | raw+diff1+hilbert | 142 | 0.8584 | 0.0023 | 81 | 11 | 50 | 0.0012 |
| rdst | extratrees50 | published | all | 142 | 0.8574 | 0.0013 | 80 | 7 | 55 | 0.0690 |
| rdst | extratrees50 | published | raw+hilbert | 142 | 0.8572 | 0.0012 | 74 | 8 | 60 | 0.1081 |
| rdst | extratrees50 | published | raw | 142 | 0.8561 | 0.0000 | 0 | 142 | 0 |  |
| rdst | mixednb_rdst | published | raw+diff1+hilbert | 142 | 0.6744 | 0.0163 | 89 | 2 | 51 | 0.0026 |
| rdst | mixednb_rdst | published | raw+hilbert | 142 | 0.6708 | 0.0128 | 86 | 5 | 51 | 0.0026 |
| rdst | mixednb_rdst | published | raw | 142 | 0.6580 | 0.0000 | 0 | 142 | 0 |  |
| rdst | mixednb_rdst | published | all | 142 | 0.6425 | -0.0155 | 65 | 1 | 76 | 0.1020 |
| rdst | ridge_rdst | published | raw+diff1+hilbert | 142 | 0.8675 | 0.0053 | 87 | 11 | 44 | 0.0000 |
| rdst | ridge_rdst | published | raw+hilbert | 142 | 0.8656 | 0.0033 | 85 | 7 | 50 | 0.0001 |
| rdst | ridge_rdst | published | all | 142 | 0.8641 | 0.0019 | 79 | 3 | 60 | 0.0125 |
| rdst | ridge_rdst | published | raw | 142 | 0.8622 | 0.0000 | 0 | 142 | 0 |  |
| weasel2 | ensemble | published | all | 142 | 0.8623 | 0.0041 | 84 | 8 | 50 | 0.0004 |
| weasel2 | ensemble | published | default+hilbert | 142 | 0.8590 | 0.0008 | 66 | 8 | 68 | 0.4814 |
| weasel2 | ensemble | published | raw+hilbert | 142 | 0.8549 | -0.0033 | 46 | 6 | 90 | 0.0039 |
| weasel2 | ensemble | published | raw | 142 | 0.8498 | -0.0084 | 37 | 4 | 101 | 0.0000 |
| weasel2 | ensemble_all | published | all | 142 | 0.8512 | 0.0029 | 75 | 6 | 61 | 0.0751 |
| weasel2 | ensemble_all | published | default+hilbert | 142 | 0.8497 | 0.0015 | 69 | 4 | 69 | 0.2217 |
| weasel2 | ensemble_all | published | raw+hilbert | 142 | 0.8449 | -0.0033 | 44 | 5 | 93 | 0.0029 |
| weasel2 | ensemble_all | published | raw | 142 | 0.8406 | -0.0076 | 39 | 4 | 99 | 0.0000 |
| weasel2 | extratrees50 | published | all | 142 | 0.8372 | 0.0102 | 90 | 5 | 47 | 0.0000 |
| weasel2 | extratrees50 | published | default+hilbert | 142 | 0.8339 | 0.0069 | 95 | 6 | 41 | 0.0000 |
| weasel2 | extratrees50 | published | raw+hilbert | 142 | 0.8323 | 0.0053 | 74 | 7 | 61 | 0.0786 |
| weasel2 | extratrees50 | published | raw | 142 | 0.8253 | -0.0017 | 62 | 5 | 75 | 0.1846 |
| weasel2 | multinomialnb | published | all | 142 | 0.7741 | 0.0087 | 62 | 1 | 79 | 0.9869 |
| weasel2 | multinomialnb | published | default+hilbert | 142 | 0.7653 | -0.0002 | 51 | 2 | 89 | 0.0801 |
| weasel2 | multinomialnb | published | raw+hilbert | 142 | 0.7569 | -0.0085 | 47 | 1 | 94 | 0.0003 |
| weasel2 | multinomialnb | published | raw | 142 | 0.7513 | -0.0141 | 31 | 4 | 107 | 0.0000 |
| weasel2 | ridge_weasel | published | all | 142 | 0.8601 | 0.0018 | 80 | 7 | 55 | 0.0109 |
| weasel2 | ridge_weasel | published | default+hilbert | 142 | 0.8586 | 0.0003 | 67 | 5 | 70 | 0.8838 |
| weasel2 | ridge_weasel | published | raw+hilbert | 142 | 0.8535 | -0.0048 | 41 | 7 | 94 | 0.0000 |
| weasel2 | ridge_weasel | published | raw | 142 | 0.8482 | -0.0101 | 29 | 6 | 107 | 0.0000 |
