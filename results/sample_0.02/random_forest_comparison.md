# Random Forest: balanced vs unweighted (validation)

Declared before the full results. Precision and FPR are weighted.

| Class | Rows | Predicted bal / unw | Correct bal / unw | Precision bal / unw | Recall bal / unw | F1 bal / unw |
|---|---:|---:|---:|---:|---:|---:|
| BENIGN | 6,178 | 6,223 / 6,223 | 6,178 / 6,178 | 0.9997 / 0.9998 | 1.0000 / 1.0000 | 0.9999 / 0.9999 |
| Botnet Ares | 409 | 409 / 409 | 409 / 409 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-HOIC | 2,863 | 2,830 / 2,834 | 2,830 / 2,834 | 1.0000 / 1.0000 | 0.9885 / 0.9899 | 0.9942 / 0.9949 |
| DDoS-LOIC-HTTP | 776 | 776 / 776 | 776 / 776 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-LOIC-UDP | 20 | 20 / 20 | 20 / 20 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS GoldenEye | 47 | 47 / 47 | 47 / 47 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Hulk | 2,654 | 2,654 / 2,654 | 2,654 / 2,654 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Slowloris | 22 | 22 / 22 | 22 / 22 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Infiltration - Communication Victim Attacker | 20 | 15 / 12 | 15 / 12 | 1.0000 / 1.0000 | 0.7500 / 0.6000 | 0.8571 / 0.7500 |
| Infiltration - Dropbox Download | 7 | 0 / 0 | 0 / 0 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| Infiltration - NMAP Portscan | 84 | 84 / 83 | 84 / 83 | 1.0000 / 1.0000 | 1.0000 / 0.9881 | 1.0000 / 0.9940 |
| SSH-BruteForce | 262 | 262 / 262 | 262 / 262 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 34 / 34 | 34 / 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

| Measure | Balanced | Unweighted |
|---|---:|---:|
| Macro-F1 | 0.9116 | 0.9030 |
| Benign false-positive rate (argmax) | 0.000000 | 0.000000 |
| Benign false-positive rows (argmax) | 0 | 0 |
| Missed attack rows (argmax) | 45 | 45 |
| Binary recall (argmax) | 0.993748 | 0.993748 |
| Binary precision (argmax) | 1.000000 | 1.000000 |
| Binary PR-AUC | 0.999963 | 0.999996 |
| Recall at FPR <= 0.1% | 0.999028 | 0.999305 |
| Achieved FPR at FPR <= 0.1% | 0.000647 | 0.000971 |
| Threshold at FPR <= 0.1% | 0.390000 | 0.210000 |
| Recall at FPR <= 1.0% | 0.999861 | 0.999861 |
| Achieved FPR at FPR <= 1.0% | 0.009388 | 0.008417 |
| Threshold at FPR <= 1.0% | 0.220000 | 0.110000 |

## Recall by class at fixed false-positive rate

| Class | Rows | 0.1% bal / unw | 1% bal / unw |
|---|---:|---:|---:|
| Botnet Ares | 409 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-HOIC | 2,863 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-LOIC-HTTP | 776 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-LOIC-UDP | 20 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS GoldenEye | 47 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Hulk | 2,654 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Slowloris | 22 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Infiltration - Communication Victim Attacker | 20 | 0.8500 / 0.8500 | 1.0000 / 1.0000 |
| Infiltration - Dropbox Download | 7 | 0.4286 / 0.7143 | 0.8571 / 0.8571 |
| Infiltration - NMAP Portscan | 84 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| SSH-BruteForce | 262 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

Thresholds were chosen on this same validation set. These recall values are not final estimates.
