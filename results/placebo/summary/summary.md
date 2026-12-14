# Summary: placebo

40 datasets, 5 resamples, 6 algorithms, 4800 result rows (0 errors). Metric: accuracy, averaged over resamples per dataset; deltas are in accuracy (0-1 scale).

## All comparisons

| algorithm | classifier | reference | arm | n_datasets | mean_arm | mean_delta | wins | draws | losses | p_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hydra | extratrees | raw | raw+raw#2@add | 40 | 0.8266 | 0.0014 | 22 | 4 | 14 | 0.0419 |
| hydra | ridge_hydra | raw | raw+raw#2@add | 40 | 0.8420 | 0.0012 | 21 | 5 | 14 | 0.1535 |
| kgmtp | extratrees | raw | raw+raw#2@add | 40 | 0.8382 | -0.0001 | 18 | 5 | 17 | 0.7158 |
| kgmtp | ridge | raw | raw+raw#2@add | 40 | 0.8482 | -0.0001 | 17 | 9 | 14 | 0.6951 |
| multirocket | extratrees | raw | raw+raw#2@add | 40 | 0.8322 | -0.0005 | 17 | 8 | 15 | 0.6603 |
| multirocket | ridge | raw | raw+raw#2@add | 40 | 0.8453 | -0.0005 | 13 | 8 | 19 | 0.2699 |
| quant | extratrees | raw | raw+raw#2@add | 40 | 0.7718 | -0.0003 | 22 | 4 | 14 | 0.5349 |
| quant | ridge | raw | raw+raw#2@add | 40 | 0.7449 | -0.0003 | 17 | 3 | 20 | 0.7117 |
| rdst | extratrees | raw | raw+raw#2@add | 40 | 0.8382 | 0.0007 | 18 | 5 | 17 | 0.6215 |
| rdst | ridge_rdst | raw | raw+raw#2@add | 40 | 0.8465 | 0.0010 | 21 | 11 | 8 | 0.0386 |
| weasel2 | extratrees | raw | raw+raw#2@add | 40 | 0.8150 | 0.0041 | 24 | 5 | 11 | 0.0015 |
| weasel2 | ridge_weasel | raw | raw+raw#2@add | 40 | 0.8289 | 0.0017 | 23 | 5 | 12 | 0.0275 |
| hydra | extratrees | raw+raw#2@add | raw | 40 | 0.8252 | -0.0014 | 14 | 4 | 22 | 0.0419 |
| hydra | ridge_hydra | raw+raw#2@add | raw | 40 | 0.8408 | -0.0012 | 14 | 5 | 21 | 0.1535 |
| kgmtp | extratrees | raw+raw#2@add | raw | 40 | 0.8383 | 0.0001 | 17 | 5 | 18 | 0.7158 |
| kgmtp | ridge | raw+raw#2@add | raw | 40 | 0.8483 | 0.0001 | 14 | 9 | 17 | 0.6951 |
| multirocket | extratrees | raw+raw#2@add | raw | 40 | 0.8327 | 0.0005 | 15 | 8 | 17 | 0.6603 |
| multirocket | ridge | raw+raw#2@add | raw | 40 | 0.8458 | 0.0005 | 19 | 8 | 13 | 0.2699 |
| quant | extratrees | raw+raw#2@add | raw | 40 | 0.7721 | 0.0003 | 14 | 4 | 22 | 0.5349 |
| quant | ridge | raw+raw#2@add | raw | 40 | 0.7452 | 0.0003 | 20 | 3 | 17 | 0.7117 |
| rdst | extratrees | raw+raw#2@add | raw | 40 | 0.8376 | -0.0007 | 17 | 5 | 18 | 0.6215 |
| rdst | ridge_rdst | raw+raw#2@add | raw | 40 | 0.8455 | -0.0010 | 8 | 11 | 21 | 0.0386 |
| weasel2 | extratrees | raw+raw#2@add | raw | 40 | 0.8109 | -0.0041 | 11 | 5 | 24 | 0.0015 |
| weasel2 | ridge_weasel | raw+raw#2@add | raw | 40 | 0.8272 | -0.0017 | 12 | 5 | 23 | 0.0275 |
