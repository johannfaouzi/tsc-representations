# Why does the Hilbert transform help?

142 datasets, resamples 0-9, default classifiers. Differences in accuracy points; * Holm-corrected p < 0.05; wins/losses over datasets.

## Each representation added to raw, vs raw only

![gains](grid_gains.png)

| algorithm | hilbert | phase45 | allpass_random | hilbert_fir16 | hilbert_fir4 | envelope | phase_cos | inst_freq | diff1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | +0.28* (88/47) | +0.25* (84/49) | -0.60* (46/88) | +0.24* (77/53) | +0.00 (73/61) | +0.16 (81/56) | -0.33* (44/90) | -0.94* (37/97) | -0.18 (66/67) |
| kgmtp | +0.24* (81/50) | +0.14* (80/50) | -0.59* (44/86) | +0.38* (78/49) | +0.28* (89/42) | +0.10* (72/55) | -0.49* (40/91) | -0.58* (41/90) | +0.17* (82/46) |
| multirocket | +0.15* (76/53) | +0.11* (77/50) | -0.85* (29/101) | +0.29* (80/49) | +0.16 (79/52) | -0.01 (73/55) | -0.50* (39/95) | -0.70* (42/89) | +0.03 (78/49) |
| quant | +0.53* (83/52) | +0.33 (71/62) | -0.33* (47/92) | +1.68* (104/32) | +1.84* (98/38) | +0.30 (68/66) | -0.37* (34/98) | +1.27* (80/58) | +1.79* (94/43) |
| rdst | +0.33* (85/50) | +0.23* (82/45) | -0.22 (49/86) | +0.44* (96/38) | +0.31* (84/49) | +0.10 (78/54) | -0.46* (42/90) | -0.46* (52/84) | +0.19 (79/55) |
| weasel2 | +0.53* (101/36) | +0.51* (106/31) | +0.10 (71/68) | +0.93* (109/27) | +0.97* (102/36) | +0.37* (91/44) | -0.26 (62/76) | +0.08 (74/62) | +0.80* (92/43) |

## Contrasts

| algorithm | contrast | n | mean_delta | median_delta | wins | losses | p | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| multirocket | hilbert - allpass_random | 142 | 0.9988 | 0.5231 | 107 | 27 | 0.0000 | 0.0000 |
| multirocket | hilbert - phase45 | 142 | 0.0344 | 0.0000 | 70 | 55 | 0.1233 | 0.3698 |
| multirocket | hilbert - hilbert_fir16 | 142 | -0.1415 | -0.0500 | 53 | 77 | 0.0644 | 0.3218 |
| multirocket | hilbert - hilbert_fir4 | 142 | -0.0106 | -0.0000 | 56 | 69 | 0.5818 | 1.0000 |
| multirocket | envelope - hilbert | 142 | -0.1613 | -0.0142 | 52 | 72 | 0.0840 | 0.3359 |
| multirocket | phase_cos - hilbert | 142 | -0.6485 | -0.2931 | 39 | 96 | 0.0000 | 0.0000 |
| multirocket | inst_freq - hilbert | 142 | -0.8438 | -0.3918 | 39 | 94 | 0.0000 | 0.0000 |
| multirocket | hilbert - diff1 | 142 | 0.1216 | 0.0000 | 61 | 67 | 0.9972 | 1.0000 |
| hydra | hilbert - allpass_random | 142 | 0.8888 | 0.3374 | 105 | 30 | 0.0000 | 0.0000 |
| hydra | hilbert - phase45 | 142 | 0.0386 | 0.0000 | 69 | 65 | 0.4119 | 0.8238 |
| hydra | hilbert - hilbert_fir16 | 142 | 0.0405 | 0.0429 | 74 | 61 | 0.5473 | 0.8238 |
| hydra | hilbert - hilbert_fir4 | 142 | 0.2824 | 0.0000 | 68 | 66 | 0.1720 | 0.5160 |
| hydra | envelope - hilbert | 142 | -0.1217 | -0.0507 | 62 | 73 | 0.0984 | 0.3936 |
| hydra | phase_cos - hilbert | 142 | -0.6141 | -0.4174 | 35 | 95 | 0.0000 | 0.0000 |
| hydra | inst_freq - hilbert | 142 | -1.2271 | -0.7638 | 33 | 105 | 0.0000 | 0.0000 |
| hydra | hilbert - diff1 | 142 | 0.4671 | 0.1422 | 80 | 55 | 0.0100 | 0.0499 |
| kgmtp | hilbert - allpass_random | 142 | 0.8336 | 0.3450 | 100 | 32 | 0.0000 | 0.0000 |
| kgmtp | hilbert - phase45 | 142 | 0.1062 | 0.0000 | 70 | 59 | 0.0522 | 0.2609 |
| kgmtp | hilbert - hilbert_fir16 | 142 | -0.1371 | 0.0000 | 65 | 67 | 0.3265 | 0.9795 |
| kgmtp | hilbert - hilbert_fir4 | 142 | -0.0379 | 0.0000 | 64 | 67 | 0.5090 | 1.0000 |
| kgmtp | envelope - hilbert | 142 | -0.1402 | -0.0451 | 53 | 76 | 0.0811 | 0.3245 |
| kgmtp | phase_cos - hilbert | 142 | -0.7379 | -0.3944 | 25 | 104 | 0.0000 | 0.0000 |
| kgmtp | inst_freq - hilbert | 142 | -0.8220 | -0.4378 | 32 | 99 | 0.0000 | 0.0000 |
| kgmtp | hilbert - diff1 | 142 | 0.0758 | -0.0073 | 61 | 71 | 0.5108 | 1.0000 |
| quant | hilbert - allpass_random | 142 | 0.8573 | 0.4831 | 97 | 40 | 0.0000 | 0.0000 |
| quant | hilbert - phase45 | 142 | 0.1937 | 0.0981 | 81 | 52 | 0.0035 | 0.0106 |
| quant | hilbert - hilbert_fir16 | 142 | -1.1560 | -0.5511 | 34 | 100 | 0.0000 | 0.0000 |
| quant | hilbert - hilbert_fir4 | 142 | -1.3085 | -0.6324 | 38 | 96 | 0.0000 | 0.0000 |
| quant | envelope - hilbert | 142 | -0.2299 | -0.0693 | 59 | 75 | 0.0932 | 0.0932 |
| quant | phase_cos - hilbert | 142 | -0.9007 | -0.5550 | 37 | 101 | 0.0000 | 0.0000 |
| quant | inst_freq - hilbert | 142 | 0.7381 | 0.1257 | 76 | 60 | 0.0375 | 0.0751 |
| quant | hilbert - diff1 | 142 | -1.2598 | -0.6317 | 47 | 91 | 0.0000 | 0.0000 |
| rdst | hilbert - allpass_random | 142 | 0.5508 | 0.2553 | 90 | 45 | 0.0001 | 0.0007 |
| rdst | hilbert - phase45 | 142 | 0.1073 | 0.0528 | 78 | 48 | 0.0025 | 0.0124 |
| rdst | hilbert - hilbert_fir16 | 142 | -0.1043 | -0.0916 | 53 | 82 | 0.0310 | 0.0931 |
| rdst | hilbert - hilbert_fir4 | 142 | 0.0219 | -0.0521 | 59 | 77 | 0.2675 | 0.5350 |
| rdst | envelope - hilbert | 142 | -0.2354 | -0.1216 | 54 | 79 | 0.0049 | 0.0195 |
| rdst | phase_cos - hilbert | 142 | -0.7919 | -0.4234 | 29 | 108 | 0.0000 | 0.0000 |
| rdst | inst_freq - hilbert | 142 | -0.7907 | -0.2318 | 50 | 88 | 0.0000 | 0.0000 |
| rdst | hilbert - diff1 | 142 | 0.1435 | 0.0000 | 64 | 70 | 0.5443 | 0.5443 |
| weasel2 | hilbert - allpass_random | 142 | 0.4251 | 0.2118 | 84 | 55 | 0.0058 | 0.0232 |
| weasel2 | hilbert - phase45 | 142 | 0.0206 | -0.0243 | 60 | 73 | 0.7193 | 0.7193 |
| weasel2 | hilbert - hilbert_fir16 | 142 | -0.4032 | -0.1334 | 47 | 85 | 0.0004 | 0.0025 |
| weasel2 | hilbert - hilbert_fir4 | 142 | -0.4453 | -0.2581 | 45 | 91 | 0.0001 | 0.0005 |
| weasel2 | envelope - hilbert | 142 | -0.1594 | -0.0352 | 63 | 74 | 0.1497 | 0.2994 |
| weasel2 | phase_cos - hilbert | 142 | -0.7894 | -0.4939 | 34 | 103 | 0.0000 | 0.0000 |
| weasel2 | inst_freq - hilbert | 142 | -0.4484 | -0.1255 | 53 | 78 | 0.0011 | 0.0056 |
| weasel2 | hilbert - diff1 | 142 | -0.2710 | -0.2412 | 50 | 82 | 0.0066 | 0.0232 |
| mean of six | hilbert - allpass_random | 142 | 0.7591 | 0.3783 | 106 | 35 | 0.0000 | 0.0000 |
| mean of six | hilbert - phase45 | 142 | 0.0835 | 0.0617 | 89 | 52 | 0.0005 | 0.0020 |
| mean of six | hilbert - hilbert_fir16 | 142 | -0.3170 | -0.1702 | 42 | 99 | 0.0000 | 0.0000 |
| mean of six | hilbert - hilbert_fir4 | 142 | -0.2497 | -0.1494 | 44 | 97 | 0.0008 | 0.0024 |
| mean of six | envelope - hilbert | 142 | -0.1746 | -0.0724 | 57 | 82 | 0.0192 | 0.0346 |
| mean of six | phase_cos - hilbert | 142 | -0.7471 | -0.5378 | 28 | 113 | 0.0000 | 0.0000 |
| mean of six | inst_freq - hilbert | 142 | -0.5657 | -0.3640 | 51 | 90 | 0.0000 | 0.0001 |
| mean of six | hilbert - diff1 | 142 | -0.1205 | -0.1190 | 52 | 89 | 0.0173 | 0.0346 |

## Spearman correlation of each gain with roughness

| algorithm | hilbert | phase45 | allpass_random | hilbert_fir16 | hilbert_fir4 | envelope | phase_cos | inst_freq | diff1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | 0.1400 | 0.2000 | 0.2100 | -0.2600 | -0.2200 | 0.2200 | 0.1700 | -0.0500 | -0.1800 |
| kgmtp | -0.0300 | -0.0600 | 0.1000 | -0.1900 | -0.2300 | 0.0800 | -0.0100 | -0.2800 | -0.2400 |
| multirocket | 0.0600 | 0.0200 | 0.1000 | -0.1600 | -0.2000 | 0.2000 | 0.0400 | -0.1200 | -0.1200 |
| quant | -0.0900 | 0.0200 | 0.1300 | -0.2200 | -0.1900 | -0.0800 | 0.0400 | -0.2000 | -0.1700 |
| rdst | 0.0400 | 0.0200 | 0.1400 | -0.3000 | -0.2500 | 0.1100 | -0.0300 | -0.2200 | -0.2000 |
| weasel2 | -0.1400 | -0.1100 | 0.1400 | -0.3900 | -0.3300 | -0.1100 | -0.0200 | -0.4500 | -0.3200 |
