# Random Forest: balanced vs unweighted (validation)

Declared before the full results. Precision and FPR are weighted.

| Class | Rows | Predicted bal / unw | Correct bal / unw | Precision bal / unw | Recall bal / unw | F1 bal / unw |
|---|---:|---:|---:|---:|---:|---:|
| BENIGN | 308,869 | 310,556 / 310,561 | 308,857 / 308,862 | 0.9997 / 0.9997 | 1.0000 / 1.0000 | 0.9998 / 0.9999 |
| Botnet Ares | 20,424 | 20,424 / 20,424 | 20,424 / 20,424 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-HOIC | 143,128 | 141,435 / 141,437 | 141,435 / 141,437 | 1.0000 / 1.0000 | 0.9882 / 0.9882 | 0.9941 / 0.9941 |
| DDoS-LOIC-HTTP | 38,775 | 38,775 / 38,775 | 38,775 / 38,775 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DDoS-LOIC-UDP | 259 | 260 / 259 | 259 / 259 | 0.9283 / 1.0000 | 1.0000 / 1.0000 | 0.9628 / 1.0000 |
| DoS GoldenEye | 2,346 | 2,346 / 2,346 | 2,346 / 2,346 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Hulk | 132,699 | 132,699 / 132,699 | 132,699 / 132,699 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| DoS Slowloris | 1,088 | 1,088 / 1,087 | 1,088 / 1,087 | 1.0000 / 1.0000 | 1.0000 / 0.9991 | 1.0000 / 0.9995 |
| Infiltration - Communication Victim Attacker | 31 | 27 / 27 | 27 / 27 | 1.0000 / 1.0000 | 0.8710 / 0.8710 | 0.9310 / 0.9310 |
| Infiltration - Dropbox Download | 7 | 5 / 5 | 5 / 5 | 1.0000 / 1.0000 | 0.7143 / 0.7143 | 0.8333 / 0.8333 |
| Infiltration - NMAP Portscan | 4,193 | 4,204 / 4,199 | 4,193 / 4,192 | 0.9501 / 0.9677 | 1.0000 / 0.9998 | 0.9744 / 0.9835 |
| SSH-BruteForce | 13,096 | 13,096 / 13,096 | 13,096 / 13,096 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 34 / 34 | 34 / 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

| Measure | Balanced | Unweighted |
|---|---:|---:|
| Macro-F1 | 0.9766 | 0.9801 |
| Benign false-positive rate (argmax) | 0.000039 | 0.000023 |
| Benign false-positive rows (argmax) | 12 | 7 |
| Missed attack rows (argmax) | 1,699 | 1,699 |
| Binary recall (argmax) | 0.995229 | 0.995229 |
| Binary precision (argmax) | 0.999323 | 0.999605 |
| Binary PR-AUC | 0.999870 | 0.999877 |
| Recall at FPR <= 0.1% | 0.999997 | 0.999997 |
| Achieved FPR at FPR <= 0.1% | 0.000991 | 0.000767 |
| Threshold at FPR <= 0.1% | 0.090000 | 0.060000 |
| Recall at FPR <= 1.0% | 0.999997 | 0.999997 |
| Achieved FPR at FPR <= 1.0% | 0.007942 | 0.006929 |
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
| Infiltration - Communication Victim Attacker | 31 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Infiltration - Dropbox Download | 7 | 0.8571 / 0.8571 | 0.8571 / 0.8571 |
| Infiltration - NMAP Portscan | 4,193 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| SSH-BruteForce | 13,096 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| Web Attack | 34 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |

Thresholds were chosen on this same validation set. These recall values are not final estimates.
