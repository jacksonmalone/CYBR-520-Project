# Random Forest: balanced vs unweighted (validation)

Declared before the full results. Precision and FPR are weighted.

| Class | Rows | Predicted bal / unw | Correct bal / unw | Precision bal / unw | Recall bal / unw | F1 bal / unw |
|---|---:|---:|---:|---:|---:|---:|
| BENIGN | 308,869 | 310,571 / 315,640 | 308,844 / 308,855 | 0.9997 / 0.9989 | 0.9999 / 1.0000 | 0.9998 / 0.9994 |
| Botnet Ares | 20,424 | 20,424 / 20,424 | 20,424 / 20,424 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-HOIC | 143,128 | 141,407 / 136,351 | 141,407 / 136,351 | 1.0000 / 1.0000 | 0.9880 / 0.9527 | 0.9940 / 0.9758 |
| DDoS-LOIC-HTTP | 38,775 | 38,775 / 38,775 | 38,775 / 38,775 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-LOIC-UDP | 259 | 260 / 259 | 259 / 259 | 0.9283 / 1.0000 | 1.0000 / 1.0000 | 0.9628 / 1.0000 |
| DoS GoldenEye | 2,346 | 2,346 / 2,346 | 2,346 / 2,346 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Hulk | 132,699 | 132,699 / 132,699 | 132,699 / 132,699 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Slowloris | 1,088 | 1,088 / 1,087 | 1,088 / 1,087 | 1.0000 / 1.0000 | 1.0000 / 0.9991 | 1.0000 / 0.9995 |
| Infiltration - Communication Victim Attacker | 31 | 27 / 26 | 27 / 26 | 1.0000 / 1.0000 | 0.8710 / 0.8387 | 0.9310 / 0.9123 |
| Infiltration - Dropbox Download | 7 | 5 / 5 | 5 / 5 | 1.0000 / 1.0000 | 0.7143 / 0.7143 | 0.8333 / 0.8333 |
| Infiltration - NMAP Portscan | 4,193 | 4,217 / 4,207 | 4,193 / 4,193 | 0.8973 / 0.9374 | 1.0000 / 1.0000 | 0.9459 / 0.9677 |
| SSH-BruteForce | 13,096 | 13,096 / 13,096 | 13,096 / 13,096 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 34 / 34 | 34 / 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

| Measure | Balanced | Unweighted |
|---|---:|---:|
| Macro-F1 | 0.9744 | 0.9760 |
| Benign false-positive rate (argmax) | 0.000081 | 0.000045 |
| Benign false-positive rows (argmax) | 25 | 14 |
| Missed attack rows (argmax) | 1,727 | 6,785 |
| Binary recall (argmax) | 0.995150 | 0.980945 |
| Binary precision (argmax) | 0.998591 | 0.999199 |
| Binary PR-AUC | 0.999674 | 0.999964 |
| Recall at FPR <= 0.1% | 0.999994 | 0.999994 |
| Achieved FPR at FPR <= 0.1% | 0.000932 | 0.000829 |
| Threshold at FPR <= 0.1% | 0.110000 | 0.060000 |
| Recall at FPR <= 1.0% | 0.999997 | 0.999997 |
| Achieved FPR at FPR <= 1.0% | 0.009771 | 0.004170 |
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
| Infiltration - Communication Victim Attacker | 31 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Infiltration - Dropbox Download | 7 | 0.7143 / 0.7143 | 0.8571 / 0.8571 |
| Infiltration - NMAP Portscan | 4,193 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| SSH-BruteForce | 13,096 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

Thresholds were chosen on this same validation set. These recall values are not final estimates.
