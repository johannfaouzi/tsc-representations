# Summary: smoke

5 datasets, 3 resamples, 6 algorithms, 1155 result rows (0 errors). Metric: accuracy, averaged over resamples per dataset; deltas are in accuracy (0-1 scale).

## Raw + one representation vs raw only (mean delta)

![grid](grid_mean_delta_accuracy.png)

| row | diff1 | diff2 | hilbert | haar | envelope | fft_abs | acf | ar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra / ridge_hydra | -0.0048 | -0.0321 | -0.0062 | -0.0110 | -0.0140 | -0.0185 | -0.0208 | -0.0255 |
| kgmtp / ridge | 0.0082 | -0.0033 | 0.0038 | 0.0013 | -0.0038 | -0.0122 | -0.0125 | -0.0118 |
| multirocket / ridge | -0.0010 | -0.0051 | -0.0014 | -0.0126 | -0.0086 | -0.0082 | -0.0304 | -0.0280 |
| quant / extratrees | 0.0003 | 0.0147 | 0.0062 | -0.0003 | -0.0050 | 0.0154 | 0.0011 | -0.0390 |
| quant / ridge | 0.0260 | 0.0153 | 0.0240 | 0.0185 | 0.0141 | -0.0018 | 0.0315 | -0.0194 |
| rdst / ridge_rdst | 0.0065 | 0.0013 | -0.0089 | -0.0059 | -0.0056 | -0.0123 | -0.0074 | -0.0127 |
| weasel2 / ridge_weasel | 0.0111 | 0.0049 | 0.0001 | 0.0028 | -0.0081 | -0.0014 | -0.0075 | -0.0026 |

## All comparisons

| algorithm | classifier | reference | arm | n_datasets | mean_arm | mean_delta | wins | draws | losses | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | ridge_hydra | raw | published | 5 | 0.8734 | 0.0062 | 3 | 1 | 1 | 1.0000 |
| hydra | ridge_hydra | raw | all | 5 | 0.8634 | -0.0038 | 3 | 0 | 2 | 1.0000 |
| hydra | ridge_hydra | raw | raw+diff1 | 5 | 0.8623 | -0.0048 | 3 | 0 | 2 | 1.0000 |
| hydra | ridge_hydra | raw | raw+hilbert | 5 | 0.8609 | -0.0062 | 3 | 0 | 2 | 1.0000 |
| hydra | ridge_hydra | raw | raw+haar | 5 | 0.8561 | -0.0110 | 1 | 0 | 4 | 1.0000 |
| hydra | ridge_hydra | raw | raw+envelope | 5 | 0.8531 | -0.0140 | 2 | 0 | 3 | 1.0000 |
| hydra | ridge_hydra | raw | raw+fft_abs | 5 | 0.8487 | -0.0185 | 0 | 0 | 5 | 0.6250 |
| hydra | ridge_hydra | raw | raw+acf | 5 | 0.8464 | -0.0208 | 1 | 0 | 4 | 1.0000 |
| hydra | ridge_hydra | raw | raw+ar | 5 | 0.8417 | -0.0255 | 0 | 0 | 5 | 0.6250 |
| hydra | ridge_hydra | raw | raw+diff2 | 5 | 0.8350 | -0.0321 | 1 | 0 | 4 | 1.0000 |
| kgmtp | ridge | raw | published | 5 | 0.8827 | 0.0097 | 4 | 1 | 0 | 1.0000 |
| kgmtp | ridge | raw | raw+diff1 | 5 | 0.8811 | 0.0082 | 4 | 1 | 0 | 1.0000 |
| kgmtp | ridge | raw | raw+hilbert | 5 | 0.8767 | 0.0038 | 3 | 1 | 1 | 1.0000 |
| kgmtp | ridge | raw | raw+haar | 5 | 0.8742 | 0.0013 | 3 | 0 | 2 | 1.0000 |
| kgmtp | ridge | raw | all | 5 | 0.8728 | -0.0002 | 2 | 0 | 3 | 1.0000 |
| kgmtp | ridge | raw | raw+diff2 | 5 | 0.8696 | -0.0033 | 2 | 0 | 3 | 1.0000 |
| kgmtp | ridge | raw | raw+envelope | 5 | 0.8691 | -0.0038 | 2 | 0 | 3 | 1.0000 |
| kgmtp | ridge | raw | raw+ar | 5 | 0.8611 | -0.0118 | 0 | 1 | 4 | 1.0000 |
| kgmtp | ridge | raw | raw+fft_abs | 5 | 0.8607 | -0.0122 | 0 | 0 | 5 | 0.6250 |
| kgmtp | ridge | raw | raw+acf | 5 | 0.8604 | -0.0125 | 1 | 0 | 4 | 1.0000 |
| multirocket | ridge | raw | published | 5 | 0.8826 | -0.0010 | 2 | 2 | 1 | 1.0000 |
| multirocket | ridge | raw | raw+diff1 | 5 | 0.8826 | -0.0010 | 2 | 2 | 1 | 1.0000 |
| multirocket | ridge | raw | raw+hilbert | 5 | 0.8822 | -0.0014 | 1 | 1 | 3 | 1.0000 |
| multirocket | ridge | raw | raw+diff2 | 5 | 0.8785 | -0.0051 | 1 | 0 | 4 | 1.0000 |
| multirocket | ridge | raw | raw+fft_abs | 5 | 0.8754 | -0.0082 | 1 | 0 | 4 | 1.0000 |
| multirocket | ridge | raw | raw+envelope | 5 | 0.8750 | -0.0086 | 1 | 0 | 4 | 1.0000 |
| multirocket | ridge | raw | all | 5 | 0.8741 | -0.0095 | 1 | 0 | 4 | 1.0000 |
| multirocket | ridge | raw | raw+haar | 5 | 0.8711 | -0.0126 | 1 | 1 | 3 | 1.0000 |
| multirocket | ridge | raw | raw+ar | 5 | 0.8556 | -0.0280 | 1 | 0 | 4 | 1.0000 |
| multirocket | ridge | raw | raw+acf | 5 | 0.8532 | -0.0304 | 0 | 0 | 5 | 0.6250 |
| quant | extratrees | raw | published | 5 | 0.8541 | 0.0842 | 5 | 0 | 0 | 0.6250 |
| quant | extratrees | raw | all | 5 | 0.8178 | 0.0478 | 4 | 0 | 1 | 1.0000 |
| quant | extratrees | raw | raw+fft_abs | 5 | 0.7853 | 0.0154 | 2 | 0 | 3 | 1.0000 |
| quant | extratrees | raw | raw+diff2 | 5 | 0.7847 | 0.0147 | 2 | 0 | 3 | 1.0000 |
| quant | extratrees | raw | raw+hilbert | 5 | 0.7761 | 0.0062 | 4 | 0 | 1 | 1.0000 |
| quant | extratrees | raw | raw+acf | 5 | 0.7710 | 0.0011 | 1 | 0 | 4 | 1.0000 |
| quant | extratrees | raw | raw+diff1 | 5 | 0.7702 | 0.0003 | 3 | 0 | 2 | 1.0000 |
| quant | extratrees | raw | raw+haar | 5 | 0.7696 | -0.0003 | 3 | 0 | 2 | 1.0000 |
| quant | extratrees | raw | raw+envelope | 5 | 0.7650 | -0.0050 | 3 | 0 | 2 | 1.0000 |
| quant | extratrees | raw | raw+ar | 5 | 0.7310 | -0.0390 | 0 | 0 | 5 | 0.6250 |
| quant | ridge | raw | published | 5 | 0.8216 | 0.1118 | 4 | 1 | 0 | 1.0000 |
| quant | ridge | raw | all | 5 | 0.7588 | 0.0489 | 2 | 0 | 3 | 1.0000 |
| quant | ridge | raw | raw+acf | 5 | 0.7414 | 0.0315 | 3 | 0 | 2 | 1.0000 |
| quant | ridge | raw | raw+diff1 | 5 | 0.7358 | 0.0260 | 3 | 1 | 1 | 1.0000 |
| quant | ridge | raw | raw+hilbert | 5 | 0.7339 | 0.0240 | 3 | 0 | 2 | 1.0000 |
| quant | ridge | raw | raw+haar | 5 | 0.7284 | 0.0185 | 2 | 0 | 3 | 1.0000 |
| quant | ridge | raw | raw+diff2 | 5 | 0.7252 | 0.0153 | 2 | 0 | 3 | 1.0000 |
| quant | ridge | raw | raw+envelope | 5 | 0.7239 | 0.0141 | 2 | 0 | 3 | 1.0000 |
| quant | ridge | raw | raw+fft_abs | 5 | 0.7081 | -0.0018 | 1 | 0 | 4 | 1.0000 |
| quant | ridge | raw | raw+ar | 5 | 0.6905 | -0.0194 | 3 | 0 | 2 | 1.0000 |
| rdst | ridge_rdst | raw | raw+diff1 | 5 | 0.8807 | 0.0065 | 4 | 0 | 1 | 1.0000 |
| rdst | ridge_rdst | raw | all | 5 | 0.8765 | 0.0024 | 2 | 0 | 3 | 1.0000 |
| rdst | ridge_rdst | raw | raw+diff2 | 5 | 0.8755 | 0.0013 | 2 | 0 | 3 | 1.0000 |
| rdst | ridge_rdst | raw | published | 5 | 0.8742 | 0.0000 | 0 | 5 | 0 |  |
| rdst | ridge_rdst | raw | raw+envelope | 5 | 0.8686 | -0.0056 | 3 | 0 | 2 | 1.0000 |
| rdst | ridge_rdst | raw | raw+haar | 5 | 0.8683 | -0.0059 | 2 | 1 | 2 | 1.0000 |
| rdst | ridge_rdst | raw | raw+acf | 5 | 0.8668 | -0.0074 | 1 | 0 | 4 | 1.0000 |
| rdst | ridge_rdst | raw | raw+hilbert | 5 | 0.8652 | -0.0089 | 1 | 2 | 2 | 1.0000 |
| rdst | ridge_rdst | raw | raw+fft_abs | 5 | 0.8619 | -0.0123 | 1 | 0 | 4 | 1.0000 |
| rdst | ridge_rdst | raw | raw+ar | 5 | 0.8615 | -0.0127 | 1 | 0 | 4 | 1.0000 |
| weasel2 | ridge_weasel | raw | raw+diff1 | 5 | 0.8771 | 0.0111 | 3 | 1 | 1 | 1.0000 |
| weasel2 | ridge_weasel | raw | published | 5 | 0.8719 | 0.0058 | 3 | 0 | 2 | 1.0000 |
| weasel2 | ridge_weasel | raw | raw+diff2 | 5 | 0.8710 | 0.0049 | 3 | 1 | 1 | 1.0000 |
| weasel2 | ridge_weasel | raw | raw+haar | 5 | 0.8689 | 0.0028 | 3 | 1 | 1 | 1.0000 |
| weasel2 | ridge_weasel | raw | raw+hilbert | 5 | 0.8662 | 0.0001 | 2 | 0 | 3 | 1.0000 |
| weasel2 | ridge_weasel | raw | raw+fft_abs | 5 | 0.8646 | -0.0014 | 2 | 0 | 3 | 1.0000 |
| weasel2 | ridge_weasel | raw | all | 5 | 0.8642 | -0.0019 | 1 | 0 | 4 | 1.0000 |
| weasel2 | ridge_weasel | raw | raw+ar | 5 | 0.8635 | -0.0026 | 2 | 1 | 2 | 1.0000 |
| weasel2 | ridge_weasel | raw | raw+acf | 5 | 0.8586 | -0.0075 | 1 | 0 | 4 | 1.0000 |
| weasel2 | ridge_weasel | raw | raw+envelope | 5 | 0.8580 | -0.0081 | 2 | 0 | 3 | 1.0000 |
| hydra | ridge_hydra | published | raw | 5 | 0.8671 | -0.0062 | 1 | 1 | 3 | 1.0000 |
| hydra | ridge_hydra | published | all | 5 | 0.8634 | -0.0100 | 2 | 0 | 3 | 1.0000 |
| hydra | ridge_hydra | published | raw+diff1 | 5 | 0.8623 | -0.0110 | 2 | 0 | 3 | 1.0000 |
| hydra | ridge_hydra | published | raw+hilbert | 5 | 0.8609 | -0.0124 | 2 | 0 | 3 | 1.0000 |
| hydra | ridge_hydra | published | raw+haar | 5 | 0.8561 | -0.0173 | 1 | 0 | 4 | 1.0000 |
| hydra | ridge_hydra | published | raw+envelope | 5 | 0.8531 | -0.0202 | 1 | 0 | 4 | 1.0000 |
| hydra | ridge_hydra | published | raw+fft_abs | 5 | 0.8487 | -0.0247 | 1 | 0 | 4 | 1.0000 |
| hydra | ridge_hydra | published | raw+acf | 5 | 0.8464 | -0.0270 | 1 | 0 | 4 | 1.0000 |
| hydra | ridge_hydra | published | raw+ar | 5 | 0.8417 | -0.0317 | 0 | 0 | 5 | 0.6250 |
| hydra | ridge_hydra | published | raw+diff2 | 5 | 0.8350 | -0.0383 | 0 | 0 | 5 | 0.6250 |
| kgmtp | ridge | published | raw+diff1 | 5 | 0.8811 | -0.0015 | 1 | 1 | 3 | 0.6250 |
| kgmtp | ridge | published | raw+hilbert | 5 | 0.8767 | -0.0060 | 1 | 0 | 4 | 0.6250 |
| kgmtp | ridge | published | raw+haar | 5 | 0.8742 | -0.0085 | 0 | 0 | 5 | 0.6250 |
| kgmtp | ridge | published | raw | 5 | 0.8729 | -0.0097 | 0 | 1 | 4 | 0.6250 |
| kgmtp | ridge | published | all | 5 | 0.8728 | -0.0099 | 1 | 0 | 4 | 0.6250 |
| kgmtp | ridge | published | raw+diff2 | 5 | 0.8696 | -0.0131 | 0 | 0 | 5 | 0.6250 |
| kgmtp | ridge | published | raw+envelope | 5 | 0.8691 | -0.0135 | 0 | 0 | 5 | 0.6250 |
| kgmtp | ridge | published | raw+ar | 5 | 0.8611 | -0.0216 | 0 | 0 | 5 | 0.6250 |
| kgmtp | ridge | published | raw+fft_abs | 5 | 0.8607 | -0.0220 | 0 | 0 | 5 | 0.6250 |
| kgmtp | ridge | published | raw+acf | 5 | 0.8604 | -0.0223 | 1 | 0 | 4 | 0.6250 |
| multirocket | ridge | published | raw | 5 | 0.8836 | 0.0010 | 1 | 2 | 2 | 1.0000 |
| multirocket | ridge | published | raw+diff1 | 5 | 0.8826 | 0.0000 | 0 | 5 | 0 |  |
| multirocket | ridge | published | raw+hilbert | 5 | 0.8822 | -0.0004 | 1 | 2 | 2 | 1.0000 |
| multirocket | ridge | published | raw+diff2 | 5 | 0.8785 | -0.0042 | 2 | 0 | 3 | 1.0000 |
| multirocket | ridge | published | raw+fft_abs | 5 | 0.8754 | -0.0072 | 1 | 0 | 4 | 1.0000 |
| multirocket | ridge | published | raw+envelope | 5 | 0.8750 | -0.0077 | 1 | 1 | 3 | 1.0000 |
| multirocket | ridge | published | all | 5 | 0.8741 | -0.0085 | 1 | 0 | 4 | 1.0000 |
| multirocket | ridge | published | raw+haar | 5 | 0.8711 | -0.0116 | 0 | 2 | 3 | 1.0000 |
| multirocket | ridge | published | raw+ar | 5 | 0.8556 | -0.0271 | 1 | 0 | 4 | 1.0000 |
| multirocket | ridge | published | raw+acf | 5 | 0.8532 | -0.0294 | 0 | 0 | 5 | 0.5625 |
| quant | extratrees | published | all | 5 | 0.8178 | -0.0363 | 0 | 0 | 5 | 0.6250 |
| quant | extratrees | published | raw+fft_abs | 5 | 0.7853 | -0.0688 | 0 | 0 | 5 | 0.6250 |
| quant | extratrees | published | raw+diff2 | 5 | 0.7847 | -0.0695 | 0 | 0 | 5 | 0.6250 |
| quant | extratrees | published | raw+hilbert | 5 | 0.7761 | -0.0780 | 0 | 0 | 5 | 0.6250 |
| quant | extratrees | published | raw+acf | 5 | 0.7710 | -0.0831 | 0 | 0 | 5 | 0.6250 |
| quant | extratrees | published | raw+diff1 | 5 | 0.7702 | -0.0839 | 0 | 0 | 5 | 0.6250 |
| quant | extratrees | published | raw | 5 | 0.7699 | -0.0842 | 0 | 0 | 5 | 0.6250 |
| quant | extratrees | published | raw+haar | 5 | 0.7696 | -0.0845 | 0 | 0 | 5 | 0.6250 |
| quant | extratrees | published | raw+envelope | 5 | 0.7650 | -0.0892 | 0 | 0 | 5 | 0.6250 |
| quant | extratrees | published | raw+ar | 5 | 0.7310 | -0.1231 | 0 | 0 | 5 | 0.6250 |
| quant | ridge | published | all | 5 | 0.7588 | -0.0628 | 0 | 0 | 5 | 0.6250 |
| quant | ridge | published | raw+acf | 5 | 0.7414 | -0.0803 | 0 | 0 | 5 | 0.6250 |
| quant | ridge | published | raw+diff1 | 5 | 0.7358 | -0.0858 | 0 | 1 | 4 | 0.6250 |
| quant | ridge | published | raw+hilbert | 5 | 0.7339 | -0.0877 | 0 | 0 | 5 | 0.6250 |
| quant | ridge | published | raw+haar | 5 | 0.7284 | -0.0933 | 0 | 0 | 5 | 0.6250 |
| quant | ridge | published | raw+diff2 | 5 | 0.7252 | -0.0965 | 0 | 0 | 5 | 0.6250 |
| quant | ridge | published | raw+envelope | 5 | 0.7239 | -0.0977 | 0 | 0 | 5 | 0.6250 |
| quant | ridge | published | raw | 5 | 0.7099 | -0.1118 | 0 | 1 | 4 | 0.6250 |
| quant | ridge | published | raw+fft_abs | 5 | 0.7081 | -0.1136 | 0 | 0 | 5 | 0.6250 |
| quant | ridge | published | raw+ar | 5 | 0.6905 | -0.1312 | 1 | 0 | 4 | 0.6250 |
| rdst | ridge_rdst | published | raw+diff1 | 5 | 0.8807 | 0.0065 | 4 | 0 | 1 | 1.0000 |
| rdst | ridge_rdst | published | all | 5 | 0.8765 | 0.0024 | 2 | 0 | 3 | 1.0000 |
| rdst | ridge_rdst | published | raw+diff2 | 5 | 0.8755 | 0.0013 | 2 | 0 | 3 | 1.0000 |
| rdst | ridge_rdst | published | raw | 5 | 0.8742 | 0.0000 | 0 | 5 | 0 |  |
| rdst | ridge_rdst | published | raw+envelope | 5 | 0.8686 | -0.0056 | 3 | 0 | 2 | 1.0000 |
| rdst | ridge_rdst | published | raw+haar | 5 | 0.8683 | -0.0059 | 2 | 1 | 2 | 1.0000 |
| rdst | ridge_rdst | published | raw+acf | 5 | 0.8668 | -0.0074 | 1 | 0 | 4 | 1.0000 |
| rdst | ridge_rdst | published | raw+hilbert | 5 | 0.8652 | -0.0089 | 1 | 2 | 2 | 1.0000 |
| rdst | ridge_rdst | published | raw+fft_abs | 5 | 0.8619 | -0.0123 | 1 | 0 | 4 | 1.0000 |
| rdst | ridge_rdst | published | raw+ar | 5 | 0.8615 | -0.0127 | 1 | 0 | 4 | 1.0000 |
| weasel2 | ridge_weasel | published | raw+diff1 | 5 | 0.8771 | 0.0052 | 4 | 0 | 1 | 1.0000 |
| weasel2 | ridge_weasel | published | raw+diff2 | 5 | 0.8710 | -0.0010 | 2 | 0 | 3 | 1.0000 |
| weasel2 | ridge_weasel | published | raw+haar | 5 | 0.8689 | -0.0030 | 3 | 0 | 2 | 1.0000 |
| weasel2 | ridge_weasel | published | raw+hilbert | 5 | 0.8662 | -0.0057 | 1 | 0 | 4 | 1.0000 |
| weasel2 | ridge_weasel | published | raw | 5 | 0.8661 | -0.0058 | 2 | 0 | 3 | 1.0000 |
| weasel2 | ridge_weasel | published | raw+fft_abs | 5 | 0.8646 | -0.0073 | 2 | 1 | 2 | 1.0000 |
| weasel2 | ridge_weasel | published | all | 5 | 0.8642 | -0.0077 | 0 | 0 | 5 | 0.6250 |
| weasel2 | ridge_weasel | published | raw+ar | 5 | 0.8635 | -0.0085 | 2 | 1 | 2 | 1.0000 |
| weasel2 | ridge_weasel | published | raw+acf | 5 | 0.8586 | -0.0133 | 2 | 0 | 3 | 1.0000 |
| weasel2 | ridge_weasel | published | raw+envelope | 5 | 0.8580 | -0.0140 | 2 | 0 | 3 | 1.0000 |
