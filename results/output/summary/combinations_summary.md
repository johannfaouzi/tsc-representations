# Combinations from the saved probabilities

8520 task files; combinations needing the training side (wavg, stack) cover 142 datasets. Differences in accuracy points, each on the datasets where both sides exist; Holm correction within each algorithm.

## Mean accuracy per combination

| algorithm | arm | avg | avg:blocks | avg:default+alt | avg:default+alt+blocks | avg:default+alt+nb | single:extratrees | single:extratrees50 | single:gaussiannb | single:mixednb_rdst | single:multinomialnb | single:ridge | single:ridge_hydra | single:ridge_rdst | single:ridge_weasel | stack:default+alt | stack:default+alt+nb | wavg:blocks | wavg:default+alt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| across: all six | published | 88.2700 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| across: all six | with Hilbert | 88.2000 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| across: multirocket+hydra | published | 87.5000 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| across: multirocket+hydra | with Hilbert | 87.6300 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| hydra | all |  | 85.2600 | 86.4200 | 86.1000 | 85.8200 |  | 84.4200 | 63.0600 |  |  |  | 85.8800 |  |  | 85.9200 | 85.8500 | 85.6800 | 86.5100 |
| hydra | default+hilbert |  | 86.1300 | 86.7300 | 86.7800 | 85.9800 |  | 84.6500 | 66.6300 |  |  |  | 86.0000 |  |  | 86.2800 | 86.2000 | 86.2400 | 86.8800 |
| hydra | published |  |  | 86.4700 |  | 85.7400 |  | 84.3300 | 65.7900 |  |  |  | 85.6200 |  |  | 86.0600 | 86.0400 |  | 86.5700 |
| hydra | raw |  |  | 86.4700 |  | 85.7600 |  | 84.3500 | 66.5800 |  |  |  | 85.7600 |  |  | 86.0500 | 86.0000 |  | 86.5800 |
| hydra | raw+hilbert |  | 86.0400 | 86.6400 | 86.6700 | 85.8600 |  | 84.5400 | 66.9400 |  |  |  | 86.0500 |  |  | 86.2000 | 86.1200 | 86.1000 | 86.7500 |
| kgmtp | all |  | 87.1100 | 87.2900 | 87.4500 | 87.2300 |  | 85.7600 | 68.6600 |  |  | 86.8600 |  |  |  | 87.5500 | 87.5500 | 87.4900 | 87.7900 |
| kgmtp | published |  |  | 87.6800 |  | 87.3800 |  | 85.9900 | 68.7100 |  |  | 87.3300 |  |  |  | 87.7900 | 87.7700 |  | 87.9600 |
| kgmtp | raw |  |  | 87.3300 |  | 87.0400 |  | 85.5600 | 68.9700 |  |  | 86.9400 |  |  |  | 87.4100 | 87.3300 |  | 87.5700 |
| kgmtp | raw+diff1+hilbert |  | 87.4800 | 87.6000 | 87.7900 | 87.3200 |  | 85.9100 | 68.6400 |  |  | 87.3200 |  |  |  | 87.7300 | 87.7000 | 87.5900 | 87.8900 |
| kgmtp | raw+hilbert |  | 87.2800 | 87.4700 | 87.6600 | 87.1900 |  | 85.7000 | 69.3100 |  |  | 87.2000 |  |  |  | 87.5300 | 87.5000 | 87.4400 | 87.7300 |
| multirocket | all |  | 86.6400 | 86.9200 | 87.0400 | 86.8000 |  | 85.3500 | 68.4300 |  |  | 86.3200 |  |  |  | 87.0700 | 87.0100 | 87.1100 | 87.3500 |
| multirocket | default+hilbert |  | 86.8600 | 87.1200 | 87.2900 | 86.7700 |  | 85.5000 | 67.4900 |  |  | 86.7200 |  |  |  | 87.2200 | 87.1400 | 86.9400 | 87.3100 |
| multirocket | published |  |  | 86.8700 |  | 86.4600 |  | 85.2300 | 66.4600 |  |  | 86.4900 |  |  |  | 86.9200 | 86.8200 |  | 87.0700 |
| multirocket | raw |  |  | 86.8600 |  | 86.5400 |  | 85.0800 | 68.2400 |  |  | 86.4200 |  |  |  | 86.8800 | 86.8600 |  | 87.0600 |
| multirocket | raw+hilbert |  | 86.6900 | 87.0000 | 87.0700 | 86.7100 |  | 85.3100 | 68.3800 |  |  | 86.5700 |  |  |  | 87.0700 | 87.0500 | 86.8500 | 87.2700 |
| quant | all |  | 83.7300 | 85.0500 | 84.7500 | 84.8200 | 84.8500 |  | 70.8900 |  |  | 79.6000 |  |  |  | 85.4900 | 85.4900 | 84.6000 | 85.7500 |
| quant | default+hilbert@native |  | 84.7700 | 85.4300 | 85.5800 | 84.9000 | 85.2800 |  | 69.9300 |  |  | 75.8300 |  |  |  | 85.8200 | 85.6900 | 85.6100 | 86.1000 |
| quant | published |  |  | 85.2400 |  | 84.5200 | 85.2100 |  | 68.7500 |  |  | 75.3500 |  |  |  | 85.5300 | 85.4300 |  | 85.7500 |
| quant | raw |  |  | 81.6400 |  | 81.3100 | 81.2800 |  | 65.9900 |  |  | 75.5600 |  |  |  | 82.2800 | 82.1600 |  | 82.5400 |
| quant | raw+hilbert |  | 81.7200 | 82.1400 | 82.3200 | 82.1600 | 81.7800 |  | 67.8900 |  |  | 76.9600 |  |  |  | 82.9200 | 82.8400 | 82.9000 | 83.0700 |
| rdst | all |  | 86.0100 | 86.3800 | 86.5900 | 85.6300 |  | 85.2700 |  | 64.6200 |  |  |  | 78.6800 |  | 85.8900 | 85.8100 | 86.3400 | 86.4200 |
| rdst | published |  |  | 86.6800 |  | 85.9700 |  | 85.1600 |  | 65.9900 |  |  |  | 85.6800 |  | 86.0300 | 85.9900 |  | 86.7100 |
| rdst | raw |  |  | 86.6800 |  | 85.9700 |  | 85.1600 |  | 65.9900 |  |  |  | 85.6800 |  | 86.0300 | 85.9900 |  | 86.7100 |
| rdst | raw+diff1+hilbert |  | 86.4600 | 87.0000 | 87.0000 | 86.2400 |  | 85.4500 |  | 67.3100 |  |  |  | 86.1800 |  | 86.4200 | 86.3600 | 86.6000 | 87.0300 |
| rdst | raw+hilbert |  | 86.2200 | 86.8700 | 86.8400 | 86.1000 |  | 85.3200 |  | 66.9700 |  |  |  | 86.0200 |  | 86.1600 | 86.0700 | 86.3200 | 86.8800 |
| weasel2 | all |  | 85.9200 | 86.2300 | 86.4700 | 85.1200 |  | 83.6400 |  |  | 78.1400 |  |  |  | 85.8300 | 85.8400 | 85.5400 | 85.3100 | 86.2800 |
| weasel2 | default+hilbert |  | 85.9000 | 85.9000 | 86.2600 | 84.9700 |  | 83.3500 |  |  | 77.4100 |  |  |  | 85.7100 | 85.5400 | 85.3700 | 85.7300 | 86.0300 |
| weasel2 | published |  |  | 85.8200 |  | 84.8200 |  | 82.7000 |  |  | 77.5700 |  |  |  | 85.6800 | 85.3600 | 85.3200 |  | 85.9500 |
| weasel2 | raw |  |  | 84.9800 |  | 84.0600 |  | 82.5800 |  |  | 76.2400 |  |  |  | 84.6200 | 84.4100 | 84.2500 |  | 85.0600 |
| weasel2 | raw+hilbert |  | 85.2100 | 85.4900 | 85.6100 | 84.4900 |  | 83.2700 |  |  | 76.7200 |  |  |  | 85.1400 | 84.9700 | 84.7500 | 85.2400 | 85.5300 |

## Against the default classifier and the equal-weight ensemble

| algorithm | arm | combo | reference | n | mean_delta | wins | losses | p | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| multirocket | all | avg:blocks | single:ridge | 142 | 0.3215 | 78 | 58 | 0.0288 | 1.0000 |
| multirocket | all | avg:blocks | avg:default+alt | 142 | -0.2767 | 64 | 70 | 0.4870 | 1.0000 |
| multirocket | all | avg:default+alt | single:ridge | 142 | 0.5982 | 81 | 51 | 0.0001 | 0.0048 |
| multirocket | all | avg:default+alt+blocks | single:ridge | 142 | 0.7199 | 105 | 28 | 0.0000 | 0.0000 |
| multirocket | all | avg:default+alt+blocks | avg:default+alt | 142 | 0.1217 | 78 | 53 | 0.0374 | 1.0000 |
| multirocket | all | avg:default+alt+nb | single:ridge | 62 | 0.2771 | 30 | 30 | 0.7266 | 1.0000 |
| multirocket | all | avg:default+alt+nb | avg:default+alt | 62 | -0.5079 | 5 | 53 | 0.0000 | 0.0000 |
| multirocket | all | stack:default+alt | single:ridge | 62 | 0.5536 | 37 | 19 | 0.0042 | 0.1972 |
| multirocket | all | stack:default+alt | avg:default+alt | 62 | -0.2314 | 25 | 31 | 0.2708 | 1.0000 |
| multirocket | all | stack:default+alt+nb | single:ridge | 62 | 0.4883 | 34 | 21 | 0.0190 | 0.7591 |
| multirocket | all | stack:default+alt+nb | avg:default+alt | 62 | -0.2967 | 21 | 35 | 0.0466 | 1.0000 |
| multirocket | all | wavg:blocks | single:ridge | 62 | 0.5852 | 39 | 22 | 0.0087 | 0.3674 |
| multirocket | all | wavg:blocks | avg:default+alt | 62 | -0.1998 | 29 | 32 | 0.7330 | 1.0000 |
| multirocket | all | wavg:default+alt | single:ridge | 62 | 0.8306 | 39 | 20 | 0.0001 | 0.0042 |
| multirocket | all | wavg:default+alt | avg:default+alt | 62 | 0.0457 | 28 | 20 | 0.1329 | 1.0000 |
| multirocket | default+hilbert | avg:blocks | single:ridge | 142 | 0.1379 | 67 | 56 | 0.0277 | 1.0000 |
| multirocket | default+hilbert | avg:blocks | avg:default+alt | 142 | -0.2538 | 67 | 64 | 0.2702 | 1.0000 |
| multirocket | default+hilbert | avg:default+alt | single:ridge | 142 | 0.3917 | 73 | 58 | 0.0203 | 0.7702 |
| multirocket | default+hilbert | avg:default+alt+blocks | single:ridge | 142 | 0.5674 | 105 | 26 | 0.0000 | 0.0000 |
| multirocket | default+hilbert | avg:default+alt+blocks | avg:default+alt | 142 | 0.1757 | 86 | 45 | 0.0006 | 0.0343 |
| multirocket | default+hilbert | avg:default+alt+nb | single:ridge | 62 | -0.0443 | 22 | 38 | 0.2993 | 1.0000 |
| multirocket | default+hilbert | avg:default+alt+nb | avg:default+alt | 62 | -0.4180 | 12 | 45 | 0.0000 | 0.0004 |
| multirocket | default+hilbert | stack:default+alt | single:ridge | 62 | 0.3988 | 35 | 25 | 0.0646 | 1.0000 |
| multirocket | default+hilbert | stack:default+alt | avg:default+alt | 62 | 0.0250 | 33 | 23 | 0.0882 | 1.0000 |
| multirocket | default+hilbert | stack:default+alt+nb | single:ridge | 62 | 0.3183 | 28 | 30 | 0.3274 | 1.0000 |
| multirocket | default+hilbert | stack:default+alt+nb | avg:default+alt | 62 | -0.0555 | 37 | 22 | 0.3552 | 1.0000 |
| multirocket | default+hilbert | wavg:blocks | single:ridge | 62 | 0.1189 | 29 | 26 | 0.4164 | 1.0000 |
| multirocket | default+hilbert | wavg:blocks | avg:default+alt | 62 | -0.2549 | 26 | 31 | 0.2412 | 1.0000 |
| multirocket | default+hilbert | wavg:default+alt | single:ridge | 62 | 0.4933 | 32 | 25 | 0.0359 | 1.0000 |
| multirocket | default+hilbert | wavg:default+alt | avg:default+alt | 62 | 0.1195 | 34 | 13 | 0.0147 | 0.6035 |
| multirocket | published | avg:default+alt | single:ridge | 142 | 0.3842 | 67 | 64 | 0.0835 | 1.0000 |
| multirocket | published | avg:default+alt+nb | single:ridge | 62 | -0.0370 | 26 | 33 | 0.4193 | 1.0000 |
| multirocket | published | avg:default+alt+nb | avg:default+alt | 62 | -0.5000 | 8 | 48 | 0.0000 | 0.0000 |
| multirocket | published | stack:default+alt | single:ridge | 62 | 0.4233 | 36 | 22 | 0.0190 | 0.7591 |
| multirocket | published | stack:default+alt | avg:default+alt | 62 | -0.0397 | 30 | 25 | 0.5134 | 1.0000 |
| multirocket | published | stack:default+alt+nb | single:ridge | 62 | 0.3259 | 32 | 27 | 0.2075 | 1.0000 |
| multirocket | published | stack:default+alt+nb | avg:default+alt | 62 | -0.1371 | 26 | 31 | 0.5381 | 1.0000 |
| multirocket | published | wavg:default+alt | single:ridge | 62 | 0.5695 | 39 | 22 | 0.0030 | 0.1463 |
| multirocket | published | wavg:default+alt | avg:default+alt | 62 | 0.1065 | 33 | 13 | 0.0059 | 0.2656 |
| multirocket | raw | avg:default+alt | single:ridge | 142 | 0.4384 | 79 | 52 | 0.0018 | 0.0899 |
| multirocket | raw | avg:default+alt+nb | single:ridge | 62 | 0.1281 | 26 | 34 | 0.9941 | 1.0000 |
| multirocket | raw | avg:default+alt+nb | avg:default+alt | 62 | -0.4421 | 10 | 48 | 0.0000 | 0.0000 |
| multirocket | raw | stack:default+alt | single:ridge | 62 | 0.4719 | 41 | 17 | 0.0026 | 0.1282 |
| multirocket | raw | stack:default+alt | avg:default+alt | 62 | -0.0983 | 32 | 22 | 0.9931 | 1.0000 |
| multirocket | raw | stack:default+alt+nb | single:ridge | 62 | 0.4467 | 35 | 22 | 0.0084 | 0.3630 |
| multirocket | raw | stack:default+alt+nb | avg:default+alt | 62 | -0.1235 | 26 | 28 | 0.4358 | 1.0000 |
| multirocket | raw | wavg:default+alt | single:ridge | 62 | 0.6528 | 38 | 18 | 0.0009 | 0.0455 |
| multirocket | raw | wavg:default+alt | avg:default+alt | 62 | 0.0825 | 34 | 15 | 0.0042 | 0.1972 |
| multirocket | raw+hilbert | avg:blocks | single:ridge | 142 | 0.1266 | 67 | 55 | 0.0295 | 1.0000 |
| multirocket | raw+hilbert | avg:blocks | avg:default+alt | 142 | -0.3028 | 60 | 71 | 0.0763 | 1.0000 |
| multirocket | raw+hilbert | avg:default+alt | single:ridge | 142 | 0.4294 | 75 | 59 | 0.0069 | 0.3016 |
| multirocket | raw+hilbert | avg:default+alt+blocks | single:ridge | 142 | 0.4991 | 103 | 30 | 0.0000 | 0.0000 |
| multirocket | raw+hilbert | avg:default+alt+blocks | avg:default+alt | 142 | 0.0697 | 79 | 49 | 0.0821 | 1.0000 |
| multirocket | raw+hilbert | avg:default+alt+nb | single:ridge | 62 | 0.0103 | 22 | 36 | 0.4715 | 1.0000 |
| multirocket | raw+hilbert | avg:default+alt+nb | avg:default+alt | 62 | -0.5080 | 9 | 49 | 0.0000 | 0.0000 |
| multirocket | raw+hilbert | stack:default+alt | single:ridge | 62 | 0.3686 | 34 | 21 | 0.0697 | 1.0000 |
| multirocket | raw+hilbert | stack:default+alt | avg:default+alt | 62 | -0.1497 | 30 | 25 | 0.7757 | 1.0000 |
| multirocket | raw+hilbert | stack:default+alt+nb | single:ridge | 62 | 0.3499 | 35 | 23 | 0.0849 | 1.0000 |
| multirocket | raw+hilbert | stack:default+alt+nb | avg:default+alt | 62 | -0.1684 | 26 | 28 | 0.4695 | 1.0000 |
| multirocket | raw+hilbert | wavg:blocks | single:ridge | 62 | 0.1454 | 33 | 25 | 0.1116 | 1.0000 |
| multirocket | raw+hilbert | wavg:blocks | avg:default+alt | 62 | -0.3729 | 26 | 32 | 0.0534 | 1.0000 |
| multirocket | raw+hilbert | wavg:default+alt | single:ridge | 62 | 0.5671 | 37 | 22 | 0.0028 | 0.1371 |
| multirocket | raw+hilbert | wavg:default+alt | avg:default+alt | 62 | 0.0488 | 28 | 17 | 0.1403 | 1.0000 |
| hydra | all | avg:blocks | single:ridge_hydra | 142 | -0.6166 | 51 | 85 | 0.0005 | 0.0233 |
| hydra | all | avg:blocks | avg:default+alt | 142 | -1.1647 | 51 | 81 | 0.0001 | 0.0065 |
| hydra | all | avg:default+alt | single:ridge_hydra | 142 | 0.5481 | 76 | 54 | 0.0012 | 0.0508 |
| hydra | all | avg:default+alt+blocks | single:ridge_hydra | 142 | 0.2240 | 80 | 56 | 0.0097 | 0.3194 |
| hydra | all | avg:default+alt+blocks | avg:default+alt | 142 | -0.3241 | 70 | 65 | 0.8279 | 1.0000 |
| hydra | all | avg:default+alt+nb | single:ridge_hydra | 142 | -0.0578 | 47 | 88 | 0.0086 | 0.2941 |
| hydra | all | avg:default+alt+nb | avg:default+alt | 142 | -0.6060 | 22 | 111 | 0.0000 | 0.0000 |
| hydra | all | stack:default+alt | single:ridge_hydra | 142 | 0.0423 | 73 | 61 | 0.2775 | 1.0000 |
| hydra | all | stack:default+alt | avg:default+alt | 142 | -0.5058 | 60 | 69 | 0.0532 | 1.0000 |
| hydra | all | stack:default+alt+nb | single:ridge_hydra | 142 | -0.0295 | 69 | 67 | 0.6235 | 1.0000 |
| hydra | all | stack:default+alt+nb | avg:default+alt | 142 | -0.5776 | 54 | 78 | 0.0036 | 0.1422 |
| hydra | all | wavg:blocks | single:ridge_hydra | 142 | -0.1912 | 67 | 67 | 0.5203 | 1.0000 |
| hydra | all | wavg:blocks | avg:default+alt | 142 | -0.7393 | 59 | 76 | 0.0635 | 1.0000 |
| hydra | all | wavg:default+alt | single:ridge_hydra | 142 | 0.6346 | 81 | 51 | 0.0000 | 0.0011 |
| hydra | all | wavg:default+alt | avg:default+alt | 142 | 0.0864 | 80 | 35 | 0.0000 | 0.0006 |
| hydra | default+hilbert | avg:blocks | single:ridge_hydra | 142 | 0.1221 | 69 | 64 | 0.3690 | 1.0000 |
| hydra | default+hilbert | avg:blocks | avg:default+alt | 142 | -0.6068 | 63 | 71 | 0.0656 | 1.0000 |
| hydra | default+hilbert | avg:default+alt | single:ridge_hydra | 142 | 0.7289 | 78 | 56 | 0.0007 | 0.0303 |
| hydra | default+hilbert | avg:default+alt+blocks | single:ridge_hydra | 142 | 0.7769 | 99 | 34 | 0.0000 | 0.0000 |
| hydra | default+hilbert | avg:default+alt+blocks | avg:default+alt | 142 | 0.0480 | 85 | 49 | 0.0940 | 1.0000 |
| hydra | default+hilbert | avg:default+alt+nb | single:ridge_hydra | 142 | -0.0257 | 47 | 87 | 0.0322 | 0.9015 |
| hydra | default+hilbert | avg:default+alt+nb | avg:default+alt | 142 | -0.7546 | 23 | 110 | 0.0000 | 0.0000 |
| hydra | default+hilbert | stack:default+alt | single:ridge_hydra | 142 | 0.2757 | 74 | 61 | 0.0682 | 1.0000 |
| hydra | default+hilbert | stack:default+alt | avg:default+alt | 142 | -0.4532 | 66 | 66 | 0.2500 | 1.0000 |
| hydra | default+hilbert | stack:default+alt+nb | single:ridge_hydra | 142 | 0.1922 | 67 | 67 | 0.3756 | 1.0000 |
| hydra | default+hilbert | stack:default+alt+nb | avg:default+alt | 142 | -0.5367 | 52 | 82 | 0.0013 | 0.0523 |
| hydra | default+hilbert | wavg:blocks | single:ridge_hydra | 142 | 0.2361 | 73 | 60 | 0.0881 | 1.0000 |
| hydra | default+hilbert | wavg:blocks | avg:default+alt | 142 | -0.4928 | 70 | 66 | 0.1417 | 1.0000 |
| hydra | default+hilbert | wavg:default+alt | single:ridge_hydra | 142 | 0.8735 | 84 | 50 | 0.0000 | 0.0000 |
| hydra | default+hilbert | wavg:default+alt | avg:default+alt | 142 | 0.1446 | 85 | 31 | 0.0000 | 0.0000 |
| hydra | published | avg:default+alt | single:ridge_hydra | 142 | 0.8463 | 80 | 53 | 0.0001 | 0.0048 |
| hydra | published | avg:default+alt+nb | single:ridge_hydra | 142 | 0.1179 | 52 | 85 | 0.0474 | 1.0000 |
| hydra | published | avg:default+alt+nb | avg:default+alt | 142 | -0.7283 | 25 | 108 | 0.0000 | 0.0000 |
| hydra | published | stack:default+alt | single:ridge_hydra | 142 | 0.4340 | 75 | 62 | 0.0420 | 1.0000 |
| hydra | published | stack:default+alt | avg:default+alt | 142 | -0.4123 | 62 | 66 | 0.0855 | 1.0000 |
| hydra | published | stack:default+alt+nb | single:ridge_hydra | 142 | 0.4206 | 70 | 66 | 0.0726 | 1.0000 |
| hydra | published | stack:default+alt+nb | avg:default+alt | 142 | -0.4257 | 54 | 79 | 0.0060 | 0.2107 |
| hydra | published | wavg:default+alt | single:ridge_hydra | 142 | 0.9455 | 84 | 49 | 0.0000 | 0.0000 |
| hydra | published | wavg:default+alt | avg:default+alt | 142 | 0.0992 | 68 | 39 | 0.0056 | 0.2059 |
| hydra | raw | avg:default+alt | single:ridge_hydra | 142 | 0.7105 | 82 | 54 | 0.0009 | 0.0401 |
| hydra | raw | avg:default+alt+nb | single:ridge_hydra | 142 | 0.0044 | 51 | 86 | 0.0217 | 0.6508 |
| hydra | raw | avg:default+alt+nb | avg:default+alt | 142 | -0.7061 | 25 | 105 | 0.0000 | 0.0000 |
| hydra | raw | stack:default+alt | single:ridge_hydra | 142 | 0.2891 | 74 | 63 | 0.1057 | 1.0000 |
| hydra | raw | stack:default+alt | avg:default+alt | 142 | -0.4214 | 57 | 69 | 0.0287 | 0.8322 |
| hydra | raw | stack:default+alt+nb | single:ridge_hydra | 142 | 0.2466 | 67 | 65 | 0.4708 | 1.0000 |
| hydra | raw | stack:default+alt+nb | avg:default+alt | 142 | -0.4639 | 53 | 75 | 0.0036 | 0.1422 |
| hydra | raw | wavg:default+alt | single:ridge_hydra | 142 | 0.8207 | 85 | 48 | 0.0000 | 0.0006 |
| hydra | raw | wavg:default+alt | avg:default+alt | 142 | 0.1102 | 70 | 41 | 0.0007 | 0.0325 |
| hydra | raw+hilbert | avg:blocks | single:ridge_hydra | 142 | -0.0062 | 78 | 59 | 0.3434 | 1.0000 |
| hydra | raw+hilbert | avg:blocks | avg:default+alt | 142 | -0.5946 | 65 | 72 | 0.0179 | 0.5549 |
| hydra | raw+hilbert | avg:default+alt | single:ridge_hydra | 142 | 0.5884 | 72 | 59 | 0.0167 | 0.5337 |
| hydra | raw+hilbert | avg:default+alt+blocks | single:ridge_hydra | 142 | 0.6184 | 99 | 30 | 0.0000 | 0.0000 |
| hydra | raw+hilbert | avg:default+alt+blocks | avg:default+alt | 142 | 0.0300 | 80 | 49 | 0.0447 | 1.0000 |
| hydra | raw+hilbert | avg:default+alt+nb | single:ridge_hydra | 142 | -0.1857 | 48 | 89 | 0.0057 | 0.2059 |
| hydra | raw+hilbert | avg:default+alt+nb | avg:default+alt | 142 | -0.7741 | 23 | 111 | 0.0000 | 0.0000 |
| hydra | raw+hilbert | stack:default+alt | single:ridge_hydra | 142 | 0.1582 | 71 | 67 | 0.2817 | 1.0000 |
| hydra | raw+hilbert | stack:default+alt | avg:default+alt | 142 | -0.4303 | 61 | 61 | 0.3604 | 1.0000 |
| hydra | raw+hilbert | stack:default+alt+nb | single:ridge_hydra | 142 | 0.0743 | 63 | 71 | 0.7182 | 1.0000 |
| hydra | raw+hilbert | stack:default+alt+nb | avg:default+alt | 142 | -0.5141 | 51 | 81 | 0.0038 | 0.1447 |
| hydra | raw+hilbert | wavg:blocks | single:ridge_hydra | 142 | 0.0550 | 80 | 55 | 0.1094 | 1.0000 |
| hydra | raw+hilbert | wavg:blocks | avg:default+alt | 142 | -0.5335 | 67 | 71 | 0.0420 | 1.0000 |
| hydra | raw+hilbert | wavg:default+alt | single:ridge_hydra | 142 | 0.6987 | 80 | 56 | 0.0002 | 0.0112 |
| hydra | raw+hilbert | wavg:default+alt | avg:default+alt | 142 | 0.1103 | 80 | 32 | 0.0000 | 0.0001 |
| kgmtp | all | avg:blocks | single:ridge | 142 | 0.2497 | 78 | 56 | 0.0415 | 1.0000 |
| kgmtp | all | avg:blocks | avg:default+alt | 142 | -0.1783 | 63 | 71 | 0.4298 | 1.0000 |
| kgmtp | all | avg:default+alt | single:ridge | 142 | 0.4280 | 76 | 55 | 0.0010 | 0.0506 |
| kgmtp | all | avg:default+alt+blocks | single:ridge | 142 | 0.5944 | 102 | 32 | 0.0000 | 0.0000 |
| kgmtp | all | avg:default+alt+blocks | avg:default+alt | 142 | 0.1663 | 76 | 57 | 0.0533 | 1.0000 |
| kgmtp | all | avg:default+alt+nb | single:ridge | 62 | 0.1763 | 26 | 34 | 0.8424 | 1.0000 |
| kgmtp | all | avg:default+alt+nb | avg:default+alt | 62 | -0.4774 | 5 | 52 | 0.0000 | 0.0000 |
| kgmtp | all | stack:default+alt | single:ridge | 62 | 0.4953 | 37 | 23 | 0.0049 | 0.2264 |
| kgmtp | all | stack:default+alt | avg:default+alt | 62 | -0.1584 | 27 | 29 | 0.3440 | 1.0000 |
| kgmtp | all | stack:default+alt+nb | single:ridge | 62 | 0.4890 | 33 | 23 | 0.0057 | 0.2559 |
| kgmtp | all | stack:default+alt+nb | avg:default+alt | 62 | -0.1647 | 26 | 30 | 0.2638 | 1.0000 |
| kgmtp | all | wavg:blocks | single:ridge | 62 | 0.4316 | 40 | 18 | 0.0022 | 0.1055 |
| kgmtp | all | wavg:blocks | avg:default+alt | 62 | -0.2221 | 27 | 32 | 0.3416 | 1.0000 |
| kgmtp | all | wavg:default+alt | single:ridge | 62 | 0.7341 | 38 | 20 | 0.0003 | 0.0155 |
| kgmtp | all | wavg:default+alt | avg:default+alt | 62 | 0.0804 | 29 | 19 | 0.0936 | 1.0000 |
| kgmtp | published | avg:default+alt | single:ridge | 142 | 0.3558 | 77 | 54 | 0.0134 | 0.5780 |
| kgmtp | published | avg:default+alt+nb | single:ridge | 62 | 0.0031 | 23 | 33 | 0.3696 | 1.0000 |
| kgmtp | published | avg:default+alt+nb | avg:default+alt | 62 | -0.4934 | 6 | 49 | 0.0000 | 0.0000 |
| kgmtp | published | stack:default+alt | single:ridge | 62 | 0.4178 | 34 | 24 | 0.0878 | 1.0000 |
| kgmtp | published | stack:default+alt | avg:default+alt | 62 | -0.0787 | 31 | 23 | 0.4909 | 1.0000 |
| kgmtp | published | stack:default+alt+nb | single:ridge | 62 | 0.3946 | 33 | 26 | 0.1816 | 1.0000 |
| kgmtp | published | stack:default+alt+nb | avg:default+alt | 62 | -0.1019 | 28 | 25 | 0.8629 | 1.0000 |
| kgmtp | published | wavg:default+alt | single:ridge | 62 | 0.5834 | 35 | 21 | 0.0126 | 0.5525 |
| kgmtp | published | wavg:default+alt | avg:default+alt | 62 | 0.0870 | 27 | 18 | 0.0495 | 1.0000 |
| kgmtp | raw | avg:default+alt | single:ridge | 142 | 0.3901 | 79 | 54 | 0.0046 | 0.2174 |
| kgmtp | raw | avg:default+alt+nb | single:ridge | 62 | 0.1872 | 30 | 31 | 0.9456 | 1.0000 |
| kgmtp | raw | avg:default+alt+nb | avg:default+alt | 62 | -0.4152 | 11 | 47 | 0.0000 | 0.0002 |
| kgmtp | raw | stack:default+alt | single:ridge | 62 | 0.5526 | 42 | 18 | 0.0009 | 0.0427 |
| kgmtp | raw | stack:default+alt | avg:default+alt | 62 | -0.0498 | 32 | 25 | 0.5863 | 1.0000 |
| kgmtp | raw | stack:default+alt+nb | single:ridge | 62 | 0.4706 | 38 | 21 | 0.0292 | 1.0000 |
| kgmtp | raw | stack:default+alt+nb | avg:default+alt | 62 | -0.1318 | 26 | 31 | 0.5592 | 1.0000 |
| kgmtp | raw | wavg:default+alt | single:ridge | 62 | 0.7156 | 41 | 18 | 0.0004 | 0.0208 |
| kgmtp | raw | wavg:default+alt | avg:default+alt | 62 | 0.1132 | 37 | 11 | 0.0000 | 0.0017 |
| kgmtp | raw+diff1+hilbert | avg:blocks | single:ridge | 142 | 0.1597 | 71 | 50 | 0.0215 | 0.8806 |
| kgmtp | raw+diff1+hilbert | avg:blocks | avg:default+alt | 142 | -0.1134 | 69 | 63 | 0.7591 | 1.0000 |
| kgmtp | raw+diff1+hilbert | avg:default+alt | single:ridge | 142 | 0.2731 | 73 | 60 | 0.1714 | 1.0000 |
| kgmtp | raw+diff1+hilbert | avg:default+alt+blocks | single:ridge | 142 | 0.4657 | 98 | 30 | 0.0000 | 0.0000 |
| kgmtp | raw+diff1+hilbert | avg:default+alt+blocks | avg:default+alt | 142 | 0.1925 | 85 | 39 | 0.0005 | 0.0252 |
| kgmtp | raw+diff1+hilbert | avg:default+alt+nb | single:ridge | 62 | -0.0662 | 21 | 37 | 0.2126 | 1.0000 |
| kgmtp | raw+diff1+hilbert | avg:default+alt+nb | avg:default+alt | 62 | -0.4755 | 8 | 48 | 0.0000 | 0.0002 |
| kgmtp | raw+diff1+hilbert | stack:default+alt | single:ridge | 62 | 0.3462 | 36 | 22 | 0.0822 | 1.0000 |
| kgmtp | raw+diff1+hilbert | stack:default+alt | avg:default+alt | 62 | -0.0631 | 28 | 26 | 0.6857 | 1.0000 |
| kgmtp | raw+diff1+hilbert | stack:default+alt+nb | single:ridge | 62 | 0.3105 | 30 | 28 | 0.2977 | 1.0000 |
| kgmtp | raw+diff1+hilbert | stack:default+alt+nb | avg:default+alt | 62 | -0.0988 | 25 | 29 | 0.6700 | 1.0000 |
| kgmtp | raw+diff1+hilbert | wavg:blocks | single:ridge | 62 | 0.2022 | 28 | 28 | 0.3079 | 1.0000 |
| kgmtp | raw+diff1+hilbert | wavg:blocks | avg:default+alt | 62 | -0.2071 | 26 | 32 | 0.4457 | 1.0000 |
| kgmtp | raw+diff1+hilbert | wavg:default+alt | single:ridge | 62 | 0.4981 | 34 | 21 | 0.0504 | 1.0000 |
| kgmtp | raw+diff1+hilbert | wavg:default+alt | avg:default+alt | 62 | 0.0887 | 36 | 15 | 0.0146 | 0.6138 |
| kgmtp | raw+hilbert | avg:blocks | single:ridge | 142 | 0.0861 | 71 | 55 | 0.0344 | 1.0000 |
| kgmtp | raw+hilbert | avg:blocks | avg:default+alt | 142 | -0.1848 | 65 | 68 | 0.2634 | 1.0000 |
| kgmtp | raw+hilbert | avg:default+alt | single:ridge | 142 | 0.2709 | 71 | 62 | 0.0757 | 1.0000 |
| kgmtp | raw+hilbert | avg:default+alt+blocks | single:ridge | 142 | 0.4652 | 99 | 27 | 0.0000 | 0.0000 |
| kgmtp | raw+hilbert | avg:default+alt+blocks | avg:default+alt | 142 | 0.1943 | 85 | 44 | 0.0004 | 0.0190 |
| kgmtp | raw+hilbert | avg:default+alt+nb | single:ridge | 62 | -0.1068 | 24 | 34 | 0.1792 | 1.0000 |
| kgmtp | raw+hilbert | avg:default+alt+nb | avg:default+alt | 62 | -0.4938 | 8 | 50 | 0.0000 | 0.0000 |
| kgmtp | raw+hilbert | stack:default+alt | single:ridge | 62 | 0.2340 | 32 | 25 | 0.3821 | 1.0000 |
| kgmtp | raw+hilbert | stack:default+alt | avg:default+alt | 62 | -0.1531 | 31 | 26 | 0.9588 | 1.0000 |
| kgmtp | raw+hilbert | stack:default+alt+nb | single:ridge | 62 | 0.2052 | 31 | 27 | 0.6012 | 1.0000 |
| kgmtp | raw+hilbert | stack:default+alt+nb | avg:default+alt | 62 | -0.1819 | 26 | 30 | 0.6188 | 1.0000 |
| kgmtp | raw+hilbert | wavg:blocks | single:ridge | 62 | 0.1489 | 30 | 24 | 0.0353 | 1.0000 |
| kgmtp | raw+hilbert | wavg:blocks | avg:default+alt | 62 | -0.2381 | 27 | 32 | 0.4369 | 1.0000 |
| kgmtp | raw+hilbert | wavg:default+alt | single:ridge | 62 | 0.4422 | 32 | 25 | 0.0540 | 1.0000 |
| kgmtp | raw+hilbert | wavg:default+alt | avg:default+alt | 62 | 0.0552 | 29 | 18 | 0.3490 | 1.0000 |
| quant | all | avg:blocks | single:extratrees | 142 | -1.1213 | 35 | 106 | 0.0000 | 0.0000 |
| quant | all | avg:blocks | avg:default+alt | 142 | -1.3156 | 36 | 104 | 0.0000 | 0.0000 |
| quant | all | avg:default+alt | single:extratrees | 142 | 0.1943 | 76 | 59 | 0.0957 | 1.0000 |
| quant | all | avg:default+alt+blocks | single:extratrees | 142 | -0.1064 | 61 | 74 | 0.4253 | 1.0000 |
| quant | all | avg:default+alt+blocks | avg:default+alt | 142 | -0.3007 | 59 | 81 | 0.0061 | 0.2743 |
| quant | all | avg:default+alt+nb | single:extratrees | 61 | -0.6046 | 22 | 37 | 0.0092 | 0.3962 |
| quant | all | avg:default+alt+nb | avg:default+alt | 61 | -0.7828 | 13 | 44 | 0.0000 | 0.0003 |
| quant | all | stack:default+alt | single:extratrees | 61 | 0.0672 | 36 | 24 | 0.2108 | 1.0000 |
| quant | all | stack:default+alt | avg:default+alt | 61 | -0.1110 | 33 | 27 | 0.7238 | 1.0000 |
| quant | all | stack:default+alt+nb | single:extratrees | 61 | 0.0670 | 33 | 24 | 0.4869 | 1.0000 |
| quant | all | stack:default+alt+nb | avg:default+alt | 61 | -0.1112 | 37 | 23 | 0.9706 | 1.0000 |
| quant | all | wavg:blocks | single:extratrees | 61 | -0.8302 | 17 | 44 | 0.0003 | 0.0146 |
| quant | all | wavg:blocks | avg:default+alt | 61 | -1.0084 | 15 | 46 | 0.0002 | 0.0084 |
| quant | all | wavg:default+alt | single:extratrees | 61 | 0.3213 | 36 | 21 | 0.0199 | 0.7568 |
| quant | all | wavg:default+alt | avg:default+alt | 61 | 0.1431 | 39 | 14 | 0.0082 | 0.3620 |
| quant | default+hilbert@native | avg:blocks | single:extratrees | 142 | -0.5140 | 45 | 91 | 0.0000 | 0.0007 |
| quant | default+hilbert@native | avg:blocks | avg:default+alt | 142 | -0.6557 | 42 | 96 | 0.0000 | 0.0002 |
| quant | default+hilbert@native | avg:default+alt | single:extratrees | 142 | 0.1417 | 69 | 67 | 0.4336 | 1.0000 |
| quant | default+hilbert@native | avg:default+alt+blocks | single:extratrees | 142 | 0.2993 | 81 | 56 | 0.0097 | 0.4094 |
| quant | default+hilbert@native | avg:default+alt+blocks | avg:default+alt | 142 | 0.1576 | 72 | 64 | 0.4549 | 1.0000 |
| quant | default+hilbert@native | avg:default+alt+nb | single:extratrees | 61 | -1.0117 | 15 | 43 | 0.0001 | 0.0043 |
| quant | default+hilbert@native | avg:default+alt+nb | avg:default+alt | 61 | -1.0514 | 14 | 46 | 0.0000 | 0.0001 |
| quant | default+hilbert@native | stack:default+alt | single:extratrees | 61 | -0.0855 | 30 | 27 | 0.8147 | 1.0000 |
| quant | default+hilbert@native | stack:default+alt | avg:default+alt | 61 | -0.1252 | 34 | 24 | 0.2632 | 1.0000 |
| quant | default+hilbert@native | stack:default+alt+nb | single:extratrees | 61 | -0.2124 | 27 | 30 | 0.5173 | 1.0000 |
| quant | default+hilbert@native | stack:default+alt+nb | avg:default+alt | 61 | -0.2521 | 28 | 30 | 0.5905 | 1.0000 |
| quant | default+hilbert@native | wavg:blocks | single:extratrees | 61 | -0.2941 | 20 | 40 | 0.0154 | 0.6020 |
| quant | default+hilbert@native | wavg:blocks | avg:default+alt | 61 | -0.3338 | 24 | 35 | 0.0401 | 1.0000 |
| quant | default+hilbert@native | wavg:default+alt | single:extratrees | 61 | 0.1936 | 33 | 26 | 0.1816 | 1.0000 |
| quant | default+hilbert@native | wavg:default+alt | avg:default+alt | 61 | 0.1539 | 38 | 19 | 0.0109 | 0.4462 |
| quant | published | avg:default+alt | single:extratrees | 142 | 0.0249 | 64 | 72 | 0.9334 | 1.0000 |
| quant | published | avg:default+alt+nb | single:extratrees | 61 | -1.2092 | 12 | 48 | 0.0000 | 0.0001 |
| quant | published | avg:default+alt+nb | avg:default+alt | 61 | -1.0864 | 11 | 49 | 0.0000 | 0.0001 |
| quant | published | stack:default+alt | single:extratrees | 61 | -0.1965 | 27 | 31 | 0.6844 | 1.0000 |
| quant | published | stack:default+alt | avg:default+alt | 61 | -0.0737 | 34 | 24 | 0.2567 | 1.0000 |
| quant | published | stack:default+alt+nb | single:extratrees | 61 | -0.2912 | 23 | 35 | 0.3312 | 1.0000 |
| quant | published | stack:default+alt+nb | avg:default+alt | 61 | -0.1683 | 32 | 27 | 0.8209 | 1.0000 |
| quant | published | wavg:default+alt | single:extratrees | 61 | 0.0218 | 27 | 30 | 0.9398 | 1.0000 |
| quant | published | wavg:default+alt | avg:default+alt | 61 | 0.1447 | 32 | 19 | 0.0304 | 1.0000 |
| quant | raw | avg:default+alt | single:extratrees | 142 | 0.3668 | 73 | 64 | 0.1977 | 1.0000 |
| quant | raw | avg:default+alt+nb | single:extratrees | 61 | -0.9133 | 19 | 42 | 0.0002 | 0.0101 |
| quant | raw | avg:default+alt+nb | avg:default+alt | 61 | -1.0836 | 10 | 48 | 0.0000 | 0.0000 |
| quant | raw | stack:default+alt | single:extratrees | 61 | 0.0590 | 33 | 26 | 0.2330 | 1.0000 |
| quant | raw | stack:default+alt | avg:default+alt | 61 | -0.1112 | 31 | 27 | 0.6816 | 1.0000 |
| quant | raw | stack:default+alt+nb | single:extratrees | 61 | -0.0579 | 30 | 29 | 0.6947 | 1.0000 |
| quant | raw | stack:default+alt+nb | avg:default+alt | 61 | -0.2282 | 28 | 30 | 0.4411 | 1.0000 |
| quant | raw | wavg:default+alt | single:extratrees | 61 | 0.3172 | 34 | 24 | 0.0563 | 1.0000 |
| quant | raw | wavg:default+alt | avg:default+alt | 61 | 0.1470 | 35 | 21 | 0.0037 | 0.1695 |
| quant | raw+hilbert | avg:blocks | single:extratrees | 142 | -0.0665 | 58 | 77 | 0.0607 | 1.0000 |
| quant | raw+hilbert | avg:blocks | avg:default+alt | 142 | -0.4228 | 52 | 84 | 0.0218 | 0.8066 |
| quant | raw+hilbert | avg:default+alt | single:extratrees | 142 | 0.3563 | 74 | 61 | 0.1743 | 1.0000 |
| quant | raw+hilbert | avg:default+alt+blocks | single:extratrees | 142 | 0.5355 | 101 | 32 | 0.0000 | 0.0000 |
| quant | raw+hilbert | avg:default+alt+blocks | avg:default+alt | 142 | 0.1792 | 81 | 54 | 0.0146 | 0.5838 |
| quant | raw+hilbert | avg:default+alt+nb | single:extratrees | 61 | -0.7747 | 19 | 39 | 0.0015 | 0.0715 |
| quant | raw+hilbert | avg:default+alt+nb | avg:default+alt | 61 | -0.7722 | 16 | 44 | 0.0000 | 0.0013 |
| quant | raw+hilbert | stack:default+alt | single:extratrees | 61 | -0.0205 | 28 | 29 | 0.6279 | 1.0000 |
| quant | raw+hilbert | stack:default+alt | avg:default+alt | 61 | -0.0179 | 31 | 25 | 0.3440 | 1.0000 |
| quant | raw+hilbert | stack:default+alt+nb | single:extratrees | 61 | -0.1003 | 28 | 29 | 0.7597 | 1.0000 |
| quant | raw+hilbert | stack:default+alt+nb | avg:default+alt | 61 | -0.0977 | 26 | 31 | 0.8147 | 1.0000 |
| quant | raw+hilbert | wavg:blocks | single:extratrees | 61 | -0.0341 | 28 | 32 | 0.5315 | 1.0000 |
| quant | raw+hilbert | wavg:blocks | avg:default+alt | 61 | -0.0316 | 28 | 32 | 0.8771 | 1.0000 |
| quant | raw+hilbert | wavg:default+alt | single:extratrees | 61 | 0.1320 | 34 | 23 | 0.2428 | 1.0000 |
| quant | raw+hilbert | wavg:default+alt | avg:default+alt | 61 | 0.1346 | 38 | 14 | 0.0015 | 0.0711 |
| rdst | all | avg:blocks | single:ridge_rdst | 142 | 7.3312 | 97 | 43 | 0.0000 | 0.0000 |
| rdst | all | avg:blocks | avg:default+alt | 142 | -0.3724 | 63 | 75 | 0.3653 | 1.0000 |
| rdst | all | avg:default+alt | single:ridge_rdst | 142 | 7.7036 | 115 | 26 | 0.0000 | 0.0000 |
| rdst | all | avg:default+alt+blocks | single:ridge_rdst | 142 | 7.9189 | 113 | 26 | 0.0000 | 0.0000 |
| rdst | all | avg:default+alt+blocks | avg:default+alt | 142 | 0.2153 | 84 | 54 | 0.0284 | 0.7679 |
| rdst | all | avg:default+alt+nb | single:ridge_rdst | 142 | 6.9514 | 88 | 52 | 0.0000 | 0.0000 |
| rdst | all | avg:default+alt+nb | avg:default+alt | 142 | -0.7522 | 22 | 116 | 0.0000 | 0.0000 |
| rdst | all | stack:default+alt | single:ridge_rdst | 142 | 7.2194 | 109 | 30 | 0.0000 | 0.0000 |
| rdst | all | stack:default+alt | avg:default+alt | 142 | -0.4842 | 74 | 50 | 0.5297 | 1.0000 |
| rdst | all | stack:default+alt+nb | single:ridge_rdst | 142 | 7.1332 | 100 | 39 | 0.0000 | 0.0000 |
| rdst | all | stack:default+alt+nb | avg:default+alt | 142 | -0.5705 | 64 | 69 | 0.2089 | 1.0000 |
| rdst | all | wavg:blocks | single:ridge_rdst | 142 | 7.6638 | 100 | 38 | 0.0000 | 0.0000 |
| rdst | all | wavg:blocks | avg:default+alt | 142 | -0.0399 | 71 | 66 | 0.7685 | 1.0000 |
| rdst | all | wavg:default+alt | single:ridge_rdst | 142 | 7.7465 | 119 | 22 | 0.0000 | 0.0000 |
| rdst | all | wavg:default+alt | avg:default+alt | 142 | 0.0429 | 75 | 42 | 0.0001 | 0.0036 |
| rdst | published | avg:default+alt | single:ridge_rdst | 142 | 0.9997 | 86 | 49 | 0.0000 | 0.0001 |
| rdst | published | avg:default+alt+nb | single:ridge_rdst | 142 | 0.2922 | 66 | 71 | 0.8864 | 1.0000 |
| rdst | published | avg:default+alt+nb | avg:default+alt | 142 | -0.7075 | 17 | 117 | 0.0000 | 0.0000 |
| rdst | published | stack:default+alt | single:ridge_rdst | 142 | 0.3506 | 77 | 59 | 0.0069 | 0.2060 |
| rdst | published | stack:default+alt | avg:default+alt | 142 | -0.6491 | 57 | 70 | 0.0676 | 1.0000 |
| rdst | published | stack:default+alt+nb | single:ridge_rdst | 142 | 0.3044 | 76 | 61 | 0.0515 | 1.0000 |
| rdst | published | stack:default+alt+nb | avg:default+alt | 142 | -0.6953 | 55 | 78 | 0.0037 | 0.1234 |
| rdst | published | wavg:default+alt | single:ridge_rdst | 142 | 1.0245 | 89 | 48 | 0.0000 | 0.0000 |
| rdst | published | wavg:default+alt | avg:default+alt | 142 | 0.0248 | 73 | 37 | 0.0022 | 0.0779 |
| rdst | raw | avg:default+alt | single:ridge_rdst | 142 | 0.9997 | 86 | 49 | 0.0000 | 0.0001 |
| rdst | raw | avg:default+alt+nb | single:ridge_rdst | 142 | 0.2922 | 66 | 71 | 0.8864 | 1.0000 |
| rdst | raw | avg:default+alt+nb | avg:default+alt | 142 | -0.7075 | 17 | 117 | 0.0000 | 0.0000 |
| rdst | raw | stack:default+alt | single:ridge_rdst | 142 | 0.3506 | 77 | 59 | 0.0069 | 0.2060 |
| rdst | raw | stack:default+alt | avg:default+alt | 142 | -0.6491 | 57 | 70 | 0.0676 | 1.0000 |
| rdst | raw | stack:default+alt+nb | single:ridge_rdst | 142 | 0.3044 | 76 | 61 | 0.0515 | 1.0000 |
| rdst | raw | stack:default+alt+nb | avg:default+alt | 142 | -0.6953 | 55 | 78 | 0.0037 | 0.1234 |
| rdst | raw | wavg:default+alt | single:ridge_rdst | 142 | 1.0245 | 89 | 48 | 0.0000 | 0.0000 |
| rdst | raw | wavg:default+alt | avg:default+alt | 142 | 0.0248 | 73 | 37 | 0.0022 | 0.0779 |
| rdst | raw+diff1+hilbert | avg:blocks | single:ridge_rdst | 142 | 0.2827 | 66 | 65 | 0.4395 | 1.0000 |
| rdst | raw+diff1+hilbert | avg:blocks | avg:default+alt | 142 | -0.5402 | 61 | 73 | 0.0296 | 0.7698 |
| rdst | raw+diff1+hilbert | avg:default+alt | single:ridge_rdst | 142 | 0.8229 | 82 | 54 | 0.0012 | 0.0474 |
| rdst | raw+diff1+hilbert | avg:default+alt+blocks | single:ridge_rdst | 142 | 0.8240 | 101 | 29 | 0.0000 | 0.0000 |
| rdst | raw+diff1+hilbert | avg:default+alt+blocks | avg:default+alt | 142 | 0.0011 | 78 | 54 | 0.0941 | 1.0000 |
| rdst | raw+diff1+hilbert | avg:default+alt+nb | single:ridge_rdst | 142 | 0.0567 | 51 | 84 | 0.0102 | 0.2860 |
| rdst | raw+diff1+hilbert | avg:default+alt+nb | avg:default+alt | 142 | -0.7662 | 18 | 115 | 0.0000 | 0.0000 |
| rdst | raw+diff1+hilbert | stack:default+alt | single:ridge_rdst | 142 | 0.2406 | 68 | 67 | 0.2878 | 1.0000 |
| rdst | raw+diff1+hilbert | stack:default+alt | avg:default+alt | 142 | -0.5823 | 65 | 63 | 0.2637 | 1.0000 |
| rdst | raw+diff1+hilbert | stack:default+alt+nb | single:ridge_rdst | 142 | 0.1760 | 67 | 67 | 0.7240 | 1.0000 |
| rdst | raw+diff1+hilbert | stack:default+alt+nb | avg:default+alt | 142 | -0.6469 | 52 | 79 | 0.0054 | 0.1675 |
| rdst | raw+diff1+hilbert | wavg:blocks | single:ridge_rdst | 142 | 0.4226 | 68 | 64 | 0.1086 | 1.0000 |
| rdst | raw+diff1+hilbert | wavg:blocks | avg:default+alt | 142 | -0.4004 | 61 | 73 | 0.0758 | 1.0000 |
| rdst | raw+diff1+hilbert | wavg:default+alt | single:ridge_rdst | 142 | 0.8543 | 82 | 52 | 0.0000 | 0.0019 |
| rdst | raw+diff1+hilbert | wavg:default+alt | avg:default+alt | 142 | 0.0314 | 68 | 38 | 0.0010 | 0.0394 |
| rdst | raw+hilbert | avg:blocks | single:ridge_rdst | 142 | 0.2030 | 59 | 68 | 0.7002 | 1.0000 |
| rdst | raw+hilbert | avg:blocks | avg:default+alt | 142 | -0.6535 | 51 | 84 | 0.0003 | 0.0126 |
| rdst | raw+hilbert | avg:default+alt | single:ridge_rdst | 142 | 0.8565 | 81 | 52 | 0.0004 | 0.0147 |
| rdst | raw+hilbert | avg:default+alt+blocks | single:ridge_rdst | 142 | 0.8195 | 99 | 32 | 0.0000 | 0.0000 |
| rdst | raw+hilbert | avg:default+alt+blocks | avg:default+alt | 142 | -0.0370 | 71 | 61 | 0.4949 | 1.0000 |
| rdst | raw+hilbert | avg:default+alt+nb | single:ridge_rdst | 142 | 0.0821 | 51 | 83 | 0.0485 | 1.0000 |
| rdst | raw+hilbert | avg:default+alt+nb | avg:default+alt | 142 | -0.7744 | 14 | 120 | 0.0000 | 0.0000 |
| rdst | raw+hilbert | stack:default+alt | single:ridge_rdst | 142 | 0.1475 | 67 | 66 | 0.3542 | 1.0000 |
| rdst | raw+hilbert | stack:default+alt | avg:default+alt | 142 | -0.7090 | 58 | 68 | 0.0595 | 1.0000 |
| rdst | raw+hilbert | stack:default+alt+nb | single:ridge_rdst | 142 | 0.0518 | 63 | 70 | 0.8760 | 1.0000 |
| rdst | raw+hilbert | stack:default+alt+nb | avg:default+alt | 142 | -0.8047 | 58 | 74 | 0.0022 | 0.0775 |
| rdst | raw+hilbert | wavg:blocks | single:ridge_rdst | 142 | 0.2999 | 66 | 64 | 0.5786 | 1.0000 |
| rdst | raw+hilbert | wavg:blocks | avg:default+alt | 142 | -0.5567 | 54 | 80 | 0.0013 | 0.0476 |
| rdst | raw+hilbert | wavg:default+alt | single:ridge_rdst | 142 | 0.8644 | 85 | 48 | 0.0000 | 0.0005 |
| rdst | raw+hilbert | wavg:default+alt | avg:default+alt | 142 | 0.0079 | 65 | 40 | 0.0459 | 1.0000 |
| weasel2 | all | avg:blocks | single:ridge_weasel | 142 | 0.0829 | 65 | 74 | 0.6362 | 1.0000 |
| weasel2 | all | avg:blocks | avg:default+alt | 142 | -0.3093 | 66 | 74 | 0.0523 | 1.0000 |
| weasel2 | all | avg:default+alt | single:ridge_weasel | 142 | 0.3922 | 72 | 65 | 0.0481 | 1.0000 |
| weasel2 | all | avg:default+alt+blocks | single:ridge_weasel | 142 | 0.6379 | 84 | 52 | 0.0003 | 0.0141 |
| weasel2 | all | avg:default+alt+blocks | avg:default+alt | 142 | 0.2456 | 82 | 58 | 0.0134 | 0.4969 |
| weasel2 | all | avg:default+alt+nb | single:ridge_weasel | 142 | -0.7167 | 41 | 97 | 0.0000 | 0.0001 |
| weasel2 | all | avg:default+alt+nb | avg:default+alt | 142 | -1.1089 | 22 | 114 | 0.0000 | 0.0000 |
| weasel2 | all | stack:default+alt | single:ridge_weasel | 142 | 0.0086 | 80 | 56 | 0.1017 | 1.0000 |
| weasel2 | all | stack:default+alt | avg:default+alt | 142 | -0.3836 | 66 | 65 | 0.3992 | 1.0000 |
| weasel2 | all | stack:default+alt+nb | single:ridge_weasel | 142 | -0.2958 | 67 | 71 | 0.2779 | 1.0000 |
| weasel2 | all | stack:default+alt+nb | avg:default+alt | 142 | -0.6880 | 44 | 93 | 0.0000 | 0.0007 |
| weasel2 | all | wavg:blocks | single:ridge_weasel | 142 | -0.5281 | 63 | 73 | 0.2447 | 1.0000 |
| weasel2 | all | wavg:blocks | avg:default+alt | 142 | -0.9203 | 60 | 78 | 0.0190 | 0.6825 |
| weasel2 | all | wavg:default+alt | single:ridge_weasel | 142 | 0.4516 | 78 | 54 | 0.0011 | 0.0438 |
| weasel2 | all | wavg:default+alt | avg:default+alt | 142 | 0.0594 | 74 | 42 | 0.0022 | 0.0861 |
| weasel2 | default+hilbert | avg:blocks | single:ridge_weasel | 142 | 0.1911 | 67 | 66 | 0.3879 | 1.0000 |
| weasel2 | default+hilbert | avg:blocks | avg:default+alt | 142 | -0.0006 | 67 | 67 | 0.8182 | 1.0000 |
| weasel2 | default+hilbert | avg:default+alt | single:ridge_weasel | 142 | 0.1918 | 62 | 73 | 0.6991 | 1.0000 |
| weasel2 | default+hilbert | avg:default+alt+blocks | single:ridge_weasel | 142 | 0.5436 | 94 | 37 | 0.0000 | 0.0000 |
| weasel2 | default+hilbert | avg:default+alt+blocks | avg:default+alt | 142 | 0.3519 | 99 | 39 | 0.0000 | 0.0000 |
| weasel2 | default+hilbert | avg:default+alt+nb | single:ridge_weasel | 142 | -0.7394 | 43 | 95 | 0.0000 | 0.0001 |
| weasel2 | default+hilbert | avg:default+alt+nb | avg:default+alt | 142 | -0.9312 | 25 | 114 | 0.0000 | 0.0000 |
| weasel2 | default+hilbert | stack:default+alt | single:ridge_weasel | 142 | -0.1760 | 64 | 71 | 0.5547 | 1.0000 |
| weasel2 | default+hilbert | stack:default+alt | avg:default+alt | 142 | -0.3677 | 73 | 57 | 0.6264 | 1.0000 |
| weasel2 | default+hilbert | stack:default+alt+nb | single:ridge_weasel | 142 | -0.3372 | 55 | 77 | 0.1362 | 1.0000 |
| weasel2 | default+hilbert | stack:default+alt+nb | avg:default+alt | 142 | -0.5290 | 59 | 78 | 0.0352 | 1.0000 |
| weasel2 | default+hilbert | wavg:blocks | single:ridge_weasel | 142 | 0.0170 | 70 | 63 | 0.2634 | 1.0000 |
| weasel2 | default+hilbert | wavg:blocks | avg:default+alt | 142 | -0.1747 | 73 | 64 | 0.5764 | 1.0000 |
| weasel2 | default+hilbert | wavg:default+alt | single:ridge_weasel | 142 | 0.3191 | 71 | 57 | 0.0378 | 1.0000 |
| weasel2 | default+hilbert | wavg:default+alt | avg:default+alt | 142 | 0.1273 | 84 | 34 | 0.0000 | 0.0003 |
| weasel2 | published | avg:default+alt | single:ridge_weasel | 142 | 0.1395 | 63 | 71 | 0.8791 | 1.0000 |
| weasel2 | published | avg:default+alt+nb | single:ridge_weasel | 142 | -0.8565 | 44 | 92 | 0.0000 | 0.0000 |
| weasel2 | published | avg:default+alt+nb | avg:default+alt | 142 | -0.9959 | 25 | 111 | 0.0000 | 0.0000 |
| weasel2 | published | stack:default+alt | single:ridge_weasel | 142 | -0.3165 | 62 | 73 | 0.2365 | 1.0000 |
| weasel2 | published | stack:default+alt | avg:default+alt | 142 | -0.4560 | 70 | 55 | 0.8121 | 1.0000 |
| weasel2 | published | stack:default+alt+nb | single:ridge_weasel | 142 | -0.3572 | 61 | 77 | 0.0532 | 1.0000 |
| weasel2 | published | stack:default+alt+nb | avg:default+alt | 142 | -0.4967 | 60 | 71 | 0.0781 | 1.0000 |
| weasel2 | published | wavg:default+alt | single:ridge_weasel | 142 | 0.2695 | 70 | 63 | 0.0806 | 1.0000 |
| weasel2 | published | wavg:default+alt | avg:default+alt | 142 | 0.1300 | 83 | 36 | 0.0000 | 0.0007 |
| weasel2 | raw | avg:default+alt | single:ridge_weasel | 142 | 0.3560 | 79 | 61 | 0.0503 | 1.0000 |
| weasel2 | raw | avg:default+alt+nb | single:ridge_weasel | 142 | -0.5628 | 43 | 93 | 0.0000 | 0.0004 |
| weasel2 | raw | avg:default+alt+nb | avg:default+alt | 142 | -0.9188 | 25 | 116 | 0.0000 | 0.0000 |
| weasel2 | raw | stack:default+alt | single:ridge_weasel | 142 | -0.2162 | 75 | 64 | 0.9004 | 1.0000 |
| weasel2 | raw | stack:default+alt | avg:default+alt | 142 | -0.5723 | 68 | 59 | 0.1809 | 1.0000 |
| weasel2 | raw | stack:default+alt+nb | single:ridge_weasel | 142 | -0.3710 | 62 | 75 | 0.0938 | 1.0000 |
| weasel2 | raw | stack:default+alt+nb | avg:default+alt | 142 | -0.7271 | 44 | 91 | 0.0000 | 0.0009 |
| weasel2 | raw | wavg:default+alt | single:ridge_weasel | 142 | 0.4387 | 86 | 49 | 0.0001 | 0.0042 |
| weasel2 | raw | wavg:default+alt | avg:default+alt | 142 | 0.0826 | 85 | 33 | 0.0000 | 0.0004 |
| weasel2 | raw+hilbert | avg:blocks | single:ridge_weasel | 142 | 0.0719 | 71 | 57 | 0.1388 | 1.0000 |
| weasel2 | raw+hilbert | avg:blocks | avg:default+alt | 142 | -0.2834 | 62 | 72 | 0.0705 | 1.0000 |
| weasel2 | raw+hilbert | avg:default+alt | single:ridge_weasel | 142 | 0.3553 | 79 | 58 | 0.0677 | 1.0000 |
| weasel2 | raw+hilbert | avg:default+alt+blocks | single:ridge_weasel | 142 | 0.4755 | 99 | 33 | 0.0000 | 0.0000 |
| weasel2 | raw+hilbert | avg:default+alt+blocks | avg:default+alt | 142 | 0.1202 | 87 | 45 | 0.0007 | 0.0306 |
| weasel2 | raw+hilbert | avg:default+alt+nb | single:ridge_weasel | 142 | -0.6430 | 41 | 96 | 0.0000 | 0.0001 |
| weasel2 | raw+hilbert | avg:default+alt+nb | avg:default+alt | 142 | -0.9982 | 19 | 118 | 0.0000 | 0.0000 |
| weasel2 | raw+hilbert | stack:default+alt | single:ridge_weasel | 142 | -0.1638 | 71 | 66 | 0.9940 | 1.0000 |
| weasel2 | raw+hilbert | stack:default+alt | avg:default+alt | 142 | -0.5191 | 67 | 59 | 0.1841 | 1.0000 |
| weasel2 | raw+hilbert | stack:default+alt+nb | single:ridge_weasel | 142 | -0.3913 | 65 | 70 | 0.1712 | 1.0000 |
| weasel2 | raw+hilbert | stack:default+alt+nb | avg:default+alt | 142 | -0.7466 | 45 | 88 | 0.0000 | 0.0002 |
| weasel2 | raw+hilbert | wavg:blocks | single:ridge_weasel | 142 | 0.1039 | 71 | 58 | 0.1754 | 1.0000 |
| weasel2 | raw+hilbert | wavg:blocks | avg:default+alt | 142 | -0.2514 | 64 | 70 | 0.1508 | 1.0000 |
| weasel2 | raw+hilbert | wavg:default+alt | single:ridge_weasel | 142 | 0.3887 | 83 | 51 | 0.0015 | 0.0602 |
| weasel2 | raw+hilbert | wavg:default+alt | avg:default+alt | 142 | 0.0334 | 75 | 42 | 0.0071 | 0.2716 |
| across: all six | with Hilbert | avg | published | 142 | -0.0623 | 53 | 72 | 0.2036 | 0.2036 |
| across: multirocket+hydra | with Hilbert | avg | published | 142 | 0.1258 | 67 | 62 | 0.0807 | 0.0807 |
