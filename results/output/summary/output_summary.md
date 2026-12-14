# The output side: classifiers and their combination

142 datasets, 10 resamples; 0 error rows. Differences in accuracy points.

## Every model vs the default classifier

`ensemble`: calibrated average of the default and alternative classifiers (as in PULSAR); `ensemble_all`: of all classifiers.

| algorithm | arm | model | default | n | mean_delta | median_delta | wins | losses | p | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| multirocket | all | extratrees50 | ridge | 142 | -1.0056 | -0.9851 | 37 | 98 | 0.0000 | 0.0000 |
| multirocket | all | gaussiannb | ridge | 62 | -20.3086 | -19.5842 | 0 | 62 | 0.0000 | 0.0000 |
| multirocket | all | ensemble | ridge | 142 | 0.2938 | 0.0288 | 75 | 57 | 0.0728 | 0.7276 |
| multirocket | all | ensemble_all | ridge | 62 | 0.0011 | -0.0355 | 28 | 32 | 0.5910 | 1.0000 |
| multirocket | default+hilbert | extratrees50 | ridge | 142 | -1.2396 | -0.6646 | 36 | 96 | 0.0000 | 0.0000 |
| multirocket | default+hilbert | gaussiannb | ridge | 62 | -22.3453 | -21.3501 | 0 | 62 | 0.0000 | 0.0000 |
| multirocket | default+hilbert | ensemble | ridge | 142 | 0.0937 | 0.0000 | 60 | 70 | 0.9991 | 1.0000 |
| multirocket | default+hilbert | ensemble_all | ridge | 62 | -0.2481 | -0.1466 | 23 | 37 | 0.0877 | 0.7889 |
| multirocket | published | extratrees50 | ridge | 142 | -1.2236 | -0.6805 | 37 | 98 | 0.0000 | 0.0000 |
| multirocket | published | gaussiannb | ridge | 62 | -23.1027 | -22.9890 | 0 | 62 | 0.0000 | 0.0000 |
| multirocket | published | ensemble | ridge | 142 | 0.1331 | 0.0000 | 66 | 67 | 0.7592 | 1.0000 |
| multirocket | published | ensemble_all | ridge | 62 | -0.1311 | -0.0611 | 26 | 34 | 0.2002 | 1.0000 |
| multirocket | raw | extratrees50 | ridge | 142 | -1.1765 | -0.6589 | 37 | 101 | 0.0000 | 0.0000 |
| multirocket | raw | gaussiannb | ridge | 62 | -21.2824 | -19.2400 | 1 | 61 | 0.0000 | 0.0000 |
| multirocket | raw | ensemble | ridge | 142 | 0.1509 | 0.0000 | 70 | 63 | 0.5170 | 1.0000 |
| multirocket | raw | ensemble_all | ridge | 62 | -0.0111 | -0.1128 | 22 | 37 | 0.2544 | 1.0000 |
| multirocket | raw+hilbert | extratrees50 | ridge | 142 | -1.2121 | -0.5356 | 36 | 98 | 0.0000 | 0.0000 |
| multirocket | raw+hilbert | gaussiannb | ridge | 62 | -21.1465 | -18.7997 | 1 | 61 | 0.0000 | 0.0000 |
| multirocket | raw+hilbert | ensemble | ridge | 142 | 0.1397 | 0.0000 | 66 | 69 | 0.6150 | 1.0000 |
| multirocket | raw+hilbert | ensemble_all | ridge | 62 | -0.1071 | -0.1318 | 25 | 34 | 0.2705 | 1.0000 |
| hydra | all | extratrees50 | ridge_hydra | 142 | -1.4467 | -0.8747 | 35 | 101 | 0.0000 | 0.0000 |
| hydra | all | gaussiannb | ridge_hydra | 142 | -21.1618 | -19.8017 | 1 | 141 | 0.0000 | 0.0000 |
| hydra | all | ensemble | ridge_hydra | 142 | 0.4737 | 0.1485 | 78 | 60 | 0.0154 | 0.0790 |
| hydra | all | ensemble_all | ridge_hydra | 142 | -0.1308 | -0.2808 | 52 | 86 | 0.0132 | 0.0790 |
| hydra | default+hilbert | extratrees50 | ridge_hydra | 142 | -1.3893 | -0.8417 | 40 | 96 | 0.0000 | 0.0000 |
| hydra | default+hilbert | gaussiannb | ridge_hydra | 142 | -17.6983 | -14.5857 | 1 | 141 | 0.0000 | 0.0000 |
| hydra | default+hilbert | ensemble | ridge_hydra | 142 | 0.5279 | 0.1376 | 76 | 61 | 0.0290 | 0.1162 |
| hydra | default+hilbert | ensemble_all | ridge_hydra | 142 | -0.2284 | -0.2923 | 50 | 87 | 0.0076 | 0.0612 |
| hydra | published | extratrees50 | ridge_hydra | 142 | -1.3238 | -0.8578 | 44 | 94 | 0.0000 | 0.0000 |
| hydra | published | gaussiannb | ridge_hydra | 142 | -17.8604 | -14.4752 | 2 | 140 | 0.0000 | 0.0000 |
| hydra | published | ensemble | ridge_hydra | 142 | 0.7304 | 0.1518 | 78 | 58 | 0.0024 | 0.0244 |
| hydra | published | ensemble_all | ridge_hydra | 142 | 0.0027 | -0.1758 | 55 | 81 | 0.0882 | 0.1763 |
| hydra | raw | extratrees50 | ridge_hydra | 142 | -1.3410 | -0.8648 | 42 | 96 | 0.0000 | 0.0001 |
| hydra | raw | gaussiannb | ridge_hydra | 142 | -18.1508 | -14.8377 | 0 | 142 | 0.0000 | 0.0000 |
| hydra | raw | ensemble | ridge_hydra | 142 | 0.5862 | 0.0515 | 73 | 63 | 0.0488 | 0.1465 |
| hydra | raw | ensemble_all | ridge_hydra | 142 | -0.1191 | -0.3420 | 49 | 89 | 0.0106 | 0.0740 |
| hydra | raw+hilbert | extratrees50 | ridge_hydra | 142 | -1.4175 | -0.8929 | 40 | 98 | 0.0000 | 0.0000 |
| hydra | raw+hilbert | gaussiannb | ridge_hydra | 142 | -17.8728 | -14.8328 | 0 | 142 | 0.0000 | 0.0000 |
| hydra | raw+hilbert | ensemble | ridge_hydra | 142 | 0.4705 | 0.0000 | 69 | 68 | 0.1379 | 0.1763 |
| hydra | raw+hilbert | ensemble_all | ridge_hydra | 142 | -0.3040 | -0.2982 | 48 | 89 | 0.0038 | 0.0340 |
| kgmtp | all | extratrees50 | ridge | 142 | -1.0751 | -0.8425 | 36 | 99 | 0.0000 | 0.0000 |
| kgmtp | all | gaussiannb | ridge | 62 | -19.8712 | -17.6602 | 0 | 62 | 0.0000 | 0.0000 |
| kgmtp | all | ensemble | ridge | 142 | 0.2211 | 0.0286 | 71 | 60 | 0.2870 | 1.0000 |
| kgmtp | all | ensemble_all | ridge | 62 | 0.0946 | -0.2830 | 21 | 40 | 0.2943 | 1.0000 |
| kgmtp | published | extratrees50 | ridge | 142 | -1.3226 | -0.8317 | 35 | 101 | 0.0000 | 0.0000 |
| kgmtp | published | gaussiannb | ridge | 62 | -21.0272 | -18.1744 | 1 | 61 | 0.0000 | 0.0000 |
| kgmtp | published | ensemble | ridge | 142 | 0.1397 | 0.0000 | 66 | 63 | 0.5750 | 1.0000 |
| kgmtp | published | ensemble_all | ridge | 62 | -0.0412 | -0.2660 | 19 | 39 | 0.1134 | 1.0000 |
| kgmtp | raw | extratrees50 | ridge | 142 | -1.1991 | -0.5806 | 39 | 99 | 0.0000 | 0.0000 |
| kgmtp | raw | gaussiannb | ridge | 62 | -20.3292 | -18.4686 | 1 | 61 | 0.0000 | 0.0000 |
| kgmtp | raw | ensemble | ridge | 142 | 0.2234 | 0.0599 | 75 | 57 | 0.0772 | 0.7722 |
| kgmtp | raw | ensemble_all | ridge | 62 | 0.1276 | -0.0448 | 26 | 33 | 0.3611 | 1.0000 |
| kgmtp | raw+diff1+hilbert | extratrees50 | ridge | 142 | -1.3437 | -0.9812 | 34 | 98 | 0.0000 | 0.0000 |
| kgmtp | raw+diff1+hilbert | gaussiannb | ridge | 62 | -20.9275 | -17.8545 | 1 | 61 | 0.0000 | 0.0000 |
| kgmtp | raw+diff1+hilbert | ensemble | ridge | 142 | 0.0541 | 0.0000 | 67 | 64 | 0.8632 | 1.0000 |
| kgmtp | raw+diff1+hilbert | ensemble_all | ridge | 62 | -0.0889 | -0.3114 | 21 | 37 | 0.1262 | 1.0000 |
| kgmtp | raw+hilbert | extratrees50 | ridge | 142 | -1.3125 | -0.7478 | 33 | 103 | 0.0000 | 0.0000 |
| kgmtp | raw+hilbert | gaussiannb | ridge | 62 | -19.9553 | -16.1433 | 1 | 61 | 0.0000 | 0.0000 |
| kgmtp | raw+hilbert | ensemble | ridge | 142 | 0.1153 | 0.0000 | 70 | 64 | 0.6126 | 1.0000 |
| kgmtp | raw+hilbert | ensemble_all | ridge | 62 | -0.0915 | -0.2434 | 20 | 38 | 0.1402 | 1.0000 |
| quant | all | gaussiannb | extratrees | 61 | -14.0487 | -10.6931 | 2 | 59 | 0.0000 | 0.0000 |
| quant | all | ridge | extratrees | 142 | -3.5272 | -2.0256 | 27 | 114 | 0.0000 | 0.0000 |
| quant | all | ensemble | extratrees | 142 | 0.0082 | 0.0726 | 75 | 58 | 0.0974 | 0.3898 |
| quant | all | ensemble_all | extratrees | 61 | -0.5625 | -0.1587 | 21 | 38 | 0.0070 | 0.0489 |
| quant | default+hilbert@native | gaussiannb | extratrees | 61 | -14.7967 | -11.4286 | 1 | 60 | 0.0000 | 0.0000 |
| quant | default+hilbert@native | ridge | extratrees | 142 | -4.9126 | -2.4752 | 26 | 113 | 0.0000 | 0.0000 |
| quant | default+hilbert@native | ensemble | extratrees | 142 | -0.1426 | 0.0411 | 72 | 65 | 0.2751 | 0.6096 |
| quant | default+hilbert@native | ensemble_all | extratrees | 61 | -0.9257 | -0.2667 | 17 | 42 | 0.0002 | 0.0015 |
| quant | published | gaussiannb | extratrees | 61 | -16.3464 | -12.6089 | 1 | 60 | 0.0000 | 0.0000 |
| quant | published | ridge | extratrees | 142 | -5.3125 | -2.9108 | 24 | 117 | 0.0000 | 0.0000 |
| quant | published | ensemble | extratrees | 142 | -0.2271 | 0.0000 | 66 | 69 | 0.8330 | 0.8330 |
| quant | published | ensemble_all | extratrees | 61 | -1.1368 | -0.7874 | 14 | 44 | 0.0000 | 0.0001 |
| quant | raw | gaussiannb | extratrees | 61 | -16.5493 | -11.2987 | 3 | 58 | 0.0000 | 0.0000 |
| quant | raw | ridge | extratrees | 142 | -5.3786 | -3.4709 | 28 | 111 | 0.0000 | 0.0000 |
| quant | raw | ensemble | extratrees | 142 | 0.0437 | 0.0397 | 72 | 62 | 0.2032 | 0.6096 |
| quant | raw | ensemble_all | extratrees | 61 | -0.7701 | -0.5981 | 18 | 43 | 0.0008 | 0.0064 |
| quant | raw+hilbert | gaussiannb | extratrees | 61 | -14.1781 | -10.6329 | 3 | 58 | 0.0000 | 0.0000 |
| quant | raw+hilbert | ridge | extratrees | 142 | -4.4213 | -1.6128 | 38 | 102 | 0.0000 | 0.0000 |
| quant | raw+hilbert | ensemble | extratrees | 142 | 0.0153 | 0.1522 | 80 | 58 | 0.0632 | 0.3162 |
| quant | raw+hilbert | ensemble_all | extratrees | 61 | -0.6559 | -0.2432 | 19 | 38 | 0.0070 | 0.0489 |
| rdst | all | extratrees50 | ridge_rdst | 142 | -0.6734 | -0.5275 | 41 | 94 | 0.0000 | 0.0004 |
| rdst | all | mixednb_rdst | ridge_rdst | 142 | -22.1543 | -17.9626 | 0 | 142 | 0.0000 | 0.0000 |
| rdst | all | ensemble | ridge_rdst | 142 | -0.0325 | -0.0555 | 63 | 74 | 0.4386 | 0.8057 |
| rdst | all | ensemble_all | ridge_rdst | 142 | -0.7813 | -0.4765 | 44 | 92 | 0.0000 | 0.0001 |
| rdst | published | extratrees50 | ridge_rdst | 142 | -0.6158 | -0.4443 | 50 | 88 | 0.0003 | 0.0031 |
| rdst | published | mixednb_rdst | ridge_rdst | 142 | -20.4188 | -15.8632 | 0 | 141 | 0.0000 | 0.0000 |
| rdst | published | ensemble | ridge_rdst | 142 | 0.4603 | 0.1005 | 80 | 57 | 0.0233 | 0.1167 |
| rdst | published | ensemble_all | ridge_rdst | 142 | -0.2483 | -0.2599 | 54 | 82 | 0.0057 | 0.0398 |
| rdst | raw | extratrees50 | ridge_rdst | 142 | -0.6158 | -0.4443 | 50 | 88 | 0.0003 | 0.0031 |
| rdst | raw | mixednb_rdst | ridge_rdst | 142 | -20.4188 | -15.8632 | 0 | 141 | 0.0000 | 0.0000 |
| rdst | raw | ensemble | ridge_rdst | 142 | 0.4603 | 0.1005 | 80 | 57 | 0.0233 | 0.1167 |
| rdst | raw | ensemble_all | ridge_rdst | 142 | -0.2483 | -0.2599 | 54 | 82 | 0.0057 | 0.0398 |
| rdst | raw+diff1+hilbert | extratrees50 | ridge_rdst | 142 | -0.9130 | -0.6481 | 36 | 99 | 0.0000 | 0.0000 |
| rdst | raw+diff1+hilbert | mixednb_rdst | ridge_rdst | 142 | -19.3157 | -14.9159 | 1 | 141 | 0.0000 | 0.0000 |
| rdst | raw+diff1+hilbert | ensemble | ridge_rdst | 142 | 0.2479 | 0.0000 | 67 | 66 | 0.4028 | 0.8057 |
| rdst | raw+diff1+hilbert | ensemble_all | ridge_rdst | 142 | -0.5162 | -0.5715 | 41 | 94 | 0.0000 | 0.0000 |
| rdst | raw+hilbert | extratrees50 | ridge_rdst | 142 | -0.8326 | -0.5618 | 44 | 95 | 0.0000 | 0.0001 |
| rdst | raw+hilbert | mixednb_rdst | ridge_rdst | 142 | -19.4755 | -14.8375 | 1 | 141 | 0.0000 | 0.0000 |
| rdst | raw+hilbert | ensemble | ridge_rdst | 142 | 0.3166 | 0.0347 | 75 | 59 | 0.1724 | 0.5171 |
| rdst | raw+hilbert | ensemble_all | ridge_rdst | 142 | -0.4573 | -0.4902 | 45 | 92 | 0.0001 | 0.0006 |
| weasel2 | all | extratrees50 | ridge_weasel | 142 | -2.2864 | -1.3719 | 26 | 111 | 0.0000 | 0.0000 |
| weasel2 | all | multinomialnb | ridge_weasel | 142 | -8.5935 | -5.5297 | 7 | 134 | 0.0000 | 0.0000 |
| weasel2 | all | ensemble | ridge_weasel | 142 | 0.2181 | -0.0014 | 63 | 71 | 0.6010 | 1.0000 |
| weasel2 | all | ensemble_all | ridge_weasel | 142 | -0.8906 | -0.6244 | 41 | 96 | 0.0000 | 0.0000 |
| weasel2 | default+hilbert | extratrees50 | ridge_weasel | 142 | -2.4615 | -1.6989 | 26 | 114 | 0.0000 | 0.0000 |
| weasel2 | default+hilbert | multinomialnb | ridge_weasel | 142 | -9.3301 | -5.9620 | 5 | 136 | 0.0000 | 0.0000 |
| weasel2 | default+hilbert | ensemble | ridge_weasel | 142 | 0.0470 | -0.0272 | 69 | 71 | 0.4540 | 1.0000 |
| weasel2 | default+hilbert | ensemble_all | ridge_weasel | 142 | -0.8833 | -0.6633 | 36 | 102 | 0.0000 | 0.0000 |
| weasel2 | published | extratrees50 | ridge_weasel | 142 | -3.1219 | -1.9406 | 23 | 116 | 0.0000 | 0.0000 |
| weasel2 | published | multinomialnb | ridge_weasel | 142 | -9.2814 | -6.1012 | 11 | 130 | 0.0000 | 0.0000 |
| weasel2 | published | ensemble | ridge_weasel | 142 | -0.0061 | -0.0348 | 66 | 72 | 0.3876 | 1.0000 |
| weasel2 | published | ensemble_all | ridge_weasel | 142 | -1.0011 | -0.7835 | 43 | 92 | 0.0000 | 0.0000 |
| weasel2 | raw | extratrees50 | ridge_weasel | 142 | -2.2844 | -1.6015 | 30 | 111 | 0.0000 | 0.0000 |
| weasel2 | raw | multinomialnb | ridge_weasel | 142 | -9.6812 | -6.8031 | 8 | 133 | 0.0000 | 0.0000 |
| weasel2 | raw | ensemble | ridge_weasel | 142 | 0.1634 | -0.0095 | 66 | 71 | 0.9906 | 1.0000 |
| weasel2 | raw | ensemble_all | ridge_weasel | 142 | -0.7554 | -0.5718 | 42 | 97 | 0.0000 | 0.0000 |
| weasel2 | raw+hilbert | extratrees50 | ridge_weasel | 142 | -2.1113 | -1.6292 | 30 | 109 | 0.0000 | 0.0000 |
| weasel2 | raw+hilbert | multinomialnb | ridge_weasel | 142 | -9.6504 | -6.5820 | 4 | 138 | 0.0000 | 0.0000 |
| weasel2 | raw+hilbert | ensemble | ridge_weasel | 142 | 0.1457 | -0.0062 | 63 | 71 | 0.9770 | 1.0000 |
| weasel2 | raw+hilbert | ensemble_all | ridge_weasel | 142 | -0.8515 | -0.7256 | 35 | 100 | 0.0000 | 0.0000 |

## Does the classifier change the gain from Hilbert?

| algorithm | comparison | model | quantity | n | mean_delta | median_delta | wins | losses | p | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| multirocket | raw+hilbert vs raw | ridge | gain | 142 | 0.1481 | 0.1044 | 76 | 53 | 0.0009 | 0.0121 |
| multirocket | raw+hilbert vs raw | extratrees50 | gain | 142 | 0.1125 | 0.0382 | 78 | 56 | 0.0490 | 0.4898 |
| multirocket | raw+hilbert vs raw | extratrees50 | gain minus default gain | 142 | -0.0356 | 0.0000 | 68 | 68 | 0.8663 | 1.0000 |
| multirocket | raw+hilbert vs raw | gaussiannb | gain | 62 | 0.4083 | 0.1857 | 37 | 24 | 0.1571 | 1.0000 |
| multirocket | raw+hilbert vs raw | gaussiannb | gain minus default gain | 62 | 0.1359 | -0.0977 | 28 | 34 | 0.9357 | 1.0000 |
| multirocket | raw+hilbert vs raw | ensemble | gain | 142 | 0.1369 | 0.0744 | 80 | 50 | 0.0081 | 0.0972 |
| multirocket | raw+hilbert vs raw | ensemble | gain minus default gain | 142 | -0.0112 | -0.0000 | 61 | 70 | 0.7356 | 1.0000 |
| multirocket | raw+hilbert vs raw | ensemble_all | gain | 62 | 0.1764 | 0.0464 | 34 | 25 | 0.1390 | 1.0000 |
| multirocket | raw+hilbert vs raw | ensemble_all | gain minus default gain | 62 | -0.0960 | -0.0637 | 23 | 35 | 0.0952 | 0.8570 |
| multirocket | default+hilbert vs published | ridge | gain | 142 | 0.2845 | 0.1033 | 83 | 47 | 0.0000 | 0.0008 |
| multirocket | default+hilbert vs published | extratrees50 | gain | 142 | 0.2684 | 0.1008 | 86 | 47 | 0.0000 | 0.0008 |
| multirocket | default+hilbert vs published | extratrees50 | gain minus default gain | 142 | -0.0161 | 0.0000 | 67 | 67 | 0.9037 | 1.0000 |
| multirocket | default+hilbert vs published | gaussiannb | gain | 62 | 1.1870 | 0.7968 | 46 | 15 | 0.0001 | 0.0009 |
| multirocket | default+hilbert vs published | gaussiannb | gain minus default gain | 62 | 0.7575 | 0.5067 | 38 | 23 | 0.0096 | 0.1058 |
| multirocket | default+hilbert vs published | ensemble | gain | 142 | 0.2450 | 0.0868 | 83 | 50 | 0.0002 | 0.0025 |
| multirocket | default+hilbert vs published | ensemble | gain minus default gain | 142 | -0.0395 | -0.0016 | 59 | 71 | 0.6346 | 1.0000 |
| multirocket | default+hilbert vs published | ensemble_all | gain | 62 | 0.3126 | 0.0805 | 39 | 21 | 0.0067 | 0.0877 |
| multirocket | default+hilbert vs published | ensemble_all | gain minus default gain | 62 | -0.1170 | -0.1044 | 23 | 37 | 0.1791 | 1.0000 |
| hydra | raw+hilbert vs raw | ridge_hydra | gain | 142 | 0.2847 | 0.1643 | 88 | 47 | 0.0002 | 0.0037 |
| hydra | raw+hilbert vs raw | extratrees50 | gain | 142 | 0.2082 | 0.0000 | 68 | 67 | 0.2059 | 0.7415 |
| hydra | raw+hilbert vs raw | extratrees50 | gain minus default gain | 142 | -0.0765 | 0.0000 | 68 | 68 | 0.6312 | 0.7415 |
| hydra | raw+hilbert vs raw | gaussiannb | gain | 142 | 0.5627 | 0.4350 | 87 | 53 | 0.0005 | 0.0075 |
| hydra | raw+hilbert vs raw | gaussiannb | gain minus default gain | 142 | 0.2780 | 0.1864 | 80 | 61 | 0.0855 | 0.5131 |
| hydra | raw+hilbert vs raw | ensemble | gain | 142 | 0.1691 | 0.0507 | 75 | 61 | 0.1441 | 0.7204 |
| hydra | raw+hilbert vs raw | ensemble | gain minus default gain | 142 | -0.1157 | -0.0745 | 57 | 78 | 0.0496 | 0.3967 |
| hydra | raw+hilbert vs raw | ensemble_all | gain | 142 | 0.0997 | 0.0000 | 67 | 63 | 0.3200 | 0.7415 |
| hydra | raw+hilbert vs raw | ensemble_all | gain minus default gain | 142 | -0.1850 | -0.0590 | 61 | 75 | 0.0300 | 0.2701 |
| hydra | default+hilbert vs published | ridge_hydra | gain | 142 | 0.4690 | 0.1922 | 90 | 41 | 0.0000 | 0.0000 |
| hydra | default+hilbert vs published | extratrees50 | gain | 142 | 0.4035 | 0.1236 | 84 | 53 | 0.0005 | 0.0079 |
| hydra | default+hilbert vs published | extratrees50 | gain minus default gain | 142 | -0.0655 | -0.0382 | 61 | 74 | 0.1854 | 0.7415 |
| hydra | default+hilbert vs published | gaussiannb | gain | 142 | 0.6311 | 0.6371 | 86 | 55 | 0.0006 | 0.0079 |
| hydra | default+hilbert vs published | gaussiannb | gain minus default gain | 142 | 0.1621 | 0.3421 | 84 | 58 | 0.0713 | 0.4994 |
| hydra | default+hilbert vs published | ensemble | gain | 142 | 0.2665 | 0.0444 | 76 | 55 | 0.0021 | 0.0234 |
| hydra | default+hilbert vs published | ensemble | gain minus default gain | 142 | -0.2025 | -0.1337 | 48 | 88 | 0.0008 | 0.0092 |
| hydra | default+hilbert vs published | ensemble_all | gain | 142 | 0.2379 | 0.0427 | 76 | 57 | 0.0094 | 0.0940 |
| hydra | default+hilbert vs published | ensemble_all | gain minus default gain | 142 | -0.2311 | -0.1386 | 46 | 90 | 0.0005 | 0.0079 |
| kgmtp | raw+hilbert vs raw | ridge | gain | 142 | 0.2433 | 0.1119 | 81 | 50 | 0.0000 | 0.0003 |
| kgmtp | raw+hilbert vs raw | extratrees50 | gain | 142 | 0.1300 | 0.0000 | 70 | 60 | 0.0905 | 0.3620 |
| kgmtp | raw+hilbert vs raw | extratrees50 | gain minus default gain | 142 | -0.1133 | -0.0125 | 61 | 72 | 0.2106 | 0.4211 |
| kgmtp | raw+hilbert vs raw | gaussiannb | gain | 62 | 0.7362 | 0.5291 | 40 | 20 | 0.0074 | 0.0516 |
| kgmtp | raw+hilbert vs raw | gaussiannb | gain minus default gain | 62 | 0.3739 | 0.2050 | 37 | 25 | 0.1238 | 0.3715 |
| kgmtp | raw+hilbert vs raw | ensemble | gain | 142 | 0.1352 | 0.0370 | 75 | 55 | 0.0051 | 0.0412 |
| kgmtp | raw+hilbert vs raw | ensemble | gain minus default gain | 142 | -0.1081 | -0.0809 | 56 | 78 | 0.0379 | 0.1893 |
| kgmtp | raw+hilbert vs raw | ensemble_all | gain | 62 | 0.1433 | 0.0000 | 30 | 27 | 0.2302 | 0.4211 |
| kgmtp | raw+hilbert vs raw | ensemble_all | gain minus default gain | 62 | -0.2191 | -0.0405 | 24 | 34 | 0.0311 | 0.1864 |
| quant | raw+hilbert vs raw | extratrees | gain | 142 | 0.5271 | 0.1419 | 83 | 52 | 0.0005 | 0.0052 |
| quant | raw+hilbert vs raw | gaussiannb | gain | 61 | 3.1150 | 0.6309 | 39 | 20 | 0.0004 | 0.0044 |
| quant | raw+hilbert vs raw | gaussiannb | gain minus default gain | 61 | 2.3712 | 0.7057 | 41 | 19 | 0.0008 | 0.0075 |
| quant | raw+hilbert vs raw | ridge | gain | 142 | 1.4844 | 0.7757 | 112 | 25 | 0.0000 | 0.0000 |
| quant | raw+hilbert vs raw | ridge | gain minus default gain | 142 | 0.9573 | 0.6056 | 106 | 35 | 0.0000 | 0.0000 |
| quant | raw+hilbert vs raw | ensemble | gain | 142 | 0.4987 | 0.1883 | 87 | 47 | 0.0001 | 0.0014 |
| quant | raw+hilbert vs raw | ensemble | gain minus default gain | 142 | -0.0284 | 0.0071 | 71 | 61 | 0.5904 | 0.8428 |
| quant | raw+hilbert vs raw | ensemble_all | gain | 61 | 0.8579 | 0.3258 | 39 | 21 | 0.0029 | 0.0230 |
| quant | raw+hilbert vs raw | ensemble_all | gain minus default gain | 61 | 0.1141 | 0.0725 | 32 | 26 | 0.1718 | 0.6424 |
| quant | default+hilbert@native vs published | extratrees | gain | 142 | 0.1083 | 0.0060 | 73 | 59 | 0.4214 | 0.8428 |
| quant | default+hilbert@native vs published | gaussiannb | gain | 61 | 1.7205 | 1.1881 | 44 | 17 | 0.0000 | 0.0001 |
| quant | default+hilbert@native vs published | gaussiannb | gain minus default gain | 61 | 1.5496 | 1.1806 | 48 | 13 | 0.0000 | 0.0000 |
| quant | default+hilbert@native vs published | ridge | gain | 142 | 0.5083 | 0.2858 | 94 | 41 | 0.0000 | 0.0000 |
| quant | default+hilbert@native vs published | ridge | gain minus default gain | 142 | 0.4000 | 0.2667 | 96 | 42 | 0.0000 | 0.0000 |
| quant | default+hilbert@native vs published | ensemble | gain | 142 | 0.1929 | 0.0216 | 74 | 51 | 0.0076 | 0.0456 |
| quant | default+hilbert@native vs published | ensemble | gain minus default gain | 142 | 0.0846 | 0.0135 | 75 | 61 | 0.1094 | 0.5470 |
| quant | default+hilbert@native vs published | ensemble_all | gain | 61 | 0.3819 | 0.1300 | 38 | 21 | 0.0060 | 0.0420 |
| quant | default+hilbert@native vs published | ensemble_all | gain minus default gain | 61 | 0.2110 | 0.0000 | 29 | 27 | 0.1606 | 0.6424 |
| rdst | raw+hilbert vs raw | ridge_rdst | gain | 142 | 0.3348 | 0.1209 | 85 | 50 | 0.0001 | 0.0012 |
| rdst | raw+hilbert vs raw | extratrees50 | gain | 142 | 0.1180 | 0.0652 | 74 | 60 | 0.1088 | 0.2149 |
| rdst | raw+hilbert vs raw | extratrees50 | gain minus default gain | 142 | -0.2168 | -0.0903 | 55 | 84 | 0.0165 | 0.0992 |
| rdst | raw+hilbert vs raw | mixednb_rdst | gain | 142 | 1.2781 | 0.3668 | 86 | 51 | 0.0009 | 0.0105 |
| rdst | raw+hilbert vs raw | mixednb_rdst | gain minus default gain | 142 | 0.9433 | 0.1431 | 75 | 63 | 0.0443 | 0.2138 |
| rdst | raw+hilbert vs raw | ensemble | gain | 142 | 0.1910 | 0.0207 | 74 | 58 | 0.0428 | 0.2138 |
| rdst | raw+hilbert vs raw | ensemble | gain minus default gain | 142 | -0.1437 | -0.0356 | 59 | 76 | 0.0077 | 0.0690 |
| rdst | raw+hilbert vs raw | ensemble_all | gain | 142 | 0.1257 | 0.0531 | 77 | 58 | 0.0923 | 0.2149 |
| rdst | raw+hilbert vs raw | ensemble_all | gain minus default gain | 142 | -0.2091 | -0.0937 | 50 | 86 | 0.0006 | 0.0080 |
| rdst | raw+diff1+hilbert vs published | ridge_rdst | gain | 142 | 0.5308 | 0.4156 | 87 | 44 | 0.0000 | 0.0000 |
| rdst | raw+diff1+hilbert vs published | extratrees50 | gain | 142 | 0.2336 | 0.1875 | 81 | 50 | 0.0004 | 0.0055 |
| rdst | raw+diff1+hilbert vs published | extratrees50 | gain minus default gain | 142 | -0.2972 | -0.0693 | 57 | 79 | 0.0110 | 0.0878 |
| rdst | raw+diff1+hilbert vs published | mixednb_rdst | gain | 142 | 1.6340 | 0.7181 | 89 | 51 | 0.0011 | 0.0126 |
| rdst | raw+diff1+hilbert vs published | mixednb_rdst | gain minus default gain | 142 | 1.1032 | 0.4344 | 80 | 60 | 0.0716 | 0.2149 |
| rdst | raw+diff1+hilbert vs published | ensemble | gain | 142 | 0.3184 | 0.1707 | 80 | 55 | 0.0003 | 0.0041 |
| rdst | raw+diff1+hilbert vs published | ensemble | gain minus default gain | 142 | -0.2124 | -0.1079 | 59 | 77 | 0.0110 | 0.0878 |
| rdst | raw+diff1+hilbert vs published | ensemble_all | gain | 142 | 0.2629 | 0.2067 | 87 | 47 | 0.0003 | 0.0049 |
| rdst | raw+diff1+hilbert vs published | ensemble_all | gain minus default gain | 142 | -0.2679 | -0.0876 | 54 | 79 | 0.0064 | 0.0640 |
| weasel2 | raw+hilbert vs raw | ridge_weasel | gain | 142 | 0.5296 | 0.2610 | 101 | 36 | 0.0000 | 0.0000 |
| weasel2 | raw+hilbert vs raw | extratrees50 | gain | 142 | 0.7028 | 0.3806 | 99 | 36 | 0.0000 | 0.0000 |
| weasel2 | raw+hilbert vs raw | extratrees50 | gain minus default gain | 142 | 0.1731 | 0.0828 | 76 | 64 | 0.3584 | 1.0000 |
| weasel2 | raw+hilbert vs raw | multinomialnb | gain | 142 | 0.5605 | 0.2562 | 89 | 51 | 0.0195 | 0.2346 |
| weasel2 | raw+hilbert vs raw | multinomialnb | gain minus default gain | 142 | 0.0309 | -0.0949 | 66 | 74 | 0.3903 | 1.0000 |
| weasel2 | raw+hilbert vs raw | ensemble | gain | 142 | 0.5119 | 0.3184 | 98 | 33 | 0.0000 | 0.0000 |
| weasel2 | raw+hilbert vs raw | ensemble | gain minus default gain | 142 | -0.0178 | -0.0080 | 67 | 71 | 0.4310 | 1.0000 |
| weasel2 | raw+hilbert vs raw | ensemble_all | gain | 142 | 0.4336 | 0.2177 | 97 | 42 | 0.0000 | 0.0000 |
| weasel2 | raw+hilbert vs raw | ensemble_all | gain minus default gain | 142 | -0.0961 | -0.0565 | 58 | 79 | 0.0536 | 0.4820 |
| weasel2 | default+hilbert vs published | ridge_weasel | gain | 142 | 0.0303 | 0.0000 | 67 | 70 | 0.8838 | 1.0000 |
| weasel2 | default+hilbert vs published | extratrees50 | gain | 142 | 0.6906 | 0.3452 | 95 | 41 | 0.0000 | 0.0000 |
| weasel2 | default+hilbert vs published | extratrees50 | gain minus default gain | 142 | 0.6603 | 0.4627 | 105 | 35 | 0.0000 | 0.0000 |
| weasel2 | default+hilbert vs published | multinomialnb | gain | 142 | -0.0184 | -0.3351 | 51 | 89 | 0.0401 | 0.4049 |
| weasel2 | default+hilbert vs published | multinomialnb | gain minus default gain | 142 | -0.0487 | -0.3208 | 56 | 85 | 0.0368 | 0.4049 |
| weasel2 | default+hilbert vs published | ensemble | gain | 142 | 0.0834 | 0.0000 | 66 | 68 | 0.4801 | 1.0000 |
| weasel2 | default+hilbert vs published | ensemble | gain minus default gain | 142 | 0.0531 | 0.0201 | 73 | 64 | 0.4572 | 1.0000 |
| weasel2 | default+hilbert vs published | ensemble_all | gain | 142 | 0.1481 | 0.0000 | 69 | 69 | 0.2221 | 1.0000 |
| weasel2 | default+hilbert vs published | ensemble_all | gain minus default gain | 142 | 0.1178 | -0.0302 | 63 | 77 | 0.9511 | 1.0000 |

## One model per representation vs concatenated features

| algorithm | arm | classifier | n | mean_delta | median_delta | wins | losses | p | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| multirocket | all | ridge | 142 | 0.0171 | 0.0000 | 69 | 62 | 0.3422 | 0.5340 |
| multirocket | default+hilbert | ridge | 142 | -0.1609 | -0.0066 | 56 | 71 | 0.1798 | 0.5340 |
| multirocket | raw+hilbert | ridge | 142 | -0.1577 | -0.0081 | 58 | 71 | 0.1780 | 0.5340 |
| hydra | all | ridge_hydra | 142 | -0.6894 | -0.1513 | 48 | 87 | 0.0033 | 0.0100 |
| hydra | default+hilbert | ridge_hydra | 142 | -0.0805 | -0.0067 | 64 | 71 | 0.9440 | 1.0000 |
| hydra | raw+hilbert | ridge_hydra | 142 | -0.1210 | -0.0089 | 62 | 71 | 0.6762 | 1.0000 |
| kgmtp | all | ridge | 142 | 0.0427 | 0.0411 | 74 | 57 | 0.3088 | 0.9265 |
| kgmtp | raw+diff1+hilbert | ridge | 142 | -0.0592 | 0.0000 | 61 | 70 | 0.6961 | 0.9265 |
| kgmtp | raw+hilbert | ridge | 142 | -0.0687 | -0.0072 | 61 | 72 | 0.4047 | 0.9265 |
| quant | all | extratrees | 142 | -1.3063 | -0.6160 | 34 | 105 | 0.0000 | 0.0000 |
| quant | default+hilbert@native | extratrees | 142 | -0.7950 | -0.2630 | 40 | 96 | 0.0000 | 0.0000 |
| quant | raw+hilbert | extratrees | 142 | -0.4079 | -0.0025 | 62 | 71 | 0.2726 | 0.2726 |
| rdst | all | ridge_rdst | 142 | -0.4024 | 0.0000 | 69 | 69 | 0.6840 | 0.6840 |
| rdst | raw+diff1+hilbert | ridge_rdst | 142 | -0.2866 | -0.0358 | 60 | 76 | 0.1791 | 0.3582 |
| rdst | raw+hilbert | ridge_rdst | 142 | -0.3226 | -0.0550 | 54 | 80 | 0.0377 | 0.1132 |
| weasel2 | all | ridge_weasel | 142 | -0.0912 | -0.1454 | 59 | 77 | 0.1447 | 0.4340 |
| weasel2 | default+hilbert | ridge_weasel | 142 | 0.0475 | -0.0183 | 64 | 73 | 0.7302 | 1.0000 |
| weasel2 | raw+hilbert | ridge_weasel | 142 | -0.1367 | 0.0000 | 67 | 70 | 0.5137 | 1.0000 |

## Reproducibility

39760 rows matched with the full study; accuracies differ in 0 of them (largest difference 0.0000).
