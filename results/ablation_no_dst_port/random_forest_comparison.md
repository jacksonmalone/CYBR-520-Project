# Random Forest: balanced vs unweighted (validation)

Declared before the full results. Precision and FPR are weighted.

| Class | Rows | Predicted bal / unw | Correct bal / unw | Precision bal / unw | Recall bal / unw | F1 bal / unw |
|---|---:|---:|---:|---:|---:|---:|
| BENIGN | 308,869 | 309,972 / 310,571 | 308,761 / 308,842 | 0.9998 / 0.9997 | 0.9997 / 0.9999 | 0.9997 / 0.9998 |
| Botnet Ares | 20,424 | 20,425 / 20,424 | 20,424 / 20,424 | 0.9990 / 1.0000 | 1.0000 / 1.0000 | 0.9995 / 1.0000 |
| DDoS-HOIC | 143,128 | 141,933 / 141,423 | 141,933 / 141,423 | 1.0000 / 1.0000 | 0.9917 / 0.9881 | 0.9958 / 0.9940 |
| DDoS-LOIC-HTTP | 38,775 | 38,775 / 38,775 | 38,775 / 38,775 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-LOIC-UDP | 259 | 260 / 260 | 259 / 259 | 0.9283 / 0.9283 | 1.0000 / 1.0000 | 0.9628 / 0.9628 |
| DoS GoldenEye | 2,346 | 2,346 / 2,346 | 2,346 / 2,346 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Hulk | 132,699 | 132,699 / 132,699 | 132,699 / 132,699 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Slowloris | 1,088 | 1,087 / 1,087 | 1,087 / 1,087 | 1.0000 / 1.0000 | 0.9991 / 0.9991 | 0.9995 / 0.9995 |
| Infiltration - Communication Victim Attacker | 31 | 26 / 26 | 26 / 26 | 1.0000 / 1.0000 | 0.8387 / 0.8387 | 0.9123 / 0.9123 |
| Infiltration - Dropbox Download | 7 | 5 / 5 | 5 / 5 | 1.0000 / 1.0000 | 0.7143 / 0.7143 | 0.8333 / 0.8333 |
| Infiltration - NMAP Portscan | 4,193 | 4,291 / 4,203 | 4,185 / 4,177 | 0.6638 / 0.8893 | 0.9981 / 0.9962 | 0.7973 / 0.9397 |
| SSH-BruteForce | 13,096 | 13,096 / 13,096 | 13,096 / 13,096 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 34 / 34 | 34 / 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

| Measure | Balanced | Unweighted |
|---|---:|---:|
| Macro-F1 | 0.9616 | 0.9724 |
| Benign false-positive rate (argmax) | 0.000350 | 0.000087 |
| Benign false-positive rows (argmax) | 108 | 27 |
| Missed attack rows (argmax) | 1,211 | 1,729 |
| Binary recall (argmax) | 0.996599 | 0.995144 |
| Binary precision (argmax) | 0.993950 | 0.998478 |
| Binary PR-AUC | 0.999546 | 0.999840 |
| Recall at FPR <= 0.1% | 0.999972 | 0.999972 |
| Achieved FPR at FPR <= 0.1% | 0.000965 | 0.000958 |
| Threshold at FPR <= 0.1% | 0.200000 | 0.070000 |
| Recall at FPR <= 1.0% | 0.999994 | 0.999986 |
| Achieved FPR at FPR <= 1.0% | 0.008858 | 0.008224 |
| Threshold at FPR <= 1.0% | 0.020000 | 0.010000 |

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
| Infiltration - Communication Victim Attacker | 31 | 0.8710 / 0.9032 | 1.0000 / 1.0000 |
| Infiltration - Dropbox Download | 7 | 0.7143 / 0.8571 | 0.8571 / 0.8571 |
| Infiltration - NMAP Portscan | 4,193 | 0.9990 / 0.9986 | 0.9998 / 0.9990 |
| SSH-BruteForce | 13,096 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

Thresholds were chosen on this same validation set. These recall values are not final estimates.
