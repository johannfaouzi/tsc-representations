# Summary: full

142 datasets, 30 resamples, 6 algorithms, 336540 result rows (0 errors). Metric: accuracy, averaged over resamples per dataset; deltas are in accuracy (0-1 scale).

## Raw + one representation vs raw only (mean delta)

![grid](grid_mean_delta_accuracy.png)

| row | diff1 | diff1_smooth | diff2 | hilbert | haar | envelope | fft_abs | acf | ar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra / ridge_hydra | -0.0016 |  | -0.0090 | 0.0027 | -0.0064 | 0.0011 | -0.0074 | -0.0067 | -0.0059 |
| kgmtp / ridge | 0.0020 |  | -0.0020 | 0.0025 | -0.0020 | 0.0008 | -0.0036 | -0.0099 | -0.0192 |
| multirocket / ridge | 0.0011 |  | -0.0025 | 0.0016 | -0.0025 | 0.0002 | -0.0026 | -0.0104 | -0.0208 |
| quant / extratrees | 0.0182 | 0.0186 | 0.0153 | 0.0059 | 0.0164 | 0.0035 | 0.0198 | 0.0097 | 0.0042 |
| rdst / ridge_rdst | 0.0019 |  | -0.0034 | 0.0033 | -0.0033 | 0.0007 | -0.0017 | -0.0099 | -0.0042 |
| weasel2 / ridge_weasel | 0.0076 |  | 0.0018 | 0.0054 | -0.0005 | 0.0037 | 0.0048 | -0.0012 | -0.0011 |

## Default plus or minus one, and custom arms, vs published

Arms with an `@native` suffix keep each representation at its native size, so they differ from the published default by one representation only.

| algorithm | classifier | reference | arm | n_datasets | mean_arm | mean_delta | wins | draws | losses | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | ridge_hydra | published | default+hilbert | 142 | 0.8625 | 0.0043 | 89 | 9 | 44 | 0.0000 |
| multirocket | ridge | published | default+hilbert | 142 | 0.8707 | 0.0022 | 83 | 9 | 50 | 0.0024 |
| quant | extratrees | published | default+acf@native | 142 | 0.8579 | 0.0028 | 74 | 9 | 59 | 0.1520 |
| quant | extratrees | published | default+hilbert@native | 142 | 0.8566 | 0.0016 | 73 | 7 | 62 | 0.3709 |
| quant | extratrees | published | default+ar@native | 142 | 0.8554 | 0.0003 | 71 | 13 | 58 | 0.4302 |
| quant | extratrees | published | default+envelope@native | 142 | 0.8552 | 0.0002 | 78 | 5 | 59 | 0.5530 |
| quant | extratrees | published | default+diff1@native | 142 | 0.8547 | -0.0004 | 62 | 10 | 70 | 0.5530 |
| quant | extratrees | published | default+haar@native | 142 | 0.8540 | -0.0011 | 56 | 10 | 76 | 0.0886 |
| quant | extratrees | published | default-diff2@native | 142 | 0.8512 | -0.0039 | 55 | 7 | 80 | 0.0058 |
| quant | extratrees | published | default-fft_abs@native | 142 | 0.8482 | -0.0069 | 46 | 8 | 88 | 0.0000 |
| quant | extratrees | published | default-diff1_smooth@native | 142 | 0.8462 | -0.0088 | 33 | 6 | 103 | 0.0000 |
| rdst | ridge_rdst | published | raw+diff1+hilbert | 142 | 0.8681 | 0.0051 | 93 | 6 | 43 | 0.0000 |

## All comparisons

| algorithm | classifier | reference | arm | n_datasets | mean_arm | mean_delta | wins | draws | losses | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | ridge_hydra | raw | raw+hilbert | 142 | 0.8626 | 0.0027 | 90 | 6 | 46 | 0.0001 |
| hydra | ridge_hydra | raw | default+hilbert | 142 | 0.8625 | 0.0026 | 85 | 7 | 50 | 0.0023 |
| hydra | ridge_hydra | raw | raw+envelope | 142 | 0.8609 | 0.0011 | 78 | 5 | 59 | 0.2251 |
| hydra | ridge_hydra | raw | all | 142 | 0.8597 | -0.0002 | 69 | 8 | 65 | 1.0000 |
| hydra | ridge_hydra | raw | raw+diff1 | 142 | 0.8583 | -0.0016 | 70 | 5 | 67 | 1.0000 |
| hydra | ridge_hydra | raw | published | 142 | 0.8582 | -0.0017 | 68 | 7 | 67 | 1.0000 |
| hydra | ridge_hydra | raw | raw+ar | 142 | 0.8540 | -0.0059 | 32 | 5 | 105 | 0.0000 |
| hydra | ridge_hydra | raw | raw+haar | 142 | 0.8535 | -0.0064 | 41 | 7 | 94 | 0.0000 |
| hydra | ridge_hydra | raw | raw+acf | 142 | 0.8532 | -0.0067 | 31 | 6 | 105 | 0.0000 |
| hydra | ridge_hydra | raw | raw+fft_abs | 142 | 0.8525 | -0.0074 | 38 | 6 | 98 | 0.0000 |
| hydra | ridge_hydra | raw | raw+diff2 | 142 | 0.8508 | -0.0090 | 39 | 6 | 97 | 0.0000 |
| kgmtp | ridge | raw | published | 142 | 0.8762 | 0.0045 | 99 | 8 | 35 | 0.0000 |
| kgmtp | ridge | raw | raw+hilbert | 142 | 0.8742 | 0.0025 | 94 | 10 | 38 | 0.0000 |
| kgmtp | ridge | raw | raw+diff1 | 142 | 0.8736 | 0.0020 | 84 | 8 | 50 | 0.0113 |
| kgmtp | ridge | raw | raw+envelope | 142 | 0.8724 | 0.0008 | 77 | 8 | 57 | 0.1971 |
| kgmtp | ridge | raw | all | 142 | 0.8709 | -0.0008 | 67 | 9 | 66 | 0.8460 |
| kgmtp | ridge | raw | raw+diff2 | 142 | 0.8697 | -0.0020 | 60 | 10 | 72 | 0.4888 |
| kgmtp | ridge | raw | raw+haar | 142 | 0.8697 | -0.0020 | 60 | 9 | 73 | 0.1971 |
| kgmtp | ridge | raw | raw+fft_abs | 142 | 0.8681 | -0.0036 | 41 | 7 | 94 | 0.0035 |
| kgmtp | ridge | raw | raw+acf | 142 | 0.8618 | -0.0099 | 27 | 5 | 110 | 0.0000 |
| kgmtp | ridge | raw | raw+ar | 142 | 0.8524 | -0.0192 | 19 | 7 | 116 | 0.0000 |
| multirocket | ridge | raw | default+hilbert | 142 | 0.8707 | 0.0033 | 93 | 9 | 40 | 0.0000 |
| multirocket | ridge | raw | raw+hilbert | 142 | 0.8690 | 0.0016 | 88 | 9 | 45 | 0.0002 |
| multirocket | ridge | raw | published | 142 | 0.8685 | 0.0011 | 82 | 6 | 54 | 0.1267 |
| multirocket | ridge | raw | raw+diff1 | 142 | 0.8685 | 0.0011 | 82 | 6 | 54 | 0.1267 |
| multirocket | ridge | raw | raw+envelope | 142 | 0.8676 | 0.0002 | 76 | 11 | 55 | 0.3202 |
| multirocket | ridge | raw | all | 142 | 0.8670 | -0.0004 | 67 | 5 | 70 | 0.8898 |
| multirocket | ridge | raw | raw+haar | 142 | 0.8649 | -0.0025 | 53 | 7 | 82 | 0.0412 |
| multirocket | ridge | raw | raw+diff2 | 142 | 0.8649 | -0.0025 | 58 | 6 | 78 | 0.2963 |
| multirocket | ridge | raw | raw+fft_abs | 142 | 0.8649 | -0.0026 | 48 | 6 | 88 | 0.0175 |
| multirocket | ridge | raw | raw+acf | 142 | 0.8570 | -0.0104 | 20 | 7 | 115 | 0.0000 |
| multirocket | ridge | raw | raw+ar | 142 | 0.8467 | -0.0208 | 24 | 4 | 114 | 0.0000 |
| quant | extratrees | raw | default+acf@native | 142 | 0.8579 | 0.0414 | 116 | 4 | 22 | 0.0000 |
| quant | extratrees | raw | default+hilbert@native | 142 | 0.8566 | 0.0402 | 118 | 7 | 17 | 0.0000 |
| quant | extratrees | raw | default+ar@native | 142 | 0.8554 | 0.0389 | 118 | 4 | 20 | 0.0000 |
| quant | extratrees | raw | default+envelope@native | 142 | 0.8552 | 0.0388 | 121 | 5 | 16 | 0.0000 |
| quant | extratrees | raw | published | 142 | 0.8551 | 0.0386 | 117 | 4 | 21 | 0.0000 |
| quant | extratrees | raw | default+diff1@native | 142 | 0.8547 | 0.0382 | 116 | 6 | 20 | 0.0000 |
| quant | extratrees | raw | default+haar@native | 142 | 0.8540 | 0.0375 | 118 | 4 | 20 | 0.0000 |
| quant | extratrees | raw | default-diff2@native | 142 | 0.8512 | 0.0347 | 121 | 4 | 17 | 0.0000 |
| quant | extratrees | raw | all | 142 | 0.8511 | 0.0346 | 105 | 3 | 34 | 0.0000 |
| quant | extratrees | raw | default-fft_abs@native | 142 | 0.8482 | 0.0317 | 116 | 5 | 21 | 0.0000 |
| quant | extratrees | raw | default-diff1_smooth@native | 142 | 0.8462 | 0.0298 | 102 | 5 | 35 | 0.0000 |
| quant | extratrees | raw | raw+fft_abs | 142 | 0.8363 | 0.0198 | 79 | 5 | 58 | 0.0003 |
| quant | extratrees | raw | raw+diff1_smooth | 142 | 0.8351 | 0.0186 | 101 | 4 | 37 | 0.0000 |
| quant | extratrees | raw | raw+diff1 | 142 | 0.8347 | 0.0182 | 99 | 4 | 39 | 0.0000 |
| quant | extratrees | raw | raw+haar | 142 | 0.8329 | 0.0164 | 91 | 4 | 47 | 0.0000 |
| quant | extratrees | raw | raw+diff2 | 142 | 0.8318 | 0.0153 | 84 | 3 | 55 | 0.0003 |
| quant | extratrees | raw | raw+acf | 142 | 0.8261 | 0.0097 | 57 | 3 | 82 | 1.0000 |
| quant | extratrees | raw | raw+hilbert | 142 | 0.8223 | 0.0059 | 85 | 6 | 51 | 0.0000 |
| quant | extratrees | raw | raw+ar | 142 | 0.8206 | 0.0042 | 59 | 4 | 79 | 1.0000 |
| quant | extratrees | raw | raw+envelope | 142 | 0.8200 | 0.0035 | 74 | 4 | 64 | 0.3496 |
| rdst | ridge_rdst | raw | raw+diff1+hilbert | 142 | 0.8681 | 0.0051 | 93 | 6 | 43 | 0.0000 |
| rdst | ridge_rdst | raw | raw+hilbert | 142 | 0.8663 | 0.0033 | 93 | 4 | 45 | 0.0000 |
| rdst | ridge_rdst | raw | raw+diff1 | 142 | 0.8649 | 0.0019 | 83 | 5 | 54 | 0.1148 |
| rdst | ridge_rdst | raw | all | 142 | 0.8644 | 0.0013 | 80 | 2 | 60 | 0.1502 |
| rdst | ridge_rdst | raw | raw+envelope | 142 | 0.8637 | 0.0007 | 78 | 5 | 59 | 0.2744 |
| rdst | ridge_rdst | raw | published | 142 | 0.8630 | 0.0000 | 0 | 142 | 0 |  |
| rdst | ridge_rdst | raw | raw+fft_abs | 142 | 0.8613 | -0.0017 | 62 | 4 | 76 | 0.5244 |
| rdst | ridge_rdst | raw | raw+haar | 142 | 0.8597 | -0.0033 | 67 | 1 | 74 | 0.4692 |
| rdst | ridge_rdst | raw | raw+diff2 | 142 | 0.8596 | -0.0034 | 58 | 4 | 80 | 0.2365 |
| rdst | ridge_rdst | raw | raw+ar | 142 | 0.8589 | -0.0042 | 44 | 5 | 93 | 0.0000 |
| rdst | ridge_rdst | raw | raw+acf | 142 | 0.8531 | -0.0099 | 26 | 3 | 113 | 0.0000 |
| weasel2 | ridge_weasel | raw | all | 142 | 0.8600 | 0.0111 | 101 | 3 | 38 | 0.0000 |
| weasel2 | ridge_weasel | raw | published | 142 | 0.8582 | 0.0093 | 105 | 2 | 35 | 0.0000 |
| weasel2 | ridge_weasel | raw | raw+diff1 | 142 | 0.8565 | 0.0076 | 93 | 5 | 44 | 0.0000 |
| weasel2 | ridge_weasel | raw | raw+hilbert | 142 | 0.8542 | 0.0054 | 105 | 3 | 34 | 0.0000 |
| weasel2 | ridge_weasel | raw | raw+fft_abs | 142 | 0.8537 | 0.0048 | 83 | 4 | 55 | 0.0006 |
| weasel2 | ridge_weasel | raw | raw+envelope | 142 | 0.8526 | 0.0037 | 88 | 3 | 51 | 0.0018 |
| weasel2 | ridge_weasel | raw | raw+diff2 | 142 | 0.8507 | 0.0018 | 87 | 4 | 51 | 0.0258 |
| weasel2 | ridge_weasel | raw | raw+haar | 142 | 0.8484 | -0.0005 | 75 | 2 | 65 | 0.1545 |
| weasel2 | ridge_weasel | raw | raw+ar | 142 | 0.8478 | -0.0011 | 55 | 19 | 68 | 0.0478 |
| weasel2 | ridge_weasel | raw | raw+acf | 142 | 0.8476 | -0.0012 | 50 | 5 | 87 | 0.0478 |
| hydra | ridge_hydra | published | raw+hilbert | 142 | 0.8626 | 0.0044 | 77 | 10 | 55 | 0.0722 |
| hydra | ridge_hydra | published | default+hilbert | 142 | 0.8625 | 0.0043 | 89 | 9 | 44 | 0.0000 |
| hydra | ridge_hydra | published | raw+envelope | 142 | 0.8609 | 0.0028 | 73 | 5 | 64 | 0.6285 |
| hydra | ridge_hydra | published | raw | 142 | 0.8599 | 0.0017 | 67 | 7 | 68 | 1.0000 |
| hydra | ridge_hydra | published | all | 142 | 0.8597 | 0.0015 | 60 | 6 | 76 | 1.0000 |
| hydra | ridge_hydra | published | raw+diff1 | 142 | 0.8583 | 0.0001 | 62 | 9 | 71 | 1.0000 |
| hydra | ridge_hydra | published | raw+ar | 142 | 0.8540 | -0.0042 | 52 | 7 | 83 | 0.0100 |
| hydra | ridge_hydra | published | raw+haar | 142 | 0.8535 | -0.0047 | 45 | 6 | 91 | 0.0001 |
| hydra | ridge_hydra | published | raw+acf | 142 | 0.8532 | -0.0050 | 49 | 4 | 89 | 0.0031 |
| hydra | ridge_hydra | published | raw+fft_abs | 142 | 0.8525 | -0.0057 | 43 | 5 | 94 | 0.0017 |
| hydra | ridge_hydra | published | raw+diff2 | 142 | 0.8508 | -0.0073 | 29 | 6 | 107 | 0.0000 |
| kgmtp | ridge | published | raw+hilbert | 142 | 0.8742 | -0.0020 | 55 | 7 | 80 | 0.0021 |
| kgmtp | ridge | published | raw+diff1 | 142 | 0.8736 | -0.0025 | 52 | 12 | 78 | 0.0011 |
| kgmtp | ridge | published | raw+envelope | 142 | 0.8724 | -0.0038 | 49 | 10 | 83 | 0.0005 |
| kgmtp | ridge | published | raw | 142 | 0.8716 | -0.0045 | 35 | 8 | 99 | 0.0000 |
| kgmtp | ridge | published | all | 142 | 0.8709 | -0.0053 | 37 | 9 | 96 | 0.0000 |
| kgmtp | ridge | published | raw+diff2 | 142 | 0.8697 | -0.0065 | 33 | 6 | 103 | 0.0000 |
| kgmtp | ridge | published | raw+haar | 142 | 0.8697 | -0.0065 | 30 | 9 | 103 | 0.0000 |
| kgmtp | ridge | published | raw+fft_abs | 142 | 0.8681 | -0.0081 | 27 | 6 | 109 | 0.0000 |
| kgmtp | ridge | published | raw+acf | 142 | 0.8618 | -0.0144 | 23 | 6 | 113 | 0.0000 |
| kgmtp | ridge | published | raw+ar | 142 | 0.8524 | -0.0238 | 11 | 6 | 125 | 0.0000 |
| multirocket | ridge | published | default+hilbert | 142 | 0.8707 | 0.0022 | 83 | 9 | 50 | 0.0024 |
| multirocket | ridge | published | raw+hilbert | 142 | 0.8690 | 0.0005 | 62 | 9 | 71 | 0.7841 |
| multirocket | ridge | published | raw+diff1 | 142 | 0.8685 | 0.0000 | 0 | 142 | 0 |  |
| multirocket | ridge | published | raw+envelope | 142 | 0.8676 | -0.0009 | 62 | 7 | 73 | 0.6019 |
| multirocket | ridge | published | raw | 142 | 0.8674 | -0.0011 | 54 | 6 | 82 | 0.0760 |
| multirocket | ridge | published | all | 142 | 0.8670 | -0.0015 | 48 | 7 | 87 | 0.0699 |
| multirocket | ridge | published | raw+haar | 142 | 0.8649 | -0.0036 | 37 | 7 | 98 | 0.0000 |
| multirocket | ridge | published | raw+diff2 | 142 | 0.8649 | -0.0037 | 42 | 12 | 88 | 0.0002 |
| multirocket | ridge | published | raw+fft_abs | 142 | 0.8649 | -0.0037 | 39 | 6 | 97 | 0.0005 |
| multirocket | ridge | published | raw+acf | 142 | 0.8570 | -0.0115 | 32 | 3 | 107 | 0.0000 |
| multirocket | ridge | published | raw+ar | 142 | 0.8467 | -0.0219 | 14 | 5 | 123 | 0.0000 |
| quant | extratrees | published | default+acf@native | 142 | 0.8579 | 0.0028 | 74 | 9 | 59 | 0.1520 |
| quant | extratrees | published | default+hilbert@native | 142 | 0.8566 | 0.0016 | 73 | 7 | 62 | 0.3709 |
| quant | extratrees | published | default+ar@native | 142 | 0.8554 | 0.0003 | 71 | 13 | 58 | 0.4302 |
| quant | extratrees | published | default+envelope@native | 142 | 0.8552 | 0.0002 | 78 | 5 | 59 | 0.5530 |
| quant | extratrees | published | default+diff1@native | 142 | 0.8547 | -0.0004 | 62 | 10 | 70 | 0.5530 |
| quant | extratrees | published | default+haar@native | 142 | 0.8540 | -0.0011 | 56 | 10 | 76 | 0.0886 |
| quant | extratrees | published | default-diff2@native | 142 | 0.8512 | -0.0039 | 55 | 7 | 80 | 0.0058 |
| quant | extratrees | published | all | 142 | 0.8511 | -0.0040 | 43 | 4 | 95 | 0.0004 |
| quant | extratrees | published | default-fft_abs@native | 142 | 0.8482 | -0.0069 | 46 | 8 | 88 | 0.0000 |
| quant | extratrees | published | default-diff1_smooth@native | 142 | 0.8462 | -0.0088 | 33 | 6 | 103 | 0.0000 |
| quant | extratrees | published | raw+fft_abs | 142 | 0.8363 | -0.0188 | 23 | 6 | 113 | 0.0000 |
| quant | extratrees | published | raw+diff1_smooth | 142 | 0.8351 | -0.0200 | 22 | 6 | 114 | 0.0000 |
| quant | extratrees | published | raw+diff1 | 142 | 0.8347 | -0.0204 | 17 | 6 | 119 | 0.0000 |
| quant | extratrees | published | raw+haar | 142 | 0.8329 | -0.0222 | 16 | 7 | 119 | 0.0000 |
| quant | extratrees | published | raw+diff2 | 142 | 0.8318 | -0.0233 | 14 | 4 | 124 | 0.0000 |
| quant | extratrees | published | raw+acf | 142 | 0.8261 | -0.0290 | 16 | 3 | 123 | 0.0000 |
| quant | extratrees | published | raw+hilbert | 142 | 0.8223 | -0.0327 | 27 | 5 | 110 | 0.0000 |
| quant | extratrees | published | raw+ar | 142 | 0.8206 | -0.0344 | 18 | 4 | 120 | 0.0000 |
| quant | extratrees | published | raw+envelope | 142 | 0.8200 | -0.0351 | 17 | 3 | 122 | 0.0000 |
| quant | extratrees | published | raw | 142 | 0.8165 | -0.0386 | 21 | 4 | 117 | 0.0000 |
| rdst | ridge_rdst | published | raw+diff1+hilbert | 142 | 0.8681 | 0.0051 | 93 | 6 | 43 | 0.0000 |
| rdst | ridge_rdst | published | raw+hilbert | 142 | 0.8663 | 0.0033 | 93 | 4 | 45 | 0.0000 |
| rdst | ridge_rdst | published | raw+diff1 | 142 | 0.8649 | 0.0019 | 83 | 5 | 54 | 0.1148 |
| rdst | ridge_rdst | published | all | 142 | 0.8644 | 0.0013 | 80 | 2 | 60 | 0.1502 |
| rdst | ridge_rdst | published | raw+envelope | 142 | 0.8637 | 0.0007 | 78 | 5 | 59 | 0.2744 |
| rdst | ridge_rdst | published | raw | 142 | 0.8630 | 0.0000 | 0 | 142 | 0 |  |
| rdst | ridge_rdst | published | raw+fft_abs | 142 | 0.8613 | -0.0017 | 62 | 4 | 76 | 0.5244 |
| rdst | ridge_rdst | published | raw+haar | 142 | 0.8597 | -0.0033 | 67 | 1 | 74 | 0.4692 |
| rdst | ridge_rdst | published | raw+diff2 | 142 | 0.8596 | -0.0034 | 58 | 4 | 80 | 0.2365 |
| rdst | ridge_rdst | published | raw+ar | 142 | 0.8589 | -0.0042 | 44 | 5 | 93 | 0.0000 |
| rdst | ridge_rdst | published | raw+acf | 142 | 0.8531 | -0.0099 | 26 | 3 | 113 | 0.0000 |
| weasel2 | ridge_weasel | published | all | 142 | 0.8600 | 0.0018 | 83 | 4 | 55 | 0.0091 |
| weasel2 | ridge_weasel | published | raw+diff1 | 142 | 0.8565 | -0.0017 | 44 | 2 | 96 | 0.0003 |
| weasel2 | ridge_weasel | published | raw+hilbert | 142 | 0.8542 | -0.0040 | 47 | 2 | 93 | 0.0003 |
| weasel2 | ridge_weasel | published | raw+fft_abs | 142 | 0.8537 | -0.0045 | 43 | 3 | 96 | 0.0002 |
| weasel2 | ridge_weasel | published | raw+envelope | 142 | 0.8526 | -0.0057 | 45 | 4 | 93 | 0.0000 |
| weasel2 | ridge_weasel | published | raw+diff2 | 142 | 0.8507 | -0.0075 | 32 | 4 | 106 | 0.0000 |
| weasel2 | ridge_weasel | published | raw | 142 | 0.8489 | -0.0093 | 35 | 2 | 105 | 0.0000 |
| weasel2 | ridge_weasel | published | raw+haar | 142 | 0.8484 | -0.0098 | 36 | 2 | 104 | 0.0000 |
| weasel2 | ridge_weasel | published | raw+ar | 142 | 0.8478 | -0.0104 | 28 | 2 | 112 | 0.0000 |
| weasel2 | ridge_weasel | published | raw+acf | 142 | 0.8476 | -0.0106 | 39 | 2 | 101 | 0.0000 |
