# Sensitivity analysis: 0-second gap vs 60-second gap (validation)

The same trained models (results/primary/models) score both validation sets. Only the purge gap differs. FPR and precision are weighted.

## Validation rows by class

| Class | 60 s gap | 0 s gap | Added |
|---|---:|---:|---:|
| BENIGN | 308,869 | 312,722 | +3,853 |
| Botnet Ares | 20,424 | 21,438 | +1,014 |
| DDoS-HOIC | 143,128 | 162,344 | +19,216 |
| DDoS-LOIC-HTTP | 38,775 | 43,399 | +4,624 |
| DDoS-LOIC-UDP | 259 | 380 | +121 |
| DoS GoldenEye | 2,346 | 3,384 | +1,038 |
| DoS Hulk | 132,699 | 270,474 | +137,775 |
| DoS Slowloris | 1,088 | 1,274 | +186 |
| Infiltration - Communication Victim Attacker | 31 | 31 | +0 |
| Infiltration - Dropbox Download | 7 | 13 | +6 |
| Infiltration - NMAP Portscan | 4,193 | 7,732 | +3,539 |
| SSH-BruteForce | 13,096 | 14,130 | +1,034 |
| Web Attack | 34 | 41 | +7 |

## logistic_regression

| Measure | 60 s gap | 0 s gap | Change |
|---|---:|---:|---:|
| Macro-F1 | 0.6861 | 0.6899 | +0.0038 |
| Binary recall | 0.9996 | 0.9995 | -0.0000 |
| Binary precision | 0.4025 | 0.4945 | +0.0921 |
| Benign FPR | 0.085544 | 0.085696 | +0.000152 |
| PR-AUC | 0.9714 | 0.9797 | +0.0083 |
| Recall @ FPR<=0.1% | 0.8979 | 0.9191 | +0.0213 |

| Class | F1 60 s | F1 0 s | Change |
|---|---:|---:|---:|
| BENIGN | 0.9553 | 0.9552 | -0.0001 |
| Botnet Ares | 0.9653 | 0.9669 | +0.0016 |
| DDoS-HOIC | 1.0000 | 1.0000 | +0.0000 |
| DDoS-LOIC-HTTP | 0.9992 | 0.9993 | +0.0001 |
| DDoS-LOIC-UDP | 1.0000 | 1.0000 | +0.0000 |
| DoS GoldenEye | 0.9822 | 0.9876 | +0.0054 |
| DoS Hulk | 0.9983 | 0.9992 | +0.0009 |
| DoS Slowloris | 0.9450 | 0.9523 | +0.0073 |
| Infiltration - Communication Victim Attacker | 0.0526 | 0.0526 | -0.0000 |
| Infiltration - Dropbox Download | 0.0000 | 0.0001 | +0.0000 |
| Infiltration - NMAP Portscan | 0.0416 | 0.0725 | +0.0310 |
| SSH-BruteForce | 0.9718 | 0.9738 | +0.0020 |
| Web Attack | 0.0078 | 0.0093 | +0.0015 |

## random_forest_balanced

| Measure | 60 s gap | 0 s gap | Change |
|---|---:|---:|---:|
| Macro-F1 | 0.9766 | 0.9729 | -0.0037 |
| Binary recall | 0.9952 | 0.9968 | +0.0015 |
| Binary precision | 0.9993 | 0.9995 | +0.0002 |
| Benign FPR | 0.000039 | 0.000038 | -0.000000 |
| PR-AUC | 0.9999 | 0.9999 | +0.0000 |
| Recall @ FPR<=0.1% | 1.0000 | 1.0000 | -0.0000 |

| Class | F1 60 s | F1 0 s | Change |
|---|---:|---:|---:|
| BENIGN | 0.9998 | 0.9998 | +0.0000 |
| Botnet Ares | 1.0000 | 1.0000 | +0.0000 |
| DDoS-HOIC | 0.9941 | 0.9948 | +0.0007 |
| DDoS-LOIC-HTTP | 1.0000 | 1.0000 | +0.0000 |
| DDoS-LOIC-UDP | 0.9628 | 0.9744 | +0.0115 |
| DoS GoldenEye | 1.0000 | 1.0000 | +0.0000 |
| DoS Hulk | 1.0000 | 1.0000 | +0.0000 |
| DoS Slowloris | 1.0000 | 1.0000 | +0.0000 |
| Infiltration - Communication Victim Attacker | 0.9310 | 0.9310 | +0.0000 |
| Infiltration - Dropbox Download | 0.8333 | 0.7619 | -0.0714 |
| Infiltration - NMAP Portscan | 0.9744 | 0.9860 | +0.0115 |
| SSH-BruteForce | 1.0000 | 1.0000 | +0.0000 |
| Web Attack | 1.0000 | 1.0000 | +0.0000 |

## random_forest_unweighted

| Measure | 60 s gap | 0 s gap | Change |
|---|---:|---:|---:|
| Macro-F1 | 0.9801 | 0.9652 | -0.0149 |
| Binary recall | 0.9952 | 0.9968 | +0.0015 |
| Binary precision | 0.9996 | 0.9997 | +0.0001 |
| Benign FPR | 0.000023 | 0.000022 | -0.000000 |
| PR-AUC | 0.9999 | 0.9999 | +0.0000 |
| Recall @ FPR<=0.1% | 1.0000 | 1.0000 | -0.0000 |

| Class | F1 60 s | F1 0 s | Change |
|---|---:|---:|---:|
| BENIGN | 0.9999 | 0.9999 | +0.0000 |
| Botnet Ares | 1.0000 | 1.0000 | +0.0000 |
| DDoS-HOIC | 0.9941 | 0.9948 | +0.0007 |
| DDoS-LOIC-HTTP | 1.0000 | 1.0000 | +0.0000 |
| DDoS-LOIC-UDP | 1.0000 | 1.0000 | +0.0000 |
| DoS GoldenEye | 1.0000 | 1.0000 | +0.0000 |
| DoS Hulk | 1.0000 | 1.0000 | +0.0000 |
| DoS Slowloris | 0.9995 | 0.9996 | +0.0001 |
| Infiltration - Communication Victim Attacker | 0.9310 | 0.9310 | +0.0000 |
| Infiltration - Dropbox Download | 0.8333 | 0.6316 | -0.2018 |
| Infiltration - NMAP Portscan | 0.9835 | 0.9910 | +0.0075 |
| SSH-BruteForce | 1.0000 | 1.0000 | +0.0000 |
| Web Attack | 1.0000 | 1.0000 | +0.0000 |

Thresholds were chosen on this same validation set. These recall values are not final estimates.
