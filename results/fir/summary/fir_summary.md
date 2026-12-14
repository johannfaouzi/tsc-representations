# Confirmation of the local Hilbert filter

142 datasets, resamples 10-29 (not used to choose the filter), default classifiers. Differences in accuracy points; Holm correction within each algorithm and dataset group.

C1 (filter beats the first difference for at least 5 of 6 algorithms): 5 of 6 positive, 0 significant.

## Pre-specified contrasts

| algorithm | datasets | hypothesis | arm | reference | n | mean_delta | median_delta | wins | losses | p | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| multirocket | all | C1 | raw+hilbert_fir16 | raw+diff1 | 142 | 0.2108 | 0.0000 | 70 | 61 | 0.1409 | 0.4226 |
| multirocket | all | C2 (descriptive) | raw+hilbert_fir16 | raw+hilbert | 142 | 0.1973 | 0.0404 | 76 | 54 | 0.0431 | 0.1724 |
| multirocket | all | C3 | raw+hilbert_fir16 | published | 142 | 0.2108 | 0.0000 | 70 | 61 | 0.1409 | 0.4226 |
| multirocket | all | C4 | raw+hilbert_fir16+hilbert | raw+diff1+hilbert | 142 | 0.0842 | -0.0059 | 58 | 72 | 0.9629 | 0.9629 |
| multirocket | redux30 | C1 | raw+hilbert_fir16 | raw+diff1 | 30 | 0.2778 | 0.2589 | 19 | 11 | 0.0384 | 0.1537 |
| multirocket | redux30 | C2 (descriptive) | raw+hilbert_fir16 | raw+hilbert | 30 | -0.0643 | -0.1137 | 12 | 18 | 0.2710 | 0.2710 |
| multirocket | redux30 | C3 | raw+hilbert_fir16 | published | 30 | 0.2778 | 0.2589 | 19 | 11 | 0.0384 | 0.1537 |
| multirocket | redux30 | C4 | raw+hilbert_fir16+hilbert | raw+diff1+hilbert | 30 | 0.1552 | 0.0473 | 16 | 12 | 0.1256 | 0.2512 |
| hydra | all | C1 | raw+hilbert_fir16 | raw+diff1 | 142 | 0.3159 | 0.0822 | 75 | 60 | 0.0207 | 0.0827 |
| hydra | all | C2 (descriptive) | raw+hilbert_fir16 | raw+hilbert | 142 | -0.0965 | 0.0000 | 62 | 70 | 0.1301 | 0.2602 |
| hydra | all | C3 | raw+hilbert_fir16 | published | 142 | 0.3465 | 0.0662 | 74 | 60 | 0.0264 | 0.0827 |
| hydra | all | C4 | raw+hilbert_fir16+hilbert | raw+diff1+hilbert | 142 | 0.1438 | 0.0253 | 75 | 60 | 0.3905 | 0.3905 |
| hydra | redux30 | C1 | raw+hilbert_fir16 | raw+diff1 | 30 | 0.5026 | 0.4841 | 20 | 10 | 0.0128 | 0.0257 |
| hydra | redux30 | C2 (descriptive) | raw+hilbert_fir16 | raw+hilbert | 30 | -0.5994 | -0.3652 | 8 | 21 | 0.0056 | 0.0167 |
| hydra | redux30 | C3 | raw+hilbert_fir16 | published | 30 | 0.6445 | 0.4253 | 22 | 8 | 0.0040 | 0.0161 |
| hydra | redux30 | C4 | raw+hilbert_fir16+hilbert | raw+diff1+hilbert | 30 | 0.1038 | 0.0565 | 17 | 13 | 0.4045 | 0.4045 |
| kgmtp | all | C1 | raw+hilbert_fir16 | raw+diff1 | 142 | 0.1632 | 0.0000 | 70 | 61 | 0.2318 | 0.7095 |
| kgmtp | all | C2 (descriptive) | raw+hilbert_fir16 | raw+hilbert | 142 | 0.1212 | 0.0154 | 74 | 56 | 0.1774 | 0.7095 |
| kgmtp | all | C3 | raw+hilbert_fir16+hilbert | raw+diff1+hilbert | 142 | 0.0155 | 0.0000 | 64 | 68 | 0.5145 | 0.8032 |
| kgmtp | all | C3 (descriptive) | raw+hilbert_fir16+hilbert | published | 142 | 0.0067 | -0.0000 | 63 | 70 | 0.4016 | 0.8032 |
| kgmtp | redux30 | C1 | raw+hilbert_fir16 | raw+diff1 | 30 | 0.3591 | 0.1617 | 19 | 11 | 0.0185 | 0.0741 |
| kgmtp | redux30 | C2 (descriptive) | raw+hilbert_fir16 | raw+hilbert | 30 | -0.1356 | -0.0980 | 9 | 20 | 0.1207 | 0.3620 |
| kgmtp | redux30 | C3 | raw+hilbert_fir16+hilbert | raw+diff1+hilbert | 30 | 0.1076 | 0.0486 | 18 | 10 | 0.2946 | 0.4420 |
| kgmtp | redux30 | C3 (descriptive) | raw+hilbert_fir16+hilbert | published | 30 | 0.1303 | 0.0902 | 18 | 12 | 0.2210 | 0.4420 |
| quant | all | C1 | raw+hilbert_fir16 | raw+diff1 | 142 | -0.1428 | 0.0110 | 73 | 63 | 0.9662 | 1.0000 |
| quant | all | C2 | raw+hilbert_fir16 | raw+hilbert | 142 | 1.0856 | 0.4653 | 103 | 34 | 0.0000 | 0.0000 |
| quant | all | C3 | default:fir16@native | published | 142 | 0.0284 | 0.0000 | 68 | 64 | 0.8773 | 1.0000 |
| quant | redux30 | C1 | raw+hilbert_fir16 | raw+diff1 | 30 | 0.4353 | 0.1259 | 19 | 10 | 0.2429 | 0.7288 |
| quant | redux30 | C2 | raw+hilbert_fir16 | raw+hilbert | 30 | 0.1860 | 0.0461 | 17 | 13 | 0.5028 | 0.8235 |
| quant | redux30 | C3 | default:fir16@native | published | 30 | 0.1023 | 0.0398 | 16 | 12 | 0.4117 | 0.8235 |
| rdst | all | C1 | raw+hilbert_fir16 | raw+diff1 | 142 | 0.2522 | 0.0117 | 73 | 64 | 0.1769 | 0.3538 |
| rdst | all | C2 (descriptive) | raw+hilbert_fir16 | raw+hilbert | 142 | 0.1125 | 0.0297 | 73 | 57 | 0.1160 | 0.3479 |
| rdst | all | C4 | raw+hilbert_fir16+hilbert | raw+diff1+hilbert | 142 | 0.0598 | 0.0000 | 66 | 67 | 0.7781 | 0.7781 |
| rdst | redux30 | C1 | raw+hilbert_fir16 | raw+diff1 | 30 | 0.6462 | 0.1052 | 16 | 14 | 0.1359 | 0.4077 |
| rdst | redux30 | C2 (descriptive) | raw+hilbert_fir16 | raw+hilbert | 30 | -0.2229 | -0.0919 | 12 | 17 | 0.3357 | 0.6715 |
| rdst | redux30 | C4 | raw+hilbert_fir16+hilbert | raw+diff1+hilbert | 30 | 0.1376 | 0.1295 | 16 | 14 | 0.4161 | 0.6715 |
| weasel2 | all | C1 | raw+hilbert_fir16 | raw+diff1 | 142 | 0.2229 | 0.0408 | 73 | 65 | 0.0566 | 0.1698 |
| weasel2 | all | C2 | raw+hilbert_fir16 | raw+hilbert | 142 | 0.4256 | 0.1702 | 87 | 49 | 0.0001 | 0.0004 |
| weasel2 | all | C3 | raw+hilbert_fir16 | published | 142 | 0.0688 | -0.0273 | 63 | 75 | 0.5886 | 0.8411 |
| weasel2 | all | C4 | raw+hilbert_fir16+hilbert | raw+diff1+hilbert | 142 | 0.0711 | 0.0266 | 73 | 65 | 0.4205 | 0.8411 |
| weasel2 | redux30 | C1 | raw+hilbert_fir16 | raw+diff1 | 30 | 0.2366 | 0.0893 | 16 | 14 | 0.1347 | 0.5389 |
| weasel2 | redux30 | C2 | raw+hilbert_fir16 | raw+hilbert | 30 | 0.3206 | 0.0581 | 15 | 14 | 0.3927 | 1.0000 |
| weasel2 | redux30 | C3 | raw+hilbert_fir16 | published | 30 | 0.0968 | -0.0565 | 12 | 17 | 0.8983 | 1.0000 |
| weasel2 | redux30 | C4 | raw+hilbert_fir16+hilbert | raw+diff1+hilbert | 30 | 0.0104 | 0.0198 | 15 | 14 | 0.8815 | 1.0000 |

## Kernel length: gain over raw only

17, 33 and 65 taps (half-widths 8, 16, 32), with the full Hilbert transform and the first difference for reference.

| algorithm | raw+hilbert_fir8 | raw+hilbert_fir16 | raw+hilbert_fir32 | raw+hilbert | raw+diff1 |
| --- | --- | --- | --- | --- | --- |
| hydra | 0.0740 | 0.1630 | 0.2620 | 0.2600 | -0.1530 |
| kgmtp | 0.3740 | 0.3790 | 0.4210 | 0.2580 | 0.2160 |
| multirocket | 0.3290 | 0.3640 | 0.3390 | 0.1670 | 0.1530 |
| quant | 1.7800 | 1.7000 | 1.4310 | 0.6150 | 1.8430 |
| rdst | 0.3700 | 0.4380 | 0.4490 | 0.3260 | 0.1860 |
| weasel2 | 1.0180 | 0.9660 | 0.9350 | 0.5400 | 0.7430 |
