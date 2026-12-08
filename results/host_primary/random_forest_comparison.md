# Random Forest: balanced vs unweighted (validation)

Declared before the full results. Precision and FPR are weighted.

| Class | Rows | Predicted bal / unw | Correct bal / unw | Precision bal / unw | Recall bal / unw | F1 bal / unw |
|---|---:|---:|---:|---:|---:|---:|
| BENIGN | 308,869 | 309,736 / 308,997 | 308,866 / 308,869 | 0.9999 / 1.0000 | 1.0000 / 1.0000 | 0.9999 / 1.0000 |
| Botnet Ares | 20,424 | 20,424 / 20,424 | 20,424 / 20,424 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-HOIC | 143,128 | 142,268 / 143,008 | 142,268 / 143,008 | 1.0000 / 1.0000 | 0.9940 / 0.9992 | 0.9970 / 0.9996 |
| DDoS-LOIC-HTTP | 38,775 | 38,775 / 38,775 | 38,775 / 38,775 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-LOIC-UDP | 259 | 260 / 259 | 259 / 259 | 0.9283 / 1.0000 | 1.0000 / 1.0000 | 0.9628 / 1.0000 |
| DoS GoldenEye | 2,346 | 2,346 / 2,346 | 2,346 / 2,346 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Hulk | 132,699 | 132,699 / 132,699 | 132,699 / 132,699 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Slowloris | 1,088 | 1,088 / 1,088 | 1,088 / 1,088 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Infiltration - Communication Victim Attacker | 31 | 27 / 25 | 27 / 25 | 1.0000 / 1.0000 | 0.8710 / 0.8065 | 0.9310 / 0.8929 |
| Infiltration - Dropbox Download | 7 | 1 / 5 | 1 / 5 | 1.0000 / 1.0000 | 0.1429 / 0.7143 | 0.2500 / 0.8333 |
| Infiltration - NMAP Portscan | 4,193 | 4,195 / 4,193 | 4,193 / 4,193 | 0.9906 / 1.0000 | 1.0000 / 1.0000 | 0.9953 / 1.0000 |
| SSH-BruteForce | 13,096 | 13,096 / 13,096 | 13,096 / 13,096 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 34 / 34 | 34 / 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

| Measure | Balanced | Unweighted |
|---|---:|---:|
| Macro-F1 | 0.9335 | 0.9789 |
| Benign false-positive rate (argmax) | 0.000010 | 0.000000 |
| Benign false-positive rows (argmax) | 3 | 0 |
| Missed attack rows (argmax) | 870 | 128 |
| Binary recall (argmax) | 0.997557 | 0.999641 |
| Binary precision (argmax) | 0.999831 | 1.000000 |
| Binary PR-AUC | 0.999999 | 0.999999 |
| Recall at FPR <= 0.1% | 0.999983 | 0.999992 |
| Achieved FPR at FPR <= 0.1% | 0.000774 | 0.000411 |
| Threshold at FPR <= 0.1% | 0.320000 | 0.220000 |
| Recall at FPR <= 1.0% | 0.999997 | 0.999997 |
| Achieved FPR at FPR <= 1.0% | 0.008903 | 0.009532 |
| Threshold at FPR <= 1.0% | 0.030000 | 0.010000 |

## Recall by class at fixed false-positive rate

| Class | Rows | 0.1% bal / unw | 1% bal / unw |
|---|---:|---:|---:|
| Botnet Ares | 20,424 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-HOIC | 143,128 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-LOIC-HTTP | 38,775 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-LOIC-UDP | 259 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS GoldenEye | 2,346 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Hulk | 132,699 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Slowloris | 1,088 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Infiltration - Communication Victim Attacker | 31 | 0.9032 / 0.9677 | 1.0000 / 1.0000 |
| Infiltration - Dropbox Download | 7 | 0.5714 / 0.7143 | 0.8571 / 0.8571 |
| Infiltration - NMAP Portscan | 4,193 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| SSH-BruteForce | 13,096 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

Thresholds were chosen on this same validation set. These recall values are not final estimates.
