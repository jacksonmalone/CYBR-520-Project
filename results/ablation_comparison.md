# Feature ablations vs primary (validation)

Same split, seed and settings; only the listed columns are removed. FPR and precision are weighted.

- `primary`: drops nothing
- `ablation_no_dst_port`: drops Dst Port
- `ablation_no_init_window`: drops FWD Init Win Bytes, Bwd Init Win Bytes
- `ablation_no_dst_port_or_init_window`: drops Dst Port, FWD Init Win Bytes, Bwd Init Win Bytes

## logistic_regression

| Run | Macro-F1 | Binary recall | Benign FPR | FP rows | Missed attack rows | PR-AUC | Recall @ FPR<=0.1% |
|---|---:|---:|---:|---:|---:|---:|---:|
| primary | 0.6861 | 0.9996 | 0.085544 | 26,422 | 153 | 0.9714 | 0.8979 |
| ablation_no_dst_port | 0.6712 | 0.9996 | 0.087691 | 27,085 | 127 | 0.9649 | 0.8992 |
| ablation_no_init_window | 0.6848 | 0.9996 | 0.094775 | 29,273 | 148 | 0.9294 | 0.4225 |
| ablation_no_dst_port_or_init_window | 0.6672 | 0.9985 | 0.099670 | 30,785 | 528 | 0.9158 | 0.3845 |

### logistic_regression: F1 by class

| Class | primary | ablation_no_dst_port | ablation_no_init_window | ablation_no_dst_port_or_init_window |
|---|---:|---:|---:|---:|
| BENIGN | 0.9553 | 0.9541 | 0.9502 | 0.9475 |
| Botnet Ares | 0.9653 | 0.8926 | 0.9369 | 0.9009 |
| DDoS-HOIC | 1.0000 | 0.9999 | 0.9931 | 0.9946 |
| DDoS-LOIC-HTTP | 0.9992 | 0.9979 | 0.9997 | 0.9949 |
| DDoS-LOIC-UDP | 1.0000 | 0.9628 | 1.0000 | 0.9628 |
| DoS GoldenEye | 0.9822 | 0.9874 | 0.9822 | 0.9063 |
| DoS Hulk | 0.9983 | 0.9983 | 0.9983 | 0.9987 |
| DoS Slowloris | 0.9450 | 0.9050 | 0.9533 | 0.9288 |
| Infiltration - Communication Victim Attacker | 0.0526 | 0.0132 | 0.0651 | 0.0221 |
| Infiltration - Dropbox Download | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| Infiltration - NMAP Portscan | 0.0416 | 0.0386 | 0.0438 | 0.0392 |
| SSH-BruteForce | 0.9718 | 0.9704 | 0.9732 | 0.9740 |
| Web Attack | 0.0078 | 0.0051 | 0.0060 | 0.0039 |

## random_forest_balanced

| Run | Macro-F1 | Binary recall | Benign FPR | FP rows | Missed attack rows | PR-AUC | Recall @ FPR<=0.1% |
|---|---:|---:|---:|---:|---:|---:|---:|
| primary | 0.9766 | 0.9952 | 0.000039 | 12 | 1,699 | 0.9999 | 1.0000 |
| ablation_no_dst_port | 0.9616 | 0.9966 | 0.000350 | 108 | 1,211 | 0.9995 | 1.0000 |
| ablation_no_init_window | 0.9744 | 0.9951 | 0.000081 | 25 | 1,727 | 0.9997 | 1.0000 |
| ablation_no_dst_port_or_init_window | 0.9602 | 0.9952 | 0.000385 | 119 | 1,720 | 0.9994 | 1.0000 |

### random_forest_balanced: F1 by class

| Class | primary | ablation_no_dst_port | ablation_no_init_window | ablation_no_dst_port_or_init_window |
|---|---:|---:|---:|---:|
| BENIGN | 0.9998 | 0.9997 | 0.9998 | 0.9997 |
| Botnet Ares | 1.0000 | 0.9995 | 1.0000 | 0.9995 |
| DDoS-HOIC | 0.9941 | 0.9958 | 0.9940 | 0.9940 |
| DDoS-LOIC-HTTP | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| DDoS-LOIC-UDP | 0.9628 | 0.9628 | 0.9628 | 0.9628 |
| DoS GoldenEye | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| DoS Hulk | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| DoS Slowloris | 1.0000 | 0.9995 | 1.0000 | 0.9995 |
| Infiltration - Communication Victim Attacker | 0.9310 | 0.9123 | 0.9310 | 0.9123 |
| Infiltration - Dropbox Download | 0.8333 | 0.8333 | 0.8333 | 0.8333 |
| Infiltration - NMAP Portscan | 0.9744 | 0.7973 | 0.9459 | 0.7809 |
| SSH-BruteForce | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| Web Attack | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

## random_forest_unweighted

| Run | Macro-F1 | Binary recall | Benign FPR | FP rows | Missed attack rows | PR-AUC | Recall @ FPR<=0.1% |
|---|---:|---:|---:|---:|---:|---:|---:|
| primary | 0.9801 | 0.9952 | 0.000023 | 7 | 1,699 | 0.9999 | 1.0000 |
| ablation_no_dst_port | 0.9724 | 0.9951 | 0.000087 | 27 | 1,729 | 0.9998 | 1.0000 |
| ablation_no_init_window | 0.9760 | 0.9809 | 0.000045 | 14 | 6,785 | 1.0000 | 1.0000 |
| ablation_no_dst_port_or_init_window | 0.9687 | 0.9808 | 0.000136 | 42 | 6,819 | 0.9998 | 1.0000 |

### random_forest_unweighted: F1 by class

| Class | primary | ablation_no_dst_port | ablation_no_init_window | ablation_no_dst_port_or_init_window |
|---|---:|---:|---:|---:|
| BENIGN | 0.9999 | 0.9998 | 0.9994 | 0.9994 |
| Botnet Ares | 1.0000 | 1.0000 | 1.0000 | 0.9995 |
| DDoS-HOIC | 0.9941 | 0.9940 | 0.9758 | 0.9757 |
| DDoS-LOIC-HTTP | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| DDoS-LOIC-UDP | 1.0000 | 0.9628 | 1.0000 | 0.9628 |
| DoS GoldenEye | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| DoS Hulk | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| DoS Slowloris | 0.9995 | 0.9995 | 0.9995 | 0.9995 |
| Infiltration - Communication Victim Attacker | 0.9310 | 0.9123 | 0.9123 | 0.9123 |
| Infiltration - Dropbox Download | 0.8333 | 0.8333 | 0.8333 | 0.8333 |
| Infiltration - NMAP Portscan | 0.9835 | 0.9397 | 0.9677 | 0.9110 |
| SSH-BruteForce | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| Web Attack | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

Thresholds were chosen on this same validation set. These recall values are not final estimates.
