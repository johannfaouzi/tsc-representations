# Summary: q3

142 datasets, 10 resamples, 6 algorithms, 112180 result rows (0 errors). Metric: accuracy, averaged over resamples per dataset; deltas are in accuracy (0-1 scale).

## Raw + one representation vs raw only (mean delta)

![grid](grid_mean_delta_accuracy.png)

| row | diff1 | diff1_smooth | diff2 | hilbert | haar | envelope | fft_abs | acf | ar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra / ridge_hydra | -0.0018 |  | -0.0092 | 0.0028 | -0.0063 | 0.0016 | -0.0070 | -0.0067 | -0.0054 |
| kgmtp / ridge | 0.0017 |  | -0.0024 | 0.0024 | -0.0026 | 0.0010 | -0.0034 | -0.0104 | -0.0196 |
| multirocket / ridge | 0.0003 |  | -0.0032 | 0.0015 | -0.0031 | -0.0001 | -0.0027 | -0.0109 | -0.0212 |
| quant / extratrees | 0.0179 | 0.0184 | 0.0143 | 0.0053 | 0.0162 | 0.0030 | 0.0199 | 0.0097 | 0.0040 |
| rdst / ridge_rdst | 0.0019 |  | -0.0035 | 0.0033 | -0.0026 | 0.0010 | -0.0015 | -0.0096 | -0.0038 |
| weasel2 / ridge_weasel | 0.0080 |  | 0.0022 | 0.0053 | -0.0009 | 0.0037 | 0.0046 | -0.0011 | -0.0010 |

## Default plus or minus one, and custom arms, vs published

Arms with an `@native` suffix keep each representation at its native size, so they differ from the published default by one representation only.

| algorithm | classifier | reference | arm | n_datasets | mean_arm | mean_delta | wins | draws | losses | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | ridge_hydra | published | default+hilbert | 142 | 0.8621 | 0.0047 | 90 | 11 | 41 | 0.0000 |
| multirocket | ridge | published | default+hilbert | 142 | 0.8702 | 0.0028 | 83 | 12 | 47 | 0.0003 |
| quant | extratrees | published | default+acf@native | 142 | 0.8574 | 0.0028 | 73 | 11 | 58 | 0.4389 |
| quant | extratrees | published | default+hilbert@native | 142 | 0.8557 | 0.0011 | 73 | 10 | 59 | 0.8441 |
| quant | extratrees | published | default+ar@native | 142 | 0.8548 | 0.0002 | 74 | 10 | 58 | 0.5261 |
| quant | extratrees | published | default+envelope@native | 142 | 0.8543 | -0.0003 | 67 | 10 | 65 | 0.9547 |
| quant | extratrees | published | default+diff1@native | 142 | 0.8541 | -0.0004 | 58 | 10 | 74 | 0.8209 |
| quant | extratrees | published | default+haar@native | 142 | 0.8536 | -0.0010 | 60 | 14 | 68 | 0.4389 |
| quant | extratrees | published | default-diff2@native | 142 | 0.8507 | -0.0039 | 52 | 11 | 79 | 0.0088 |
| quant | extratrees | published | default-fft_abs@native | 142 | 0.8474 | -0.0072 | 45 | 9 | 88 | 0.0000 |
| quant | extratrees | published | default-diff1_smooth@native | 142 | 0.8456 | -0.0090 | 32 | 9 | 101 | 0.0000 |
| rdst | ridge_rdst | published | raw+diff1+hilbert | 142 | 0.8675 | 0.0053 | 87 | 11 | 44 | 0.0000 |

## All comparisons

| algorithm | classifier | reference | arm | n_datasets | mean_arm | mean_delta | wins | draws | losses | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | ridge_hydra | raw | default+hilbert | 142 | 0.8621 | 0.0033 | 83 | 9 | 50 | 0.0010 |
| hydra | ridge_hydra | raw | raw+hilbert | 142 | 0.8616 | 0.0028 | 88 | 7 | 47 | 0.0011 |
| hydra | ridge_hydra | raw | raw+envelope | 142 | 0.8604 | 0.0016 | 81 | 5 | 56 | 0.1645 |
| hydra | ridge_hydra | raw | all | 142 | 0.8595 | 0.0007 | 74 | 5 | 63 | 0.8224 |
| hydra | ridge_hydra | raw | published | 142 | 0.8574 | -0.0014 | 71 | 8 | 63 | 1.0000 |
| hydra | ridge_hydra | raw | raw+diff1 | 142 | 0.8570 | -0.0018 | 66 | 9 | 67 | 1.0000 |
| hydra | ridge_hydra | raw | raw+ar | 142 | 0.8534 | -0.0054 | 41 | 7 | 94 | 0.0000 |
| hydra | ridge_hydra | raw | raw+haar | 142 | 0.8525 | -0.0063 | 42 | 6 | 94 | 0.0001 |
| hydra | ridge_hydra | raw | raw+acf | 142 | 0.8521 | -0.0067 | 33 | 5 | 104 | 0.0000 |
| hydra | ridge_hydra | raw | raw+fft_abs | 142 | 0.8518 | -0.0070 | 43 | 8 | 91 | 0.0003 |
| hydra | ridge_hydra | raw | raw+diff2 | 142 | 0.8496 | -0.0092 | 38 | 6 | 98 | 0.0000 |
| kgmtp | ridge | raw | published | 142 | 0.8754 | 0.0043 | 95 | 11 | 36 | 0.0000 |
| kgmtp | ridge | raw | raw+hilbert | 142 | 0.8735 | 0.0024 | 81 | 11 | 50 | 0.0002 |
| kgmtp | ridge | raw | raw+diff1 | 142 | 0.8727 | 0.0017 | 82 | 14 | 46 | 0.0241 |
| kgmtp | ridge | raw | raw+envelope | 142 | 0.8721 | 0.0010 | 72 | 15 | 55 | 0.1381 |
| kgmtp | ridge | raw | all | 142 | 0.8707 | -0.0004 | 68 | 10 | 64 | 0.4565 |
| kgmtp | ridge | raw | raw+diff2 | 142 | 0.8686 | -0.0024 | 64 | 9 | 69 | 0.4565 |
| kgmtp | ridge | raw | raw+haar | 142 | 0.8684 | -0.0026 | 58 | 10 | 74 | 0.1381 |
| kgmtp | ridge | raw | raw+fft_abs | 142 | 0.8677 | -0.0034 | 40 | 10 | 92 | 0.0076 |
| kgmtp | ridge | raw | raw+acf | 142 | 0.8607 | -0.0104 | 29 | 9 | 104 | 0.0000 |
| kgmtp | ridge | raw | raw+ar | 142 | 0.8515 | -0.0196 | 19 | 8 | 115 | 0.0000 |
| multirocket | ridge | raw | default+hilbert | 142 | 0.8702 | 0.0031 | 93 | 11 | 38 | 0.0001 |
| multirocket | ridge | raw | raw+hilbert | 142 | 0.8686 | 0.0015 | 76 | 13 | 53 | 0.0069 |
| multirocket | ridge | raw | published | 142 | 0.8674 | 0.0003 | 78 | 15 | 49 | 0.5052 |
| multirocket | ridge | raw | raw+diff1 | 142 | 0.8674 | 0.0003 | 78 | 15 | 49 | 0.5052 |
| multirocket | ridge | raw | raw+envelope | 142 | 0.8670 | -0.0001 | 73 | 14 | 55 | 0.7450 |
| multirocket | ridge | raw | all | 142 | 0.8663 | -0.0008 | 61 | 8 | 73 | 0.7450 |
| multirocket | ridge | raw | raw+fft_abs | 142 | 0.8644 | -0.0027 | 47 | 13 | 82 | 0.0270 |
| multirocket | ridge | raw | raw+haar | 142 | 0.8640 | -0.0031 | 52 | 9 | 81 | 0.0340 |
| multirocket | ridge | raw | raw+diff2 | 142 | 0.8640 | -0.0032 | 60 | 8 | 74 | 0.5052 |
| multirocket | ridge | raw | raw+acf | 142 | 0.8562 | -0.0109 | 24 | 6 | 112 | 0.0000 |
| multirocket | ridge | raw | raw+ar | 142 | 0.8459 | -0.0212 | 21 | 6 | 115 | 0.0000 |
| quant | extratrees | raw | default+acf@native | 142 | 0.8574 | 0.0414 | 115 | 4 | 23 | 0.0000 |
| quant | extratrees | raw | default+hilbert@native | 142 | 0.8557 | 0.0397 | 119 | 8 | 15 | 0.0000 |
| quant | extratrees | raw | default+ar@native | 142 | 0.8548 | 0.0388 | 113 | 6 | 23 | 0.0000 |
| quant | extratrees | raw | published | 142 | 0.8546 | 0.0386 | 115 | 6 | 21 | 0.0000 |
| quant | extratrees | raw | default+envelope@native | 142 | 0.8543 | 0.0383 | 117 | 7 | 18 | 0.0000 |
| quant | extratrees | raw | default+diff1@native | 142 | 0.8541 | 0.0382 | 115 | 5 | 22 | 0.0000 |
| quant | extratrees | raw | default+haar@native | 142 | 0.8536 | 0.0376 | 112 | 7 | 23 | 0.0000 |
| quant | extratrees | raw | default-diff2@native | 142 | 0.8507 | 0.0347 | 113 | 9 | 20 | 0.0000 |
| quant | extratrees | raw | all | 142 | 0.8504 | 0.0344 | 102 | 6 | 34 | 0.0000 |
| quant | extratrees | raw | default-fft_abs@native | 142 | 0.8474 | 0.0314 | 109 | 8 | 25 | 0.0000 |
| quant | extratrees | raw | default-diff1_smooth@native | 142 | 0.8456 | 0.0296 | 105 | 5 | 32 | 0.0000 |
| quant | extratrees | raw | raw+fft_abs | 142 | 0.8359 | 0.0199 | 78 | 7 | 57 | 0.0008 |
| quant | extratrees | raw | raw+diff1_smooth | 142 | 0.8344 | 0.0184 | 92 | 8 | 42 | 0.0000 |
| quant | extratrees | raw | raw+diff1 | 142 | 0.8339 | 0.0179 | 94 | 5 | 43 | 0.0000 |
| quant | extratrees | raw | raw+haar | 142 | 0.8322 | 0.0162 | 91 | 6 | 45 | 0.0000 |
| quant | extratrees | raw | raw+diff2 | 142 | 0.8303 | 0.0143 | 82 | 7 | 53 | 0.0011 |
| quant | extratrees | raw | raw+acf | 142 | 0.8256 | 0.0097 | 59 | 4 | 79 | 1.0000 |
| quant | extratrees | raw | raw+hilbert | 142 | 0.8213 | 0.0053 | 83 | 7 | 52 | 0.0021 |
| quant | extratrees | raw | raw+ar | 142 | 0.8200 | 0.0040 | 58 | 7 | 77 | 1.0000 |
| quant | extratrees | raw | raw+envelope | 142 | 0.8190 | 0.0030 | 68 | 8 | 66 | 0.9545 |
| rdst | ridge_rdst | raw | raw+diff1+hilbert | 142 | 0.8675 | 0.0053 | 87 | 11 | 44 | 0.0000 |
| rdst | ridge_rdst | raw | raw+hilbert | 142 | 0.8656 | 0.0033 | 85 | 7 | 50 | 0.0005 |
| rdst | ridge_rdst | raw | raw+diff1 | 142 | 0.8641 | 0.0019 | 79 | 8 | 55 | 0.1326 |
| rdst | ridge_rdst | raw | all | 142 | 0.8641 | 0.0019 | 79 | 3 | 60 | 0.0750 |
| rdst | ridge_rdst | raw | raw+envelope | 142 | 0.8632 | 0.0010 | 78 | 10 | 54 | 0.3124 |
| rdst | ridge_rdst | raw | published | 142 | 0.8622 | 0.0000 | 0 | 142 | 0 |  |
| rdst | ridge_rdst | raw | raw+fft_abs | 142 | 0.8607 | -0.0015 | 61 | 6 | 75 | 1.0000 |
| rdst | ridge_rdst | raw | raw+haar | 142 | 0.8597 | -0.0026 | 67 | 2 | 73 | 1.0000 |
| rdst | ridge_rdst | raw | raw+diff2 | 142 | 0.8588 | -0.0035 | 57 | 4 | 81 | 0.3124 |
| rdst | ridge_rdst | raw | raw+ar | 142 | 0.8584 | -0.0038 | 41 | 10 | 91 | 0.0000 |
| rdst | ridge_rdst | raw | raw+acf | 142 | 0.8527 | -0.0096 | 32 | 6 | 104 | 0.0000 |
| weasel2 | ridge_weasel | raw | all | 142 | 0.8601 | 0.0119 | 99 | 5 | 38 | 0.0000 |
| weasel2 | ridge_weasel | raw | published | 142 | 0.8583 | 0.0101 | 107 | 6 | 29 | 0.0000 |
| weasel2 | ridge_weasel | raw | raw+diff1 | 142 | 0.8562 | 0.0080 | 92 | 7 | 43 | 0.0000 |
| weasel2 | ridge_weasel | raw | raw+hilbert | 142 | 0.8535 | 0.0053 | 101 | 5 | 36 | 0.0000 |
| weasel2 | ridge_weasel | raw | raw+fft_abs | 142 | 0.8528 | 0.0046 | 86 | 8 | 48 | 0.0002 |
| weasel2 | ridge_weasel | raw | raw+envelope | 142 | 0.8519 | 0.0037 | 91 | 7 | 44 | 0.0008 |
| weasel2 | ridge_weasel | raw | raw+diff2 | 142 | 0.8504 | 0.0022 | 83 | 9 | 50 | 0.0154 |
| weasel2 | ridge_weasel | raw | raw+haar | 142 | 0.8473 | -0.0009 | 71 | 8 | 63 | 0.3225 |
| weasel2 | ridge_weasel | raw | raw+ar | 142 | 0.8472 | -0.0010 | 52 | 26 | 64 | 0.1754 |
| weasel2 | ridge_weasel | raw | raw+acf | 142 | 0.8471 | -0.0011 | 57 | 3 | 82 | 0.1754 |
| hydra | ridge_hydra | published | default+hilbert | 142 | 0.8621 | 0.0047 | 90 | 11 | 41 | 0.0000 |
| hydra | ridge_hydra | published | raw+hilbert | 142 | 0.8616 | 0.0043 | 76 | 5 | 61 | 0.2344 |
| hydra | ridge_hydra | published | raw+envelope | 142 | 0.8604 | 0.0030 | 70 | 7 | 65 | 0.5564 |
| hydra | ridge_hydra | published | all | 142 | 0.8595 | 0.0021 | 59 | 9 | 74 | 1.0000 |
| hydra | ridge_hydra | published | raw | 142 | 0.8588 | 0.0014 | 63 | 8 | 71 | 1.0000 |
| hydra | ridge_hydra | published | raw+diff1 | 142 | 0.8570 | -0.0004 | 65 | 12 | 65 | 1.0000 |
| hydra | ridge_hydra | published | raw+ar | 142 | 0.8534 | -0.0040 | 53 | 8 | 81 | 0.0170 |
| hydra | ridge_hydra | published | raw+haar | 142 | 0.8525 | -0.0049 | 41 | 8 | 93 | 0.0001 |
| hydra | ridge_hydra | published | raw+acf | 142 | 0.8521 | -0.0053 | 46 | 6 | 90 | 0.0028 |
| hydra | ridge_hydra | published | raw+fft_abs | 142 | 0.8518 | -0.0056 | 48 | 6 | 88 | 0.0111 |
| hydra | ridge_hydra | published | raw+diff2 | 142 | 0.8496 | -0.0078 | 30 | 8 | 104 | 0.0000 |
| kgmtp | ridge | published | raw+hilbert | 142 | 0.8735 | -0.0019 | 54 | 11 | 77 | 0.0036 |
| kgmtp | ridge | published | raw+diff1 | 142 | 0.8727 | -0.0027 | 51 | 12 | 79 | 0.0033 |
| kgmtp | ridge | published | raw+envelope | 142 | 0.8721 | -0.0033 | 47 | 8 | 87 | 0.0012 |
| kgmtp | ridge | published | raw | 142 | 0.8711 | -0.0043 | 36 | 11 | 95 | 0.0000 |
| kgmtp | ridge | published | all | 142 | 0.8707 | -0.0048 | 37 | 12 | 93 | 0.0003 |
| kgmtp | ridge | published | raw+diff2 | 142 | 0.8686 | -0.0068 | 38 | 10 | 94 | 0.0000 |
| kgmtp | ridge | published | raw+haar | 142 | 0.8684 | -0.0070 | 29 | 12 | 101 | 0.0000 |
| kgmtp | ridge | published | raw+fft_abs | 142 | 0.8677 | -0.0078 | 30 | 9 | 103 | 0.0000 |
| kgmtp | ridge | published | raw+acf | 142 | 0.8607 | -0.0147 | 20 | 8 | 114 | 0.0000 |
| kgmtp | ridge | published | raw+ar | 142 | 0.8515 | -0.0239 | 15 | 7 | 120 | 0.0000 |
| multirocket | ridge | published | default+hilbert | 142 | 0.8702 | 0.0028 | 83 | 12 | 47 | 0.0003 |
| multirocket | ridge | published | raw+hilbert | 142 | 0.8686 | 0.0012 | 61 | 14 | 67 | 0.9972 |
| multirocket | ridge | published | raw+diff1 | 142 | 0.8674 | 0.0000 | 0 | 142 | 0 |  |
| multirocket | ridge | published | raw | 142 | 0.8671 | -0.0003 | 49 | 15 | 78 | 0.3031 |
| multirocket | ridge | published | raw+envelope | 142 | 0.8670 | -0.0004 | 57 | 10 | 75 | 0.5573 |
| multirocket | ridge | published | all | 142 | 0.8663 | -0.0011 | 51 | 10 | 81 | 0.1942 |
| multirocket | ridge | published | raw+fft_abs | 142 | 0.8644 | -0.0030 | 40 | 10 | 92 | 0.0031 |
| multirocket | ridge | published | raw+haar | 142 | 0.8640 | -0.0033 | 40 | 12 | 90 | 0.0000 |
| multirocket | ridge | published | raw+diff2 | 142 | 0.8640 | -0.0034 | 45 | 11 | 86 | 0.0016 |
| multirocket | ridge | published | raw+acf | 142 | 0.8562 | -0.0111 | 34 | 7 | 101 | 0.0000 |
| multirocket | ridge | published | raw+ar | 142 | 0.8459 | -0.0214 | 19 | 6 | 117 | 0.0000 |
| quant | extratrees | published | default+acf@native | 142 | 0.8574 | 0.0028 | 73 | 11 | 58 | 0.4389 |
| quant | extratrees | published | default+hilbert@native | 142 | 0.8557 | 0.0011 | 73 | 10 | 59 | 0.8441 |
| quant | extratrees | published | default+ar@native | 142 | 0.8548 | 0.0002 | 74 | 10 | 58 | 0.5261 |
| quant | extratrees | published | default+envelope@native | 142 | 0.8543 | -0.0003 | 67 | 10 | 65 | 0.9547 |
| quant | extratrees | published | default+diff1@native | 142 | 0.8541 | -0.0004 | 58 | 10 | 74 | 0.8209 |
| quant | extratrees | published | default+haar@native | 142 | 0.8536 | -0.0010 | 60 | 14 | 68 | 0.4389 |
| quant | extratrees | published | default-diff2@native | 142 | 0.8507 | -0.0039 | 52 | 11 | 79 | 0.0088 |
| quant | extratrees | published | all | 142 | 0.8504 | -0.0042 | 40 | 6 | 96 | 0.0001 |
| quant | extratrees | published | default-fft_abs@native | 142 | 0.8474 | -0.0072 | 45 | 9 | 88 | 0.0000 |
| quant | extratrees | published | default-diff1_smooth@native | 142 | 0.8456 | -0.0090 | 32 | 9 | 101 | 0.0000 |
| quant | extratrees | published | raw+fft_abs | 142 | 0.8359 | -0.0187 | 20 | 13 | 109 | 0.0000 |
| quant | extratrees | published | raw+diff1_smooth | 142 | 0.8344 | -0.0202 | 20 | 14 | 108 | 0.0000 |
| quant | extratrees | published | raw+diff1 | 142 | 0.8339 | -0.0207 | 15 | 8 | 119 | 0.0000 |
| quant | extratrees | published | raw+haar | 142 | 0.8322 | -0.0224 | 16 | 10 | 116 | 0.0000 |
| quant | extratrees | published | raw+diff2 | 142 | 0.8303 | -0.0242 | 14 | 9 | 119 | 0.0000 |
| quant | extratrees | published | raw+acf | 142 | 0.8256 | -0.0289 | 15 | 5 | 122 | 0.0000 |
| quant | extratrees | published | raw+hilbert | 142 | 0.8213 | -0.0333 | 25 | 6 | 111 | 0.0000 |
| quant | extratrees | published | raw+ar | 142 | 0.8200 | -0.0346 | 16 | 5 | 121 | 0.0000 |
| quant | extratrees | published | raw+envelope | 142 | 0.8190 | -0.0356 | 16 | 8 | 118 | 0.0000 |
| quant | extratrees | published | raw | 142 | 0.8160 | -0.0386 | 21 | 6 | 115 | 0.0000 |
| rdst | ridge_rdst | published | raw+diff1+hilbert | 142 | 0.8675 | 0.0053 | 87 | 11 | 44 | 0.0000 |
| rdst | ridge_rdst | published | raw+hilbert | 142 | 0.8656 | 0.0033 | 85 | 7 | 50 | 0.0005 |
| rdst | ridge_rdst | published | raw+diff1 | 142 | 0.8641 | 0.0019 | 79 | 8 | 55 | 0.1326 |
| rdst | ridge_rdst | published | all | 142 | 0.8641 | 0.0019 | 79 | 3 | 60 | 0.0750 |
| rdst | ridge_rdst | published | raw+envelope | 142 | 0.8632 | 0.0010 | 78 | 10 | 54 | 0.3124 |
| rdst | ridge_rdst | published | raw | 142 | 0.8622 | 0.0000 | 0 | 142 | 0 |  |
| rdst | ridge_rdst | published | raw+fft_abs | 142 | 0.8607 | -0.0015 | 61 | 6 | 75 | 1.0000 |
| rdst | ridge_rdst | published | raw+haar | 142 | 0.8597 | -0.0026 | 67 | 2 | 73 | 1.0000 |
| rdst | ridge_rdst | published | raw+diff2 | 142 | 0.8588 | -0.0035 | 57 | 4 | 81 | 0.3124 |
| rdst | ridge_rdst | published | raw+ar | 142 | 0.8584 | -0.0038 | 41 | 10 | 91 | 0.0000 |
| rdst | ridge_rdst | published | raw+acf | 142 | 0.8527 | -0.0096 | 32 | 6 | 104 | 0.0000 |
| weasel2 | ridge_weasel | published | all | 142 | 0.8601 | 0.0018 | 80 | 7 | 55 | 0.0054 |
| weasel2 | ridge_weasel | published | raw+diff1 | 142 | 0.8562 | -0.0021 | 50 | 7 | 85 | 0.0006 |
| weasel2 | ridge_weasel | published | raw+hilbert | 142 | 0.8535 | -0.0048 | 41 | 7 | 94 | 0.0000 |
| weasel2 | ridge_weasel | published | raw+fft_abs | 142 | 0.8528 | -0.0055 | 39 | 7 | 96 | 0.0000 |
| weasel2 | ridge_weasel | published | raw+envelope | 142 | 0.8519 | -0.0064 | 43 | 4 | 95 | 0.0000 |
| weasel2 | ridge_weasel | published | raw+diff2 | 142 | 0.8504 | -0.0079 | 31 | 7 | 104 | 0.0000 |
| weasel2 | ridge_weasel | published | raw | 142 | 0.8482 | -0.0101 | 29 | 6 | 107 | 0.0000 |
| weasel2 | ridge_weasel | published | raw+haar | 142 | 0.8473 | -0.0110 | 36 | 4 | 102 | 0.0000 |
| weasel2 | ridge_weasel | published | raw+ar | 142 | 0.8472 | -0.0111 | 27 | 5 | 110 | 0.0000 |
| weasel2 | ridge_weasel | published | raw+acf | 142 | 0.8471 | -0.0112 | 36 | 2 | 104 | 0.0000 |
