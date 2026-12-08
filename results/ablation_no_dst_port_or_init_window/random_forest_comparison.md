# Random Forest: balanced vs unweighted (validation)

Declared before the full results. Precision and FPR are weighted.

| Class | Rows | Predicted bal / unw | Correct bal / unw | Precision bal / unw | Recall bal / unw | F1 bal / unw |
|---|---:|---:|---:|---:|---:|---:|
| BENIGN | 308,869 | 310,470 / 315,646 | 308,750 / 308,827 | 0.9997 / 0.9989 | 0.9996 / 0.9999 | 0.9997 / 0.9994 |
| Botnet Ares | 20,424 | 20,425 / 20,425 | 20,424 / 20,424 | 0.9990 / 0.9990 | 1.0000 / 1.0000 | 0.9995 / 0.9995 |
| DDoS-HOIC | 143,128 | 141,424 / 136,333 | 141,424 / 136,333 | 1.0000 / 1.0000 | 0.9881 / 0.9525 | 0.9940 / 0.9757 |
| DDoS-LOIC-HTTP | 38,775 | 38,775 / 38,775 | 38,775 / 38,775 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-LOIC-UDP | 259 | 260 / 260 | 259 / 259 | 0.9283 / 0.9283 | 1.0000 / 1.0000 | 0.9628 / 0.9628 |
| DoS GoldenEye | 2,346 | 2,346 / 2,346 | 2,346 / 2,346 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Hulk | 132,699 | 132,699 / 132,699 | 132,699 / 132,699 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Slowloris | 1,088 | 1,087 / 1,087 | 1,087 / 1,087 | 1.0000 / 1.0000 | 0.9991 / 0.9991 | 0.9995 / 0.9995 |
| Infiltration - Communication Victim Attacker | 31 | 26 / 26 | 26 / 26 | 1.0000 / 1.0000 | 0.8387 / 0.8387 | 0.9123 / 0.9123 |
| Infiltration - Dropbox Download | 7 | 5 / 5 | 5 / 5 | 1.0000 / 1.0000 | 0.7143 / 0.7143 | 0.8333 / 0.8333 |
| Infiltration - NMAP Portscan | 4,193 | 4,302 / 4,217 | 4,185 / 4,177 | 0.6414 / 0.8393 | 0.9981 / 0.9962 | 0.7809 / 0.9110 |
| SSH-BruteForce | 13,096 | 13,096 / 13,096 | 13,096 / 13,096 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 34 / 34 | 34 / 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

| Measure | Balanced | Unweighted |
|---|---:|---:|
| Macro-F1 | 0.9602 | 0.9687 |
| Benign false-positive rate (argmax) | 0.000385 | 0.000136 |
| Benign false-positive rows (argmax) | 119 | 42 |
| Missed attack rows (argmax) | 1,720 | 6,819 |
| Binary recall (argmax) | 0.995170 | 0.980850 |
| Binary precision (argmax) | 0.993329 | 0.997601 |
| Binary PR-AUC | 0.999424 | 0.999800 |
| Recall at FPR <= 0.1% | 0.999969 | 0.999963 |
| Achieved FPR at FPR <= 0.1% | 0.000997 | 0.000965 |
| Threshold at FPR <= 0.1% | 0.210000 | 0.080000 |
| Recall at FPR <= 1.0% | 0.999992 | 0.999980 |
| Achieved FPR at FPR <= 1.0% | 0.009337 | 0.004597 |
| Threshold at FPR <= 1.0% | 0.010000 | 0.010000 |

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
| Infiltration - Communication Victim Attacker | 31 | 0.8710 / 0.9032 | 1.0000 / 0.9677 |
| Infiltration - Dropbox Download | 7 | 0.7143 / 0.7143 | 0.7143 / 0.7143 |
| Infiltration - NMAP Portscan | 4,193 | 0.9988 / 0.9981 | 0.9998 / 0.9990 |
| SSH-BruteForce | 13,096 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

Thresholds were chosen on this same validation set. These recall values are not final estimates.
