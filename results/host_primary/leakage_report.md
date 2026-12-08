# Checks on near-perfect classes (train and validation only)

Classes with F1 >= 0.99 in at least one model.
Forward means sent by the host that started the flow, which is not always the attacker.
Impute-filled values are included.

## BENIGN

- Near-perfect in: logistic_regression, random_forest_balanced, random_forest_unweighted
- Validation rows: 308,869
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| pair_flows_60s | not direction-specific | 0.9985 | 0.9962 | 0.9973 |
| Total Length of Bwd Packet | backward | 0.9957 | 0.9987 | 0.9972 |
| Bwd Packet Length Max | backward | 0.9957 | 0.9979 | 0.9968 |
| Packet Length Max | not direction-specific | 0.9957 | 0.9978 | 0.9968 |
| Bwd Init Win Bytes | backward | 0.9991 | 0.9926 | 0.9958 |
| Bwd Packet Length Std | backward | 0.9896 | 1.0000 | 0.9948 |
| Bwd Packet Length Mean | backward | 0.9896 | 0.9994 | 0.9945 |
| Bwd Segment Size Avg | backward | 0.9896 | 0.9994 | 0.9945 |

### Top features

- **single feature:** pair_flows_60s, Total Length of Bwd Packet, Bwd Packet Length Max, Packet Length Max, Bwd Init Win Bytes
- **random_forest_balanced permutation:** FWD Init Win Bytes, src_unique_dst_port_60s, src_rst_syn_ratio_60s, Fwd Seg Size Min, pair_flows_60s
- **random_forest_unweighted permutation:** FWD Init Win Bytes, pair_flows_60s, src_rst_syn_ratio_60s, src_unique_dst_port_60s, dst_unique_src_60s
- **logistic_regression coefficient:** src_unique_dst_port_60s, dst_unique_src_60s, src_flows_60s, pair_flows_60s, Bwd Init Win Bytes

### BENIGN: distribution of pair_flows_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 1 | 1 | 1 | 2 | 10 | 222 | 1981 | 0.0% |
| **BENIGN** | validation | 308,869 | 1 | 1 | 1 | 2 | 9 | 195 | 640 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 30 | 30 | 30 | 123 | 126 | 129 | 0.0% |
| Botnet Ares | validation | 20,424 | 28 | 30 | 30 | 30 | 30 | 125 | 129 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 758 | 2121 | 2388 | 2397 | 2400 | 2404 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1447 | 1503 | 1663 | 1842 | 1879 | 1937 | 1969 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 203 | 461 | 463 | 465 | 470 | 731 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 430 | 437 | 461 | 463 | 465 | 469 | 471 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DoS GoldenEye | train | 15,792 | 180 | 285 | 1528 | 1762.5 | 1979.25 | 2454.09 | 2601 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1401 | 1420 | 1591 | 1687.5 | 1816.75 | 2207.55 | 2231 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 12623.1 | 138340 | 139906 | 141538 | 144436 | 146035 | 0.0% |
| DoS Hulk | validation | 132,699 | 136533 | 136594 | 137086 | 137372 | 137876 | 138518 | 138591 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 60.42 | 196 | 260 | 322 | 469 | 561 | 0.0% |
| DoS Slowloris | validation | 1,088 | 146 | 150.87 | 205.75 | 251 | 301 | 362.13 | 366 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 1 | 1 | 1 | 2 | 5 | 8.4 | 9 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1 | 1 | 1 | 1 | 1 | 1.94 | 2 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 1 | 1 | 1 | 2 | 2 | 33 | 74 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 1 | 1 | 1 | 1 | 2 | 26.08 | 40 | 0.0% |
| SSH-BruteForce | train | 65,938 | 1 | 660.37 | 1035 | 1039 | 1043 | 1053 | 1059 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1029 | 1031 | 1034 | 1037 | 1040 | 1047 | 1053 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 2 | 3 | 4 | 4 | 4 | 0.0% |

### BENIGN: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 0 | 168 | 768 | 1731 | 66107.2 | 1.56199e+08 | 11.6% |
| **BENIGN** | validation | 308,869 | 0 | 0 | 170 | 860 | 1727 | 50936.1 | 2.84205e+07 | 11.3% |
| Botnet Ares | train | 100,045 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| Botnet Ares | validation | 20,424 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 1928 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 1928 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 256 | 256 | 256 | 237767 | 518386 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 256 | 256 | 256 | 321433 | 415058 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 3383 | 4099 | 4577 | 369439 | 500903 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 1607 | 1607.06 | 1608 | 1608 | 2702 | 9967.98 | 10362 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1880 | 3906 | 90.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 1548.52 | 3760 | 95.1% |
| SSH-BruteForce | train | 65,938 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| Web Attack | train | 202 | 386 | 388 | 72481.2 | 72492 | 189914 | 195108 | 195341 | 0.0% |
| Web Attack | validation | 34 | 528 | 1677.72 | 72485.2 | 72495.5 | 189908 | 190019 | 190022 | 0.0% |

### BENIGN: distribution of Bwd Packet Length Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 0 | 118 | 488 | 1173 | 1884 | 64240 | 11.6% |
| **BENIGN** | validation | 308,869 | 0 | 0 | 121 | 706 | 1173 | 1884 | 51100 | 11.3% |
| Botnet Ares | train | 100,045 | 112 | 112 | 112 | 112 | 112 | 112 | 136 | 0.0% |
| Botnet Ares | validation | 20,424 | 112 | 112 | 112 | 112 | 112 | 112 | 123 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 128 | 128 | 128 | 947.01 | 1460 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 128 | 128 | 128 | 1460 | 1460 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 1460 | 1460 | 1460 | 1460 | 1460 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 256 | 256 | 256 | 256 | 858.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 90.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 976 | 1880 | 95.1% |
| SSH-BruteForce | train | 65,938 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 202 | 386 | 388 | 1068 | 1853.5 | 1935 | 2920 | 4012 | 0.0% |
| Web Attack | validation | 34 | 528 | 706.2 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### BENIGN: distribution of Packet Length Max (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 0 | 120 | 695 | 1173 | 2342 | 64240 | 7.2% |
| **BENIGN** | validation | 308,869 | 0 | 0 | 125 | 788 | 1173 | 2092 | 51100 | 6.8% |
| Botnet Ares | train | 100,045 | 278 | 326 | 326 | 326 | 326 | 326 | 64542 | 0.0% |
| Botnet Ares | validation | 20,424 | 285 | 326 | 326 | 326 | 326 | 326 | 64969 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 5,943 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| DoS Slowloris | validation | 1,088 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 160 | 160 | 160 | 160 | 944.25 | 1460 | 3936 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 160 | 160 | 160 | 784 | 1460 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 46 | 46 | 1460 | 1460 | 1460 | 25344 | 28800 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 325 | 325 | 325 | 325 | 892.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 976 | 1880 | 94.2% |
| SSH-BruteForce | train | 65,938 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 202 | 509 | 526.03 | 1068 | 1853.5 | 1935 | 2920 | 4012 | 0.0% |
| Web Attack | validation | 34 | 630 | 774.54 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### BENIGN: distribution of Bwd Init Win Bytes (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 0 | 0 | 141 | 7156 | 62968 | 65535 | 41.0% |
| **BENIGN** | validation | 308,869 | 0 | 0 | 0 | 149 | 62852 | 63957 | 65535 | 38.0% |
| Botnet Ares | train | 100,045 | 219 | 219 | 219 | 219 | 219 | 219 | 6689 | 0.0% |
| Botnet Ares | validation | 20,424 | 219 | 219 | 219 | 219 | 219 | 219 | 3085 | 0.0% |
| DDoS-HOIC | train | 757,606 | 0 | 219 | 219 | 219 | 219 | 219 | 219 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 219 | 219 | 219 | 219 | 219 | 219 | 27872 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 211 | 211 | 211 | 211 | 211 | 211 | 211 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 211 | 211 | 211 | 211 | 211 | 211 | 211 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0 | 0 | 219 | 219 | 219 | 221 | 223 | 4.8% |
| DoS GoldenEye | validation | 2,346 | 0 | 0 | 219 | 219 | 219 | 221 | 222 | 2.2% |
| DoS Hulk | train | 1,262,212 | 0 | 219 | 219 | 219 | 237 | 237 | 237 | 0.2% |
| DoS Hulk | validation | 132,699 | 0 | 219 | 219 | 219 | 237 | 237 | 237 | 0.2% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 219 | 219 | 219 | 55.4% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 219 | 219 | 26847 | 55.9% |
| Infiltration - Communication Victim Attacker | train | 144 | 244 | 304.63 | 2533.25 | 3891 | 3891 | 3891 | 3891 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 137.1 | 1531 | 2016 | 3891 | 3891 | 3891 | 3.2% |
| Infiltration - Dropbox Download | train | 61 | 61 | 61 | 61 | 63 | 95 | 1697.8 | 1732 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 63 | 66.18 | 118 | 124 | 131 | 1463.1 | 1548 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 26847 | 63958 | 94.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 26847 | 26883 | 96.3% |
| SSH-BruteForce | train | 65,938 | 230 | 230 | 230 | 230 | 230 | 230 | 240 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 230 | 230 | 230 | 230 | 230 | 230 | 240 | 0.0% |
| Web Attack | train | 202 | 219 | 219 | 1228 | 1228 | 1281 | 1284 | 1284 | 0.0% |
| Web Attack | validation | 34 | 220 | 220 | 1228 | 1228 | 1281 | 1284 | 1284 | 0.0% |

### BENIGN: distribution of FWD Init Win Bytes (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 0 | 256 | 8192 | 8192 | 63998 | 65535 | 20.7% |
| **BENIGN** | validation | 308,869 | 0 | 0 | 256 | 8192 | 8192 | 64240 | 65535 | 19.4% |
| Botnet Ares | train | 100,045 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Botnet Ares | validation | 20,424 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-HOIC | train | 757,606 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | train | 1,262,212 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | validation | 132,699 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | train | 5,943 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | validation | 1,088 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 8192 | 8192 | 77.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 6350.3 | 8192 | 77.4% |
| Infiltration - Dropbox Download | train | 61 | 255 | 255 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 254 | 254 | 254.5 | 255 | 257 | 7715.96 | 8192 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 1024 | 1024 | 1024 | 65535 | 65535 | 2.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0.92 | 1024 | 1024 | 1024 | 32768 | 65535 | 1.0% |
| SSH-BruteForce | train | 65,938 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Web Attack | train | 202 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Web Attack | validation | 34 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |

### BENIGN: distribution of src_unique_dst_port_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 1 | 1 | 1 | 2 | 3 | 6 | 1009 | 0.0% |
| **BENIGN** | validation | 308,869 | 1 | 1 | 1 | 2 | 3 | 6 | 35 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 1 | 1 | 1 | 2 | 5 | 7 | 0.0% |
| Botnet Ares | validation | 20,424 | 1 | 1 | 1 | 1 | 2 | 5 | 6 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | train | 15,792 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | validation | 132,699 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 2 | 3 | 13.25 | 17.57 | 890 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 2.5 | 4 | 15 | 18.7 | 19 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2 | 2 | 3 | 3 | 3 | 19.4 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 3 | 3.48 | 12.5 | 14 | 15.5 | 949.42 | 1009 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 1 | 5 | 105 | 584.5 | 1005 | 1010 | 1010 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 9 | 11 | 214 | 565 | 955 | 1011 | 1011 | 0.0% |
| SSH-BruteForce | train | 65,938 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

### BENIGN: distribution of src_rst_syn_ratio_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 0 | 0.121212 | 0.333333 | 0.490909 | 4 | 57 | 14.8% |
| **BENIGN** | validation | 308,869 | 0 | 0 | 0.122807 | 0.333333 | 0.492308 | 4 | 43 | 14.8% |
| Botnet Ares | train | 100,045 | 0 | 0 | 0 | 0 | 0 | 0 | 0.047619 | 99.1% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | train | 757,606 | 0 | 0 | 0 | 0 | 0 | 0 | 0.000208899 | 99.7% |
| DDoS-HOIC | validation | 143,128 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 0.333333 | 0.488055 | 0.499458 | 0.499461 | 0.499463 | 0.499469 | 0.499658 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 0.487805 | 0.488082 | 0.499458 | 0.499461 | 0.499463 | 0.499468 | 0.49947 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0.261438 | 0.324487 | 0.452287 | 0.471212 | 0.486127 | 0.498785 | 0.499157 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 0.450445 | 0.451587 | 0.457704 | 0.468871 | 0.485217 | 0.49234 | 0.492439 | 0.0% |
| DoS Hulk | train | 1,262,212 | 0 | 0 | 0.00161386 | 0.00197517 | 0.00241959 | 0.00306737 | 0.00314131 | 1.6% |
| DoS Hulk | validation | 132,699 | 0.00133184 | 0.0013324 | 0.00141456 | 0.00159148 | 0.00166689 | 0.00198022 | 0.0019964 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0.17089 | 0.188103 | 0.216015 | 0.257629 | 0.263658 | 2.3% |
| DoS Slowloris | validation | 1,088 | 0.16315 | 0.16457 | 0.174888 | 0.198984 | 0.232179 | 0.241389 | 0.243534 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0.147494 | 0.222496 | 7.57 | 9 | 44.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0.204724 | 0.279283 | 10.2 | 12 | 35.5% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 0.106383 | 0.2 | 0.302373 | 0.4 | 31.1% |
| Infiltration - Dropbox Download | validation | 7 | 0.179775 | 0.180989 | 0.202767 | 0.214008 | 0.267608 | 0.836695 | 0.869693 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0.122746 | 0.485315 | 0.823216 | 0.893253 | 0.9986 | 1 | 0.2% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0.145455 | 0.175887 | 0.660232 | 0.827789 | 0.894192 | 0.944537 | 0.951323 | 0.0% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0.909091 | 99.2% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 0 | 0 | 0 | 0 | 0 | 0.142857 | 0.2 | 98.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

### BENIGN: distribution of Fwd Seg Size Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 8 | 20 | 20 | 20 | 28 | 48 | 1.0% |
| **BENIGN** | validation | 308,869 | 0 | 8 | 20 | 20 | 20 | 28 | 44 | 0.9% |
| Botnet Ares | train | 100,045 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Botnet Ares | validation | 20,424 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | train | 757,606 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DoS GoldenEye | train | 15,792 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | train | 1,262,212 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | validation | 132,699 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | train | 5,943 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | validation | 1,088 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 77.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 77.4% |
| Infiltration - Dropbox Download | train | 61 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 8 | 24 | 24 | 24 | 40 | 40 | 0.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 19.04 | 24 | 24 | 24 | 40 | 40 | 0.3% |
| SSH-BruteForce | train | 65,938 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Web Attack | train | 202 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Web Attack | validation | 34 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |

### BENIGN: distribution of dst_unique_src_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 1 | 1 | 3 | 6 | 114 | 274 | 399 | 0.0% |
| **BENIGN** | validation | 308,869 | 1 | 1 | 4 | 7 | 74 | 256 | 402 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 3 | 9 | 9 | 10 | 10 | 10 | 0.0% |
| Botnet Ares | validation | 20,424 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 0.0% |
| DDoS-HOIC | train | 757,606 | 3 | 11 | 13 | 14 | 15 | 17 | 17 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 12 | 12 | 14 | 15 | 16 | 18 | 18 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 9 | 11 | 12 | 13 | 15 | 15 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 10 | 10 | 10 | 11 | 12 | 13 | 13 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 2 | 5 | 7 | 9 | 12 | 13 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 6 | 7 | 8 | 11 | 11 | 0.0% |
| DoS GoldenEye | train | 15,792 | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 1 | 1 | 2 | 3 | 5 | 5 | 0.0% |
| DoS Hulk | validation | 132,699 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 2 | 3 | 3 | 6 | 6 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 2 | 2 | 3 | 4 | 4 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 1 | 1 | 1 | 2 | 3 | 7 | 13 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 1 | 1 | 1 | 2 | 3 | 3 | 3 | 0.0% |
| SSH-BruteForce | train | 65,938 | 1 | 1 | 2 | 3 | 4 | 6 | 7 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1 | 1 | 2 | 3 | 4 | 7 | 7 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 3 | 4 | 5 | 8 | 9 | 0.0% |
| Web Attack | validation | 34 | 1 | 1.33 | 3 | 3 | 4 | 7 | 7 | 0.0% |

### BENIGN: distribution of src_flows_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 1 | 1 | 10 | 42 | 106 | 640 | 4183 | 0.0% |
| **BENIGN** | validation | 308,869 | 1 | 1 | 10 | 41 | 105 | 757 | 8728 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 30 | 30 | 32 | 124 | 128 | 131 | 0.0% |
| Botnet Ares | validation | 20,424 | 28 | 30 | 30 | 30 | 32 | 127 | 129 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 758 | 2121 | 2388 | 2397 | 2400 | 2404 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1447 | 1503 | 1663 | 1842 | 1879 | 1937 | 1969 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 203 | 461 | 463 | 465 | 470 | 731 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 430 | 437 | 461 | 463 | 465 | 469 | 471 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DoS GoldenEye | train | 15,792 | 180 | 285 | 1528 | 1762.5 | 1979.25 | 2454.09 | 2601 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1401 | 1420 | 1591 | 1687.5 | 1816.75 | 2207.55 | 2231 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 12623.1 | 138340 | 139906 | 141538 | 144436 | 146035 | 0.0% |
| DoS Hulk | validation | 132,699 | 136533 | 136594 | 137086 | 137372 | 137876 | 138518 | 138591 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 60.42 | 196 | 260 | 322 | 469 | 561 | 0.0% |
| DoS Slowloris | validation | 1,088 | 146 | 150.87 | 205.75 | 251 | 301 | 362.13 | 366 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 3.75 | 12.5 | 94.25 | 438.29 | 1822 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 5 | 22 | 100 | 839.1 | 1083 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2 | 2 | 18 | 83 | 129 | 161.4 | 162 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 19 | 23.14 | 93.5 | 105 | 117.5 | 2013.46 | 2134 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 2 | 32 | 267 | 864 | 1751 | 4026.34 | 4222 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 34 | 43 | 328 | 732 | 1490 | 2522.08 | 2570 | 0.0% |
| SSH-BruteForce | train | 65,938 | 31 | 660.37 | 1035 | 1039 | 1043 | 1053 | 1059 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1029 | 1031 | 1034 | 1037 | 1040 | 1047 | 1053 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 2 | 3 | 4 | 4 | 4 | 0.0% |

## Botnet Ares

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 20,424
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Bwd Packet Length Std | backward | 0.9941 | 0.9938 | 0.9940 |
| Packet Length Std | not direction-specific | 0.9970 | 0.9906 | 0.9938 |
| Packet Length Variance | not direction-specific | 0.9970 | 0.9906 | 0.9938 |
| Packet Length Mean | not direction-specific | 0.9941 | 0.9889 | 0.9915 |
| Average Packet Size | not direction-specific | 0.9941 | 0.9889 | 0.9915 |
| Dst Port | not direction-specific | 0.9806 | 1.0000 | 0.9902 |
| Bwd Packet Length Mean | backward | 0.9686 | 0.9969 | 0.9825 |
| Bwd Segment Size Avg | backward | 0.9686 | 0.9969 | 0.9825 |

### Top features

- **single feature:** Bwd Packet Length Std, Packet Length Std, Packet Length Variance, Packet Length Mean, Average Packet Size
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1

### Botnet Ares: distribution of Bwd Packet Length Std (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 218.24 | 430.099 | 697.446 | 13830.6 | 31.9% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 218.24 | 430.099 | 696.628 | 9381.07 | 30.6% |
| **Botnet Ares** | train | 100,045 | 22.9741 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 59.3784 | 0.0% |
| **Botnet Ares** | validation | 20,424 | 10.1608 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 56.0301 | 0.0% |
| DDoS-HOIC | train | 757,606 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 381.712 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 431.114 | 482 | 482 | 482 | 482 | 482 | 497.807 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 431.114 | 482 | 482 | 482 | 482 | 482 | 497.807 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 270.26 | 296.055 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 296.055 | 331 | 331 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS Hulk | train | 1,262,212 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Hulk | validation | 132,699 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 48.0683 | 73.9008 | 73.9008 | 247.523 | 600.428 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 45.7601 | 68.8702 | 73.9008 | 568.105 | 671.146 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 341.37 | 593.66 | 605.631 | 690.183 | 710.95 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 57.223 | 57.228 | 57.3071 | 57.3071 | 285.073 | 633.572 | 641.287 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 936.5 | 1029.72 | 91.3% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 397.459 | 1029.72 | 95.3% |
| SSH-BruteForce | train | 65,938 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| Web Attack | train | 202 | 173.519 | 173.55 | 365.337 | 372.671 | 372.774 | 1184.17 | 2006 | 0.0% |
| Web Attack | validation | 34 | 236.129 | 278.73 | 365.299 | 372.635 | 372.724 | 1325.18 | 1794.22 | 0.0% |

### Botnet Ares: distribution of Packet Length Std (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 50.6532 | 157.037 | 327.254 | 711.361 | 8743.23 | 7.8% |
| BENIGN | validation | 308,869 | 0 | 0 | 52.1121 | 200.502 | 327.254 | 704.491 | 7321.55 | 7.3% |
| **Botnet Ares** | train | 100,045 | 90.4016 | 104.566 | 104.566 | 104.566 | 104.566 | 106.026 | 23620.2 | 0.0% |
| **Botnet Ares** | validation | 20,424 | 92.4472 | 104.566 | 104.566 | 104.566 | 104.566 | 104.566 | 13389 | 0.0% |
| DDoS-HOIC | train | 757,606 | 266.723 | 297.307 | 298.669 | 300.916 | 301.401 | 305.223 | 305.223 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 261.069 | 291.432 | 298.669 | 300.916 | 301.401 | 305.223 | 305.223 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 290.116 | 320.568 | 320.568 | 320.568 | 320.568 | 320.568 | 374.502 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 290.116 | 320.568 | 320.568 | 320.568 | 320.568 | 320.568 | 374.502 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 173.274 | 217.581 | 259.92 | 317.009 | 334.231 | 376.274 | 407.96 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 177.497 | 215.646 | 257.455 | 315.064 | 325.445 | 368.589 | 395.735 | 0.0% |
| DoS Hulk | train | 1,262,212 | 240.741 | 277.435 | 296.095 | 302.268 | 304.548 | 309.774 | 310.584 | 0.0% |
| DoS Hulk | validation | 132,699 | 247.661 | 277.796 | 296.288 | 302.268 | 304.548 | 309.774 | 310.584 | 0.0% |
| DoS Slowloris | train | 5,943 | 4.6188 | 4.6188 | 4.6188 | 113.296 | 115.375 | 120.799 | 122.94 | 0.0% |
| DoS Slowloris | validation | 1,088 | 4.6188 | 4.6188 | 4.6188 | 113.296 | 115.375 | 120.799 | 168.291 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 75.7258 | 76.6675 | 77.9157 | 77.9939 | 240.769 | 668.514 | 712.607 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 77.9157 | 77.9157 | 77.9157 | 222.494 | 409.922 | 692.462 | 693.636 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 20.4393 | 20.4393 | 277.431 | 450.213 | 468.292 | 3165.52 | 3289.88 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 62.3966 | 62.4114 | 62.6444 | 62.6444 | 217.164 | 484.762 | 491.983 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 620.071 | 787.627 | 88.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 300.883 | 787.627 | 94.7% |
| SSH-BruteForce | train | 65,938 | 192.484 | 197.1 | 202.018 | 202.033 | 203.741 | 205.495 | 211.008 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 193.967 | 197.1 | 202.018 | 202.026 | 203.741 | 205.495 | 210.993 | 0.0% |
| Web Attack | train | 202 | 183.434 | 189.696 | 356.669 | 524.533 | 794.104 | 866.796 | 1263.29 | 0.0% |
| Web Attack | validation | 34 | 235.325 | 275.349 | 356.663 | 356.746 | 794.069 | 1036.63 | 1155.99 | 0.0% |

### Botnet Ares: distribution of Packet Length Variance (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 2565.74 | 24660.5 | 107095 | 506034 | 7.6444e+07 | 7.8% |
| BENIGN | validation | 308,869 | 0 | 0 | 2715.67 | 40200.9 | 107095 | 496307 | 5.36051e+07 | 7.3% |
| **Botnet Ares** | train | 100,045 | 8172.46 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 11241.8 | 5.57912e+08 | 0.0% |
| **Botnet Ares** | validation | 20,424 | 8546.49 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 1.79264e+08 | 0.0% |
| DDoS-HOIC | train | 757,606 | 71141.4 | 88391.3 | 89203.1 | 90550.3 | 90842.3 | 93161.1 | 93161.1 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 68157.2 | 84932.9 | 89203.1 | 90550.3 | 90842.3 | 93161.1 | 93161.1 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 84167.3 | 102764 | 102764 | 102764 | 102764 | 102764 | 140252 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 84167.3 | 102764 | 102764 | 102764 | 102764 | 102764 | 140252 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 30023.8 | 47341.3 | 67558.6 | 100494 | 111710 | 141582 | 166432 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 31505.1 | 46503.4 | 66283.3 | 99265.6 | 105914 | 135858 | 156606 | 0.0% |
| DoS Hulk | train | 1,262,212 | 57956.3 | 76970.3 | 87672.1 | 91365.8 | 92749.7 | 95960.1 | 96462.7 | 0.0% |
| DoS Hulk | validation | 132,699 | 61335.8 | 77170.8 | 87786.8 | 91365.8 | 92749.7 | 95960.1 | 96462.7 | 0.0% |
| DoS Slowloris | train | 5,943 | 21.3333 | 21.3333 | 21.3333 | 12836 | 13311.4 | 14592.4 | 15114.3 | 0.0% |
| DoS Slowloris | validation | 1,088 | 21.3333 | 21.3333 | 21.3333 | 12836 | 13311.4 | 14592.4 | 28322 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 5734.4 | 5879.08 | 6070.86 | 6083.05 | 57969.9 | 448815 | 507809 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 6070.86 | 6070.86 | 6070.86 | 49503.5 | 168122 | 479507 | 481131 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 417.767 | 417.767 | 76968 | 202691 | 219297 | 1.00308e+07 | 1.08233e+07 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 3893.33 | 3895.19 | 3924.32 | 3924.32 | 71023.3 | 235811 | 242047 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 384488 | 620357 | 88.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 90590.8 | 620357 | 94.7% |
| SSH-BruteForce | train | 65,938 | 37050.3 | 38848.4 | 40811.3 | 40817.2 | 41510.4 | 42228.1 | 44524.3 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 37623.2 | 38848.4 | 40811.3 | 40814.4 | 41510.4 | 42228.1 | 44518 | 0.0% |
| Web Attack | train | 202 | 33647.9 | 35986.6 | 127213 | 275135 | 630601 | 751356 | 1.5959e+06 | 0.0% |
| Web Attack | validation | 34 | 55377.8 | 79069.7 | 127208 | 127267 | 630546 | 1.10353e+06 | 1.3363e+06 | 0.0% |

### Botnet Ares: distribution of Packet Length Mean (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 54.5 | 110 | 170.562 | 767.604 | 4117.16 | 7.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 55.8571 | 117.5 | 170.562 | 718.443 | 4575.53 | 6.8% |
| **Botnet Ares** | train | 100,045 | 40.7 | 45.5 | 45.5 | 45.5 | 45.5 | 47.9 | 16439.1 | 0.0% |
| **Botnet Ares** | validation | 20,424 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 5023.7 | 0.0% |
| DDoS-HOIC | train | 757,606 | 96.2308 | 118.2 | 120.8 | 124.4 | 125.1 | 130 | 130 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 100.083 | 118.2 | 120.9 | 124.4 | 125.1 | 130 | 179.643 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 67.8571 | 94.791 | 127.2 | 139.25 | 158.778 | 277.9 | 423.733 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 75.5385 | 93.39 | 123.925 | 136.2 | 150.1 | 292.175 | 461.25 | 0.0% |
| DoS Hulk | train | 1,262,212 | 77.25 | 107.833 | 124 | 127.9 | 130.417 | 166.167 | 228.733 | 0.0% |
| DoS Hulk | validation | 132,699 | 81.7333 | 107.75 | 124.1 | 127.9 | 130.4 | 164.667 | 215.714 | 0.0% |
| DoS Slowloris | train | 5,943 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| DoS Slowloris | validation | 1,088 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 33 | 65.6782 | 72 | 77.1429 | 131.373 | 691.545 | 904.223 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 72 | 72 | 72 | 120.32 | 253.956 | 892.5 | 926.514 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 12.8333 | 12.8333 | 151.149 | 219.476 | 242.579 | 1034.84 | 1072.48 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 43.3125 | 43.3462 | 43.8734 | 43.8734 | 104.288 | 310.681 | 320 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 300 | 389.6 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 203.288 | 387 | 94.2% |
| SSH-BruteForce | train | 65,938 | 88.3269 | 93.7347 | 99.5 | 100.196 | 102.067 | 106.205 | 113.976 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 89.7451 | 93.7347 | 99.5 | 99.8478 | 102.067 | 105.114 | 112.024 | 0.0% |
| Web Attack | train | 202 | 81.5455 | 83.9873 | 490.296 | 490.338 | 792.071 | 802.242 | 803.315 | 0.0% |
| Web Attack | validation | 34 | 105.273 | 198.298 | 490.309 | 490.348 | 791.996 | 794.659 | 794.684 | 0.0% |

### Botnet Ares: distribution of Average Packet Size (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 54.5 | 110 | 170.562 | 767.604 | 4117.16 | 7.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 55.8571 | 117.5 | 170.562 | 718.443 | 4575.53 | 6.8% |
| **Botnet Ares** | train | 100,045 | 40.7 | 45.5 | 45.5 | 45.5 | 45.5 | 47.9 | 16439.1 | 0.0% |
| **Botnet Ares** | validation | 20,424 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 5023.7 | 0.0% |
| DDoS-HOIC | train | 757,606 | 96.2308 | 118.2 | 120.8 | 124.4 | 125.1 | 130 | 130 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 100.083 | 118.2 | 120.9 | 124.4 | 125.1 | 130 | 179.643 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 67.8571 | 94.791 | 127.2 | 139.25 | 158.778 | 277.9 | 423.733 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 75.5385 | 93.39 | 123.925 | 136.2 | 150.1 | 292.175 | 461.25 | 0.0% |
| DoS Hulk | train | 1,262,212 | 77.25 | 107.833 | 124 | 127.9 | 130.417 | 166.167 | 228.733 | 0.0% |
| DoS Hulk | validation | 132,699 | 81.7333 | 107.75 | 124.1 | 127.9 | 130.4 | 164.667 | 215.714 | 0.0% |
| DoS Slowloris | train | 5,943 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| DoS Slowloris | validation | 1,088 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 33 | 65.6782 | 72 | 77.1429 | 131.373 | 691.545 | 904.223 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 72 | 72 | 72 | 120.32 | 253.956 | 892.5 | 926.514 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 12.8333 | 12.8333 | 151.149 | 219.476 | 242.579 | 1034.84 | 1072.48 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 43.3125 | 43.3462 | 43.8734 | 43.8734 | 104.288 | 310.681 | 320 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 300 | 389.6 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 203.288 | 387 | 94.2% |
| SSH-BruteForce | train | 65,938 | 88.3269 | 93.7347 | 99.5 | 100.196 | 102.067 | 106.205 | 113.976 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 89.7451 | 93.7347 | 99.5 | 99.8478 | 102.067 | 105.114 | 112.024 | 0.0% |
| Web Attack | train | 202 | 81.5455 | 83.9873 | 490.296 | 490.338 | 792.071 | 802.242 | 803.315 | 0.0% |
| Web Attack | validation | 34 | 105.273 | 198.298 | 490.309 | 490.348 | 791.996 | 794.659 | 794.684 | 0.0% |

## DDoS-HOIC

- Near-perfect in: logistic_regression, random_forest_balanced, random_forest_unweighted
- Validation rows: 143,128
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| FWD Init Win Bytes | forward | 0.7239 | 1.0000 | 0.8398 |
| src_pcr_60s | not direction-specific | 0.6060 | 0.9762 | 0.7478 |
| Packet Length Std | not direction-specific | 0.5011 | 0.7628 | 0.6049 |
| Packet Length Variance | not direction-specific | 0.5011 | 0.7628 | 0.6049 |
| Packet Length Mean | not direction-specific | 0.4744 | 0.7628 | 0.5850 |
| Average Packet Size | not direction-specific | 0.4744 | 0.7628 | 0.5850 |
| Fwd Packet Length Max | forward | 0.4628 | 0.7717 | 0.5786 |
| Fwd IAT Min | forward | 0.3675 | 0.8883 | 0.5199 |

### Top features

- **single feature:** FWD Init Win Bytes, src_pcr_60s, Packet Length Std, Packet Length Variance, Packet Length Mean
- **random_forest_balanced permutation:** FWD Init Win Bytes, src_rst_syn_ratio_60s, Fwd Seg Size Min, pair_flows_60s, dst_unique_src_60s
- **random_forest_unweighted permutation:** FWD Init Win Bytes, pair_flows_60s, src_rst_syn_ratio_60s, Dst Port, src_pcr_60s
- **logistic_regression coefficient:** FWD Init Win Bytes, CWR Flag Count, src_pcr_60s, Bwd Packet Length Std, ECE Flag Count

### DDoS-HOIC: distribution of FWD Init Win Bytes (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 256 | 8192 | 8192 | 63998 | 65535 | 20.7% |
| BENIGN | validation | 308,869 | 0 | 0 | 256 | 8192 | 8192 | 64240 | 65535 | 19.4% |
| Botnet Ares | train | 100,045 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Botnet Ares | validation | 20,424 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | train | 1,262,212 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | validation | 132,699 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | train | 5,943 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | validation | 1,088 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 8192 | 8192 | 77.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 6350.3 | 8192 | 77.4% |
| Infiltration - Dropbox Download | train | 61 | 255 | 255 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 254 | 254 | 254.5 | 255 | 257 | 7715.96 | 8192 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 1024 | 1024 | 1024 | 65535 | 65535 | 2.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0.92 | 1024 | 1024 | 1024 | 32768 | 65535 | 1.0% |
| SSH-BruteForce | train | 65,938 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Web Attack | train | 202 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Web Attack | validation | 34 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |

### DDoS-HOIC: distribution of src_pcr_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | -1 | -0.987913 | -0.729648 | -0.258086 | -0.154473 | 0.627079 | 1 | 4.5% |
| BENIGN | validation | 308,869 | -1 | -0.980776 | -0.698498 | -0.240046 | -0.155975 | 0.647161 | 1 | 4.0% |
| Botnet Ares | train | 100,045 | -0.000152812 | 0.401564 | 0.432967 | 0.432967 | 0.933533 | 0.976444 | 0.986949 | 0.0% |
| Botnet Ares | validation | 20,424 | 0.0947218 | 0.404131 | 0.432967 | 0.432967 | 0.432967 | 0.962142 | 0.972092 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | -0.855159 | -0.52975 | -0.518217 | -0.514959 | -0.511532 | -0.502687 | -0.46437 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | -0.529053 | -0.52626 | -0.515474 | -0.511719 | -0.507596 | -0.497635 | -0.490624 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | -0.95961 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | -0.959697 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | train | 15,792 | -0.361326 | -0.348475 | -0.264201 | -0.237454 | -0.215047 | -0.178473 | -0.169164 | 0.0% |
| DoS GoldenEye | validation | 2,346 | -0.316957 | -0.316595 | -0.270391 | -0.232194 | -0.185398 | -0.170714 | -0.146714 | 0.0% |
| DoS Hulk | train | 1,262,212 | -0.475927 | -0.454922 | -0.410884 | -0.409836 | -0.40886 | -0.402679 | -0.402037 | 0.0% |
| DoS Hulk | validation | 132,699 | -0.415642 | -0.415464 | -0.414159 | -0.412684 | -0.411901 | -0.410344 | -0.410206 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | -0.954774 | -0.906207 | -0.411344 | -0.0201047 | 0.111111 | 0.827014 | 0.934881 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | -0.953994 | -0.939406 | -0.283238 | 0.040404 | 0.322955 | 0.966519 | 0.971779 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | -0.95067 | -0.939378 | -0.562058 | -0.101962 | 0.104942 | 0.962604 | 0.97711 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | -0.3244 | -0.316449 | -0.157287 | -0.10775 | 0.170588 | 0.714914 | 0.741835 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | -0.985165 | -0.961254 | -0.389825 | -0.151626 | 0.149185 | 0.932075 | 1 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | -0.865445 | -0.851444 | -0.097445 | -0.0408087 | -0.03501 | 0.0748215 | 0.133151 | 0.0% |
| SSH-BruteForce | train | 65,938 | -0.16242 | -0.162169 | -0.160808 | -0.159703 | -0.156623 | -0.142525 | -0.141166 | 0.0% |
| SSH-BruteForce | validation | 13,096 | -0.161977 | -0.16185 | -0.161443 | -0.161267 | -0.160671 | -0.156929 | -0.156855 | 0.0% |
| Web Attack | train | 202 | -0.740187 | -0.679025 | -0.543335 | -0.44368 | -0.133952 | -0.0442971 | 0.0708437 | 0.0% |
| Web Attack | validation | 34 | -0.564438 | -0.557702 | -0.543335 | -0.133989 | -0.133939 | 0.0148348 | 0.0880829 | 0.0% |

### DDoS-HOIC: distribution of Packet Length Std (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 50.6532 | 157.037 | 327.254 | 711.361 | 8743.23 | 7.8% |
| BENIGN | validation | 308,869 | 0 | 0 | 52.1121 | 200.502 | 327.254 | 704.491 | 7321.55 | 7.3% |
| Botnet Ares | train | 100,045 | 90.4016 | 104.566 | 104.566 | 104.566 | 104.566 | 106.026 | 23620.2 | 0.0% |
| Botnet Ares | validation | 20,424 | 92.4472 | 104.566 | 104.566 | 104.566 | 104.566 | 104.566 | 13389 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 266.723 | 297.307 | 298.669 | 300.916 | 301.401 | 305.223 | 305.223 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 261.069 | 291.432 | 298.669 | 300.916 | 301.401 | 305.223 | 305.223 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 290.116 | 320.568 | 320.568 | 320.568 | 320.568 | 320.568 | 374.502 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 290.116 | 320.568 | 320.568 | 320.568 | 320.568 | 320.568 | 374.502 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 173.274 | 217.581 | 259.92 | 317.009 | 334.231 | 376.274 | 407.96 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 177.497 | 215.646 | 257.455 | 315.064 | 325.445 | 368.589 | 395.735 | 0.0% |
| DoS Hulk | train | 1,262,212 | 240.741 | 277.435 | 296.095 | 302.268 | 304.548 | 309.774 | 310.584 | 0.0% |
| DoS Hulk | validation | 132,699 | 247.661 | 277.796 | 296.288 | 302.268 | 304.548 | 309.774 | 310.584 | 0.0% |
| DoS Slowloris | train | 5,943 | 4.6188 | 4.6188 | 4.6188 | 113.296 | 115.375 | 120.799 | 122.94 | 0.0% |
| DoS Slowloris | validation | 1,088 | 4.6188 | 4.6188 | 4.6188 | 113.296 | 115.375 | 120.799 | 168.291 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 75.7258 | 76.6675 | 77.9157 | 77.9939 | 240.769 | 668.514 | 712.607 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 77.9157 | 77.9157 | 77.9157 | 222.494 | 409.922 | 692.462 | 693.636 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 20.4393 | 20.4393 | 277.431 | 450.213 | 468.292 | 3165.52 | 3289.88 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 62.3966 | 62.4114 | 62.6444 | 62.6444 | 217.164 | 484.762 | 491.983 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 620.071 | 787.627 | 88.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 300.883 | 787.627 | 94.7% |
| SSH-BruteForce | train | 65,938 | 192.484 | 197.1 | 202.018 | 202.033 | 203.741 | 205.495 | 211.008 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 193.967 | 197.1 | 202.018 | 202.026 | 203.741 | 205.495 | 210.993 | 0.0% |
| Web Attack | train | 202 | 183.434 | 189.696 | 356.669 | 524.533 | 794.104 | 866.796 | 1263.29 | 0.0% |
| Web Attack | validation | 34 | 235.325 | 275.349 | 356.663 | 356.746 | 794.069 | 1036.63 | 1155.99 | 0.0% |

### DDoS-HOIC: distribution of Packet Length Variance (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 2565.74 | 24660.5 | 107095 | 506034 | 7.6444e+07 | 7.8% |
| BENIGN | validation | 308,869 | 0 | 0 | 2715.67 | 40200.9 | 107095 | 496307 | 5.36051e+07 | 7.3% |
| Botnet Ares | train | 100,045 | 8172.46 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 11241.8 | 5.57912e+08 | 0.0% |
| Botnet Ares | validation | 20,424 | 8546.49 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 1.79264e+08 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 71141.4 | 88391.3 | 89203.1 | 90550.3 | 90842.3 | 93161.1 | 93161.1 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 68157.2 | 84932.9 | 89203.1 | 90550.3 | 90842.3 | 93161.1 | 93161.1 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 84167.3 | 102764 | 102764 | 102764 | 102764 | 102764 | 140252 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 84167.3 | 102764 | 102764 | 102764 | 102764 | 102764 | 140252 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 30023.8 | 47341.3 | 67558.6 | 100494 | 111710 | 141582 | 166432 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 31505.1 | 46503.4 | 66283.3 | 99265.6 | 105914 | 135858 | 156606 | 0.0% |
| DoS Hulk | train | 1,262,212 | 57956.3 | 76970.3 | 87672.1 | 91365.8 | 92749.7 | 95960.1 | 96462.7 | 0.0% |
| DoS Hulk | validation | 132,699 | 61335.8 | 77170.8 | 87786.8 | 91365.8 | 92749.7 | 95960.1 | 96462.7 | 0.0% |
| DoS Slowloris | train | 5,943 | 21.3333 | 21.3333 | 21.3333 | 12836 | 13311.4 | 14592.4 | 15114.3 | 0.0% |
| DoS Slowloris | validation | 1,088 | 21.3333 | 21.3333 | 21.3333 | 12836 | 13311.4 | 14592.4 | 28322 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 5734.4 | 5879.08 | 6070.86 | 6083.05 | 57969.9 | 448815 | 507809 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 6070.86 | 6070.86 | 6070.86 | 49503.5 | 168122 | 479507 | 481131 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 417.767 | 417.767 | 76968 | 202691 | 219297 | 1.00308e+07 | 1.08233e+07 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 3893.33 | 3895.19 | 3924.32 | 3924.32 | 71023.3 | 235811 | 242047 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 384488 | 620357 | 88.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 90590.8 | 620357 | 94.7% |
| SSH-BruteForce | train | 65,938 | 37050.3 | 38848.4 | 40811.3 | 40817.2 | 41510.4 | 42228.1 | 44524.3 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 37623.2 | 38848.4 | 40811.3 | 40814.4 | 41510.4 | 42228.1 | 44518 | 0.0% |
| Web Attack | train | 202 | 33647.9 | 35986.6 | 127213 | 275135 | 630601 | 751356 | 1.5959e+06 | 0.0% |
| Web Attack | validation | 34 | 55377.8 | 79069.7 | 127208 | 127267 | 630546 | 1.10353e+06 | 1.3363e+06 | 0.0% |

### DDoS-HOIC: distribution of Packet Length Mean (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 54.5 | 110 | 170.562 | 767.604 | 4117.16 | 7.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 55.8571 | 117.5 | 170.562 | 718.443 | 4575.53 | 6.8% |
| Botnet Ares | train | 100,045 | 40.7 | 45.5 | 45.5 | 45.5 | 45.5 | 47.9 | 16439.1 | 0.0% |
| Botnet Ares | validation | 20,424 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 5023.7 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 96.2308 | 118.2 | 120.8 | 124.4 | 125.1 | 130 | 130 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 100.083 | 118.2 | 120.9 | 124.4 | 125.1 | 130 | 179.643 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 67.8571 | 94.791 | 127.2 | 139.25 | 158.778 | 277.9 | 423.733 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 75.5385 | 93.39 | 123.925 | 136.2 | 150.1 | 292.175 | 461.25 | 0.0% |
| DoS Hulk | train | 1,262,212 | 77.25 | 107.833 | 124 | 127.9 | 130.417 | 166.167 | 228.733 | 0.0% |
| DoS Hulk | validation | 132,699 | 81.7333 | 107.75 | 124.1 | 127.9 | 130.4 | 164.667 | 215.714 | 0.0% |
| DoS Slowloris | train | 5,943 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| DoS Slowloris | validation | 1,088 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 33 | 65.6782 | 72 | 77.1429 | 131.373 | 691.545 | 904.223 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 72 | 72 | 72 | 120.32 | 253.956 | 892.5 | 926.514 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 12.8333 | 12.8333 | 151.149 | 219.476 | 242.579 | 1034.84 | 1072.48 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 43.3125 | 43.3462 | 43.8734 | 43.8734 | 104.288 | 310.681 | 320 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 300 | 389.6 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 203.288 | 387 | 94.2% |
| SSH-BruteForce | train | 65,938 | 88.3269 | 93.7347 | 99.5 | 100.196 | 102.067 | 106.205 | 113.976 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 89.7451 | 93.7347 | 99.5 | 99.8478 | 102.067 | 105.114 | 112.024 | 0.0% |
| Web Attack | train | 202 | 81.5455 | 83.9873 | 490.296 | 490.338 | 792.071 | 802.242 | 803.315 | 0.0% |
| Web Attack | validation | 34 | 105.273 | 198.298 | 490.309 | 490.348 | 791.996 | 794.659 | 794.684 | 0.0% |

### DDoS-HOIC: distribution of src_rst_syn_ratio_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0.121212 | 0.333333 | 0.490909 | 4 | 57 | 14.8% |
| BENIGN | validation | 308,869 | 0 | 0 | 0.122807 | 0.333333 | 0.492308 | 4 | 43 | 14.8% |
| Botnet Ares | train | 100,045 | 0 | 0 | 0 | 0 | 0 | 0 | 0.047619 | 99.1% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DDoS-HOIC** | train | 757,606 | 0 | 0 | 0 | 0 | 0 | 0 | 0.000208899 | 99.7% |
| **DDoS-HOIC** | validation | 143,128 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 0.333333 | 0.488055 | 0.499458 | 0.499461 | 0.499463 | 0.499469 | 0.499658 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 0.487805 | 0.488082 | 0.499458 | 0.499461 | 0.499463 | 0.499468 | 0.49947 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0.261438 | 0.324487 | 0.452287 | 0.471212 | 0.486127 | 0.498785 | 0.499157 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 0.450445 | 0.451587 | 0.457704 | 0.468871 | 0.485217 | 0.49234 | 0.492439 | 0.0% |
| DoS Hulk | train | 1,262,212 | 0 | 0 | 0.00161386 | 0.00197517 | 0.00241959 | 0.00306737 | 0.00314131 | 1.6% |
| DoS Hulk | validation | 132,699 | 0.00133184 | 0.0013324 | 0.00141456 | 0.00159148 | 0.00166689 | 0.00198022 | 0.0019964 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0.17089 | 0.188103 | 0.216015 | 0.257629 | 0.263658 | 2.3% |
| DoS Slowloris | validation | 1,088 | 0.16315 | 0.16457 | 0.174888 | 0.198984 | 0.232179 | 0.241389 | 0.243534 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0.147494 | 0.222496 | 7.57 | 9 | 44.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0.204724 | 0.279283 | 10.2 | 12 | 35.5% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 0.106383 | 0.2 | 0.302373 | 0.4 | 31.1% |
| Infiltration - Dropbox Download | validation | 7 | 0.179775 | 0.180989 | 0.202767 | 0.214008 | 0.267608 | 0.836695 | 0.869693 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0.122746 | 0.485315 | 0.823216 | 0.893253 | 0.9986 | 1 | 0.2% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0.145455 | 0.175887 | 0.660232 | 0.827789 | 0.894192 | 0.944537 | 0.951323 | 0.0% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0.909091 | 99.2% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 0 | 0 | 0 | 0 | 0 | 0.142857 | 0.2 | 98.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

### DDoS-HOIC: distribution of Fwd Seg Size Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 8 | 20 | 20 | 20 | 28 | 48 | 1.0% |
| BENIGN | validation | 308,869 | 0 | 8 | 20 | 20 | 20 | 28 | 44 | 0.9% |
| Botnet Ares | train | 100,045 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Botnet Ares | validation | 20,424 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DoS GoldenEye | train | 15,792 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | train | 1,262,212 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | validation | 132,699 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | train | 5,943 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | validation | 1,088 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 77.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 77.4% |
| Infiltration - Dropbox Download | train | 61 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 8 | 24 | 24 | 24 | 40 | 40 | 0.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 19.04 | 24 | 24 | 24 | 40 | 40 | 0.3% |
| SSH-BruteForce | train | 65,938 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Web Attack | train | 202 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Web Attack | validation | 34 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |

### DDoS-HOIC: distribution of pair_flows_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 1 | 1 | 1 | 2 | 10 | 222 | 1981 | 0.0% |
| BENIGN | validation | 308,869 | 1 | 1 | 1 | 2 | 9 | 195 | 640 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 30 | 30 | 30 | 123 | 126 | 129 | 0.0% |
| Botnet Ares | validation | 20,424 | 28 | 30 | 30 | 30 | 30 | 125 | 129 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 1 | 758 | 2121 | 2388 | 2397 | 2400 | 2404 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 1447 | 1503 | 1663 | 1842 | 1879 | 1937 | 1969 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 203 | 461 | 463 | 465 | 470 | 731 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 430 | 437 | 461 | 463 | 465 | 469 | 471 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DoS GoldenEye | train | 15,792 | 180 | 285 | 1528 | 1762.5 | 1979.25 | 2454.09 | 2601 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1401 | 1420 | 1591 | 1687.5 | 1816.75 | 2207.55 | 2231 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 12623.1 | 138340 | 139906 | 141538 | 144436 | 146035 | 0.0% |
| DoS Hulk | validation | 132,699 | 136533 | 136594 | 137086 | 137372 | 137876 | 138518 | 138591 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 60.42 | 196 | 260 | 322 | 469 | 561 | 0.0% |
| DoS Slowloris | validation | 1,088 | 146 | 150.87 | 205.75 | 251 | 301 | 362.13 | 366 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 1 | 1 | 1 | 2 | 5 | 8.4 | 9 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1 | 1 | 1 | 1 | 1 | 1.94 | 2 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 1 | 1 | 1 | 2 | 2 | 33 | 74 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 1 | 1 | 1 | 1 | 2 | 26.08 | 40 | 0.0% |
| SSH-BruteForce | train | 65,938 | 1 | 660.37 | 1035 | 1039 | 1043 | 1053 | 1059 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1029 | 1031 | 1034 | 1037 | 1040 | 1047 | 1053 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 2 | 3 | 4 | 4 | 4 | 0.0% |

### DDoS-HOIC: distribution of dst_unique_src_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 1 | 1 | 3 | 6 | 114 | 274 | 399 | 0.0% |
| BENIGN | validation | 308,869 | 1 | 1 | 4 | 7 | 74 | 256 | 402 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 3 | 9 | 9 | 10 | 10 | 10 | 0.0% |
| Botnet Ares | validation | 20,424 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 3 | 11 | 13 | 14 | 15 | 17 | 17 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 12 | 12 | 14 | 15 | 16 | 18 | 18 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 9 | 11 | 12 | 13 | 15 | 15 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 10 | 10 | 10 | 11 | 12 | 13 | 13 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 2 | 5 | 7 | 9 | 12 | 13 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 6 | 7 | 8 | 11 | 11 | 0.0% |
| DoS GoldenEye | train | 15,792 | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 1 | 1 | 2 | 3 | 5 | 5 | 0.0% |
| DoS Hulk | validation | 132,699 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 2 | 3 | 3 | 6 | 6 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 2 | 2 | 3 | 4 | 4 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 1 | 1 | 1 | 2 | 3 | 7 | 13 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 1 | 1 | 1 | 2 | 3 | 3 | 3 | 0.0% |
| SSH-BruteForce | train | 65,938 | 1 | 1 | 2 | 3 | 4 | 6 | 7 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1 | 1 | 2 | 3 | 4 | 7 | 7 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 3 | 4 | 5 | 8 | 9 | 0.0% |
| Web Attack | validation | 34 | 1 | 1.33 | 3 | 3 | 4 | 7 | 7 | 0.0% |

### DDoS-HOIC: distribution of Dst Port (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 53 | 80 | 443 | 3389 | 3389 | 65280 | 0.4% |
| BENIGN | validation | 308,869 | 0 | 53 | 80 | 443 | 3389 | 3389 | 65188 | 0.4% |
| Botnet Ares | train | 100,045 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| Botnet Ares | validation | 20,424 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | train | 15,792 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | train | 1,262,212 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | validation | 132,699 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | train | 5,943 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | validation | 1,088 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 6 | 545 | 2701 | 8009 | 57797 | 65389 | 0.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 4 | 1045 | 3077 | 8083 | 58080 | 65389 | 0.3% |
| SSH-BruteForce | train | 65,938 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| Web Attack | train | 202 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Web Attack | validation | 34 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |

### DDoS-HOIC: distribution of CWR Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 0 | 1 | 2 | 9 | 60.9% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 0 | 1 | 2 | 8 | 57.9% |
| Botnet Ares | train | 100,045 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 20,424 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | validation | 2,346 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | train | 1,262,212 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | validation | 132,699 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 97.2% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 0.7 | 1 | 96.8% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 24.6% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0.94 | 1 | 85.7% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 2 | 7 | 87.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 2 | 6 | 93.8% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

### DDoS-HOIC: distribution of Bwd Packet Length Std (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 218.24 | 430.099 | 697.446 | 13830.6 | 31.9% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 218.24 | 430.099 | 696.628 | 9381.07 | 30.6% |
| Botnet Ares | train | 100,045 | 22.9741 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 59.3784 | 0.0% |
| Botnet Ares | validation | 20,424 | 10.1608 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 56.0301 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 381.712 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 431.114 | 482 | 482 | 482 | 482 | 482 | 497.807 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 431.114 | 482 | 482 | 482 | 482 | 482 | 497.807 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 270.26 | 296.055 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 296.055 | 331 | 331 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS Hulk | train | 1,262,212 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Hulk | validation | 132,699 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 48.0683 | 73.9008 | 73.9008 | 247.523 | 600.428 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 45.7601 | 68.8702 | 73.9008 | 568.105 | 671.146 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 341.37 | 593.66 | 605.631 | 690.183 | 710.95 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 57.223 | 57.228 | 57.3071 | 57.3071 | 285.073 | 633.572 | 641.287 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 936.5 | 1029.72 | 91.3% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 397.459 | 1029.72 | 95.3% |
| SSH-BruteForce | train | 65,938 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| Web Attack | train | 202 | 173.519 | 173.55 | 365.337 | 372.671 | 372.774 | 1184.17 | 2006 | 0.0% |
| Web Attack | validation | 34 | 236.129 | 278.73 | 365.299 | 372.635 | 372.724 | 1325.18 | 1794.22 | 0.0% |

### DDoS-HOIC: distribution of ECE Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 0 | 1 | 2 | 8 | 60.9% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 0 | 1 | 2 | 4 | 57.9% |
| Botnet Ares | train | 100,045 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 20,424 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | validation | 2,346 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | train | 1,262,212 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | validation | 132,699 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 97.2% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 0.7 | 1 | 96.8% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 24.6% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0.94 | 1 | 85.7% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 2 | 13 | 87.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 2 | 12 | 93.8% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

## DDoS-LOIC-HTTP

- Near-perfect in: logistic_regression, random_forest_balanced, random_forest_unweighted
- Validation rows: 38,775
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Packet Length Max | not direction-specific | 1.0000 | 1.0000 | 1.0000 |
| Total Length of Bwd Packet | backward | 0.9995 | 0.9999 | 0.9997 |
| Fwd Packet Length Std | forward | 0.9998 | 0.9992 | 0.9995 |
| Bwd Packet Length Std | backward | 0.9990 | 0.9999 | 0.9994 |
| Packet Length Mean | not direction-specific | 0.9992 | 0.9989 | 0.9990 |
| Average Packet Size | not direction-specific | 0.9992 | 0.9989 | 0.9990 |
| Packet Length Std | not direction-specific | 0.9979 | 0.9991 | 0.9985 |
| Packet Length Variance | not direction-specific | 0.9979 | 0.9991 | 0.9985 |

### Top features

- **single feature:** Packet Length Max, Total Length of Bwd Packet, Fwd Packet Length Std, Bwd Packet Length Std, Packet Length Mean
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1
- **logistic_regression coefficient:** src_pcr_60s, Bwd Packet Length Std, src_rst_syn_ratio_60s, Fwd PSH Flags, src_unique_dst_ip_60s

### DDoS-LOIC-HTTP: distribution of Packet Length Max (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 120 | 695 | 1173 | 2342 | 64240 | 7.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 125 | 788 | 1173 | 2092 | 51100 | 6.8% |
| Botnet Ares | train | 100,045 | 278 | 326 | 326 | 326 | 326 | 326 | 64542 | 0.0% |
| Botnet Ares | validation | 20,424 | 285 | 326 | 326 | 326 | 326 | 326 | 64969 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 5,943 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| DoS Slowloris | validation | 1,088 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 160 | 160 | 160 | 160 | 944.25 | 1460 | 3936 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 160 | 160 | 160 | 784 | 1460 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 46 | 46 | 1460 | 1460 | 1460 | 25344 | 28800 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 325 | 325 | 325 | 325 | 892.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 976 | 1880 | 94.2% |
| SSH-BruteForce | train | 65,938 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 202 | 509 | 526.03 | 1068 | 1853.5 | 1935 | 2920 | 4012 | 0.0% |
| Web Attack | validation | 34 | 630 | 774.54 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### DDoS-LOIC-HTTP: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 168 | 768 | 1731 | 66107.2 | 1.56199e+08 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 170 | 860 | 1727 | 50936.1 | 2.84205e+07 | 11.3% |
| Botnet Ares | train | 100,045 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| Botnet Ares | validation | 20,424 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 1928 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 1928 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 256 | 256 | 256 | 237767 | 518386 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 256 | 256 | 256 | 321433 | 415058 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 3383 | 4099 | 4577 | 369439 | 500903 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 1607 | 1607.06 | 1608 | 1608 | 2702 | 9967.98 | 10362 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1880 | 3906 | 90.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 1548.52 | 3760 | 95.1% |
| SSH-BruteForce | train | 65,938 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| Web Attack | train | 202 | 386 | 388 | 72481.2 | 72492 | 189914 | 195108 | 195341 | 0.0% |
| Web Attack | validation | 34 | 528 | 1677.72 | 72485.2 | 72495.5 | 189908 | 190019 | 190022 | 0.0% |

### DDoS-LOIC-HTTP: distribution of Fwd Packet Length Std (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 72.0014 | 196.152 | 818.412 | 11999.8 | 26.9% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 80.0567 | 200.639 | 793.006 | 10173.1 | 25.3% |
| Botnet Ares | train | 100,045 | 124.325 | 145.792 | 145.792 | 145.792 | 145.792 | 145.792 | 25412.4 | 0.0% |
| Botnet Ares | validation | 20,424 | 127.456 | 145.792 | 145.792 | 145.792 | 145.792 | 145.792 | 23863.7 | 0.0% |
| DDoS-HOIC | train | 757,606 | 32.6466 | 110.462 | 122.089 | 138.189 | 141.32 | 163.233 | 163.233 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 100.539 | 110.462 | 122.537 | 138.189 | 141.32 | 163.233 | 195.101 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | 8.16497 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 10 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | 7.55929 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 10 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 80.6667 | 104.512 | 148.922 | 173.914 | 204.532 | 296.081 | 391.675 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 82.3333 | 100.074 | 146.153 | 170.648 | 202.083 | 298.84 | 342.034 | 0.0% |
| DoS Hulk | train | 1,262,212 | 97.3333 | 120.841 | 142.661 | 153.841 | 164.575 | 198.308 | 225.034 | 0.0% |
| DoS Hulk | validation | 132,699 | 97.6667 | 120.841 | 142.479 | 153.841 | 164.127 | 198.308 | 225.568 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 97.9375 | 105.28 | 114.995 | 132.791 | 39.9% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 97.9375 | 105.28 | 114.995 | 117.965 | 44.1% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 39.7217 | 92.376 | 92.376 | 287.951 | 604.279 | 645.111 | 1.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 90.4086 | 90.9988 | 92.376 | 245.301 | 475.465 | 626.379 | 667.542 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 23.0311 | 23.0461 | 77.7589 | 80.3465 | 124.999 | 4779.5 | 5019.04 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 64.2639 | 64.2639 | 64.2639 | 64.2639 | 82.7844 | 166.524 | 170.687 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 142.431 | 187.534 | 89.5% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 142.431 | 187.534 | 95.0% |
| SSH-BruteForce | train | 65,938 | 125.104 | 128.748 | 134.08 | 135.847 | 135.953 | 139.679 | 141.914 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 126.743 | 128.593 | 133.959 | 135.737 | 135.847 | 139.679 | 141.89 | 0.0% |
| Web Attack | train | 202 | 197.184 | 198.886 | 272.703 | 272.703 | 291.539 | 296.408 | 300.649 | 0.0% |
| Web Attack | validation | 34 | 239.629 | 245.427 | 272.703 | 272.703 | 291.539 | 292.709 | 292.709 | 0.0% |

### DDoS-LOIC-HTTP: distribution of Bwd Packet Length Std (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 218.24 | 430.099 | 697.446 | 13830.6 | 31.9% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 218.24 | 430.099 | 696.628 | 9381.07 | 30.6% |
| Botnet Ares | train | 100,045 | 22.9741 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 59.3784 | 0.0% |
| Botnet Ares | validation | 20,424 | 10.1608 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 56.0301 | 0.0% |
| DDoS-HOIC | train | 757,606 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 381.712 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | 431.114 | 482 | 482 | 482 | 482 | 482 | 497.807 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | 431.114 | 482 | 482 | 482 | 482 | 482 | 497.807 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 270.26 | 296.055 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 296.055 | 331 | 331 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS Hulk | train | 1,262,212 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Hulk | validation | 132,699 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 48.0683 | 73.9008 | 73.9008 | 247.523 | 600.428 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 45.7601 | 68.8702 | 73.9008 | 568.105 | 671.146 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 341.37 | 593.66 | 605.631 | 690.183 | 710.95 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 57.223 | 57.228 | 57.3071 | 57.3071 | 285.073 | 633.572 | 641.287 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 936.5 | 1029.72 | 91.3% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 397.459 | 1029.72 | 95.3% |
| SSH-BruteForce | train | 65,938 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| Web Attack | train | 202 | 173.519 | 173.55 | 365.337 | 372.671 | 372.774 | 1184.17 | 2006 | 0.0% |
| Web Attack | validation | 34 | 236.129 | 278.73 | 365.299 | 372.635 | 372.724 | 1325.18 | 1794.22 | 0.0% |

### DDoS-LOIC-HTTP: distribution of Packet Length Mean (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 54.5 | 110 | 170.562 | 767.604 | 4117.16 | 7.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 55.8571 | 117.5 | 170.562 | 718.443 | 4575.53 | 6.8% |
| Botnet Ares | train | 100,045 | 40.7 | 45.5 | 45.5 | 45.5 | 45.5 | 47.9 | 16439.1 | 0.0% |
| Botnet Ares | validation | 20,424 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 5023.7 | 0.0% |
| DDoS-HOIC | train | 757,606 | 96.2308 | 118.2 | 120.8 | 124.4 | 125.1 | 130 | 130 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 100.083 | 118.2 | 120.9 | 124.4 | 125.1 | 130 | 179.643 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 67.8571 | 94.791 | 127.2 | 139.25 | 158.778 | 277.9 | 423.733 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 75.5385 | 93.39 | 123.925 | 136.2 | 150.1 | 292.175 | 461.25 | 0.0% |
| DoS Hulk | train | 1,262,212 | 77.25 | 107.833 | 124 | 127.9 | 130.417 | 166.167 | 228.733 | 0.0% |
| DoS Hulk | validation | 132,699 | 81.7333 | 107.75 | 124.1 | 127.9 | 130.4 | 164.667 | 215.714 | 0.0% |
| DoS Slowloris | train | 5,943 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| DoS Slowloris | validation | 1,088 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 33 | 65.6782 | 72 | 77.1429 | 131.373 | 691.545 | 904.223 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 72 | 72 | 72 | 120.32 | 253.956 | 892.5 | 926.514 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 12.8333 | 12.8333 | 151.149 | 219.476 | 242.579 | 1034.84 | 1072.48 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 43.3125 | 43.3462 | 43.8734 | 43.8734 | 104.288 | 310.681 | 320 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 300 | 389.6 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 203.288 | 387 | 94.2% |
| SSH-BruteForce | train | 65,938 | 88.3269 | 93.7347 | 99.5 | 100.196 | 102.067 | 106.205 | 113.976 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 89.7451 | 93.7347 | 99.5 | 99.8478 | 102.067 | 105.114 | 112.024 | 0.0% |
| Web Attack | train | 202 | 81.5455 | 83.9873 | 490.296 | 490.338 | 792.071 | 802.242 | 803.315 | 0.0% |
| Web Attack | validation | 34 | 105.273 | 198.298 | 490.309 | 490.348 | 791.996 | 794.659 | 794.684 | 0.0% |

### DDoS-LOIC-HTTP: distribution of src_pcr_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | -1 | -0.987913 | -0.729648 | -0.258086 | -0.154473 | 0.627079 | 1 | 4.5% |
| BENIGN | validation | 308,869 | -1 | -0.980776 | -0.698498 | -0.240046 | -0.155975 | 0.647161 | 1 | 4.0% |
| Botnet Ares | train | 100,045 | -0.000152812 | 0.401564 | 0.432967 | 0.432967 | 0.933533 | 0.976444 | 0.986949 | 0.0% |
| Botnet Ares | validation | 20,424 | 0.0947218 | 0.404131 | 0.432967 | 0.432967 | 0.432967 | 0.962142 | 0.972092 | 0.0% |
| DDoS-HOIC | train | 757,606 | -0.855159 | -0.52975 | -0.518217 | -0.514959 | -0.511532 | -0.502687 | -0.46437 | 0.0% |
| DDoS-HOIC | validation | 143,128 | -0.529053 | -0.52626 | -0.515474 | -0.511719 | -0.507596 | -0.497635 | -0.490624 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | -0.95961 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | -0.959697 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | train | 15,792 | -0.361326 | -0.348475 | -0.264201 | -0.237454 | -0.215047 | -0.178473 | -0.169164 | 0.0% |
| DoS GoldenEye | validation | 2,346 | -0.316957 | -0.316595 | -0.270391 | -0.232194 | -0.185398 | -0.170714 | -0.146714 | 0.0% |
| DoS Hulk | train | 1,262,212 | -0.475927 | -0.454922 | -0.410884 | -0.409836 | -0.40886 | -0.402679 | -0.402037 | 0.0% |
| DoS Hulk | validation | 132,699 | -0.415642 | -0.415464 | -0.414159 | -0.412684 | -0.411901 | -0.410344 | -0.410206 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | -0.954774 | -0.906207 | -0.411344 | -0.0201047 | 0.111111 | 0.827014 | 0.934881 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | -0.953994 | -0.939406 | -0.283238 | 0.040404 | 0.322955 | 0.966519 | 0.971779 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | -0.95067 | -0.939378 | -0.562058 | -0.101962 | 0.104942 | 0.962604 | 0.97711 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | -0.3244 | -0.316449 | -0.157287 | -0.10775 | 0.170588 | 0.714914 | 0.741835 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | -0.985165 | -0.961254 | -0.389825 | -0.151626 | 0.149185 | 0.932075 | 1 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | -0.865445 | -0.851444 | -0.097445 | -0.0408087 | -0.03501 | 0.0748215 | 0.133151 | 0.0% |
| SSH-BruteForce | train | 65,938 | -0.16242 | -0.162169 | -0.160808 | -0.159703 | -0.156623 | -0.142525 | -0.141166 | 0.0% |
| SSH-BruteForce | validation | 13,096 | -0.161977 | -0.16185 | -0.161443 | -0.161267 | -0.160671 | -0.156929 | -0.156855 | 0.0% |
| Web Attack | train | 202 | -0.740187 | -0.679025 | -0.543335 | -0.44368 | -0.133952 | -0.0442971 | 0.0708437 | 0.0% |
| Web Attack | validation | 34 | -0.564438 | -0.557702 | -0.543335 | -0.133989 | -0.133939 | 0.0148348 | 0.0880829 | 0.0% |

### DDoS-LOIC-HTTP: distribution of src_rst_syn_ratio_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0.121212 | 0.333333 | 0.490909 | 4 | 57 | 14.8% |
| BENIGN | validation | 308,869 | 0 | 0 | 0.122807 | 0.333333 | 0.492308 | 4 | 43 | 14.8% |
| Botnet Ares | train | 100,045 | 0 | 0 | 0 | 0 | 0 | 0 | 0.047619 | 99.1% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | train | 757,606 | 0 | 0 | 0 | 0 | 0 | 0 | 0.000208899 | 99.7% |
| DDoS-HOIC | validation | 143,128 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | 0.333333 | 0.488055 | 0.499458 | 0.499461 | 0.499463 | 0.499469 | 0.499658 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | 0.487805 | 0.488082 | 0.499458 | 0.499461 | 0.499463 | 0.499468 | 0.49947 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0.261438 | 0.324487 | 0.452287 | 0.471212 | 0.486127 | 0.498785 | 0.499157 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 0.450445 | 0.451587 | 0.457704 | 0.468871 | 0.485217 | 0.49234 | 0.492439 | 0.0% |
| DoS Hulk | train | 1,262,212 | 0 | 0 | 0.00161386 | 0.00197517 | 0.00241959 | 0.00306737 | 0.00314131 | 1.6% |
| DoS Hulk | validation | 132,699 | 0.00133184 | 0.0013324 | 0.00141456 | 0.00159148 | 0.00166689 | 0.00198022 | 0.0019964 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0.17089 | 0.188103 | 0.216015 | 0.257629 | 0.263658 | 2.3% |
| DoS Slowloris | validation | 1,088 | 0.16315 | 0.16457 | 0.174888 | 0.198984 | 0.232179 | 0.241389 | 0.243534 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0.147494 | 0.222496 | 7.57 | 9 | 44.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0.204724 | 0.279283 | 10.2 | 12 | 35.5% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 0.106383 | 0.2 | 0.302373 | 0.4 | 31.1% |
| Infiltration - Dropbox Download | validation | 7 | 0.179775 | 0.180989 | 0.202767 | 0.214008 | 0.267608 | 0.836695 | 0.869693 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0.122746 | 0.485315 | 0.823216 | 0.893253 | 0.9986 | 1 | 0.2% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0.145455 | 0.175887 | 0.660232 | 0.827789 | 0.894192 | 0.944537 | 0.951323 | 0.0% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0.909091 | 99.2% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 0 | 0 | 0 | 0 | 0 | 0.142857 | 0.2 | 98.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

### DDoS-LOIC-HTTP: distribution of Fwd PSH Flags (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 3 | 5 | 13 | 2941 | 27.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 3 | 5 | 12 | 436 | 26.0% |
| Botnet Ares | train | 100,045 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 20,424 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1 | 1 | 1 | 1 | 1 | 1 | 5 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 1 | 1 | 1 | 1 | 1 | 9 | 11 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1 | 1 | 1 | 1 | 1 | 9 | 10 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 1 | 1 | 1 | 1 | 3 | 7 | 0.0% |
| DoS Hulk | validation | 132,699 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 2 | 11 | 11 | 11 | 11 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 2 | 11 | 11 | 11 | 11 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 2 | 2 | 2 | 2 | 10.25 | 32.14 | 33 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 2 | 2 | 2 | 8 | 14.5 | 29.6 | 32 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2 | 2 | 4 | 6 | 21 | 366.4 | 472 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 7 | 7.36 | 19.5 | 26 | 26 | 26 | 26 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 4 | 20 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 3 | 20 | 94.1% |
| SSH-BruteForce | train | 65,938 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |

### DDoS-LOIC-HTTP: distribution of src_unique_dst_ip_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 1 | 1 | 3 | 10 | 30 | 270 | 424 | 0.0% |
| BENIGN | validation | 308,869 | 1 | 1 | 3 | 10 | 31 | 282 | 402 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 1 | 1 | 1 | 2 | 5 | 7 | 0.0% |
| Botnet Ares | validation | 20,424 | 1 | 1 | 1 | 1 | 2 | 5 | 6 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | train | 15,792 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | validation | 132,699 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 2 | 4 | 8 | 54.69 | 103 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 2.5 | 6 | 10 | 128.2 | 166 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2 | 2 | 8 | 11 | 19 | 34 | 34 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 3 | 3.12 | 5 | 6 | 7.5 | 24.04 | 25 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 1 | 3 | 5 | 8 | 11 | 140 | 165 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 2 | 3 | 5 | 6 | 9 | 23 | 31 | 0.0% |
| SSH-BruteForce | train | 65,938 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

## DDoS-LOIC-UDP

- Near-perfect in: logistic_regression, random_forest_unweighted
- Validation rows: 259
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Fwd Packet/Bulk Avg | forward | 1.0000 | 1.0000 | 1.0000 |
| Total Length of Fwd Packet | forward | 1.0000 | 0.9614 | 0.9803 |
| Packet Length Mean | not direction-specific | 0.9283 | 1.0000 | 0.9628 |
| Average Packet Size | not direction-specific | 0.9283 | 1.0000 | 0.9628 |
| Fwd Act Data Pkts | forward | 0.8662 | 1.0000 | 0.9283 |
| Fwd Bytes/Bulk Avg | forward | 0.8119 | 1.0000 | 0.8962 |
| Packet Length Max | not direction-specific | 0.7896 | 1.0000 | 0.8825 |
| pair_fwd_bytes_std_60s | not direction-specific | 0.7842 | 0.8417 | 0.8119 |

### Top features

- **single feature:** Fwd Packet/Bulk Avg, Total Length of Fwd Packet, Packet Length Mean, Average Packet Size, Fwd Act Data Pkts
- **random_forest_unweighted permutation:** no feature lowered F1
- **logistic_regression coefficient:** Fwd Packet/Bulk Avg, Fwd Act Data Pkts, Total Fwd Packet, Fwd Bytes/Bulk Avg, pair_fwd_bytes_std_60s

### DDoS-LOIC-UDP: distribution of Fwd Packet/Bulk Avg (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 0 | 0 | 0 | 651 | 99.0% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 0 | 0 | 0 | 471 | 99.1% |
| Botnet Ares | train | 100,045 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 99.5% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 99.7% |
| DDoS-HOIC | train | 757,606 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | validation | 143,128 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 100.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DDoS-LOIC-UDP** | train | 1,769 | 1699 | 1822.36 | 107956 | 124976 | 138347 | 200589 | 309629 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 259 | 1786 | 1817.5 | 110341 | 120857 | 135350 | 163546 | 164721 | 0.0% |
| DoS GoldenEye | train | 15,792 | 0 | 0 | 0 | 0 | 0 | 5 | 5 | 95.7% |
| DoS GoldenEye | validation | 2,346 | 0 | 0 | 0 | 0 | 0 | 5 | 5 | 92.7% |
| DoS Hulk | train | 1,262,212 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 99.5% |
| DoS Hulk | validation | 132,699 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 99.6% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 5 | 5 | 5 | 5 | 44.2% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 5 | 5 | 5 | 5 | 44.1% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 4.25 | 8 | 70 | 67.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 4 | 5 | 18.5 | 23 | 45.2% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 0 | 0 | 28.8 | 33 | 80.3% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 5.64 | 6 | 85.7% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 99.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 99.6% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

### DDoS-LOIC-UDP: distribution of Total Length of Fwd Packet (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 77 | 449 | 1144 | 9190 | 8.61017e+06 | 7.5% |
| BENIGN | validation | 308,869 | 0 | 0 | 77 | 459 | 1144 | 7872.88 | 687691 | 7.0% |
| Botnet Ares | train | 100,045 | 278 | 326 | 326 | 326 | 326 | 326 | 658893 | 0.0% |
| Botnet Ares | validation | 20,424 | 285 | 326 | 326 | 326 | 326 | 326 | 300039 | 0.0% |
| DDoS-HOIC | train | 757,606 | 73 | 247 | 273 | 309 | 316 | 365 | 365 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 247 | 247 | 274 | 309 | 316 | 365 | 1580 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| **DDoS-LOIC-UDP** | train | 1,769 | 54368 | 58315.5 | 3.50662e+06 | 4.00438e+06 | 4.43299e+06 | 6.41885e+06 | 9.90813e+06 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 259 | 57152 | 58160 | 3.53091e+06 | 3.86742e+06 | 4.3312e+06 | 5.23347e+06 | 5.27107e+06 | 0.0% |
| DoS GoldenEye | train | 15,792 | 215 | 252 | 355 | 416 | 503 | 3759.09 | 7410 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 223 | 246.45 | 357 | 419 | 512 | 4196.85 | 6990 | 0.0% |
| DoS Hulk | train | 1,262,212 | 280 | 289 | 326 | 351 | 373 | 1083 | 2814 | 0.0% |
| DoS Hulk | validation | 132,699 | 280 | 289 | 325 | 351 | 373 | 1062 | 2292 | 0.0% |
| DoS Slowloris | train | 5,943 | 8 | 8 | 16 | 2530 | 2530 | 2530 | 2530 | 0.0% |
| DoS Slowloris | validation | 1,088 | 8 | 8 | 16 | 2530 | 2530 | 2530 | 2530 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 320 | 320 | 320 | 320 | 4401.25 | 12669.3 | 115783 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 320 | 320 | 320 | 2992 | 6464 | 28894.9 | 37696 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 77 | 77 | 510 | 620 | 1855 | 1.48248e+06 | 1.52846e+06 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 981 | 1033.62 | 1858 | 1858 | 1858 | 3004.8 | 3078 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1200 | 1500 | 87.9% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 677 | 1500 | 94.3% |
| SSH-BruteForce | train | 65,938 | 1912 | 1912 | 1912 | 1928 | 1944 | 2008 | 2024 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1912 | 1912 | 1912 | 1928 | 1928 | 1976 | 2008 | 0.0% |
| Web Attack | train | 202 | 483 | 487.17 | 54995 | 54995 | 56083 | 56330 | 56330 | 0.0% |
| Web Attack | validation | 34 | 630 | 631.32 | 54995 | 54995 | 56083 | 56330 | 56330 | 0.0% |

### DDoS-LOIC-UDP: distribution of Packet Length Mean (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 54.5 | 110 | 170.562 | 767.604 | 4117.16 | 7.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 55.8571 | 117.5 | 170.562 | 718.443 | 4575.53 | 6.8% |
| Botnet Ares | train | 100,045 | 40.7 | 45.5 | 45.5 | 45.5 | 45.5 | 47.9 | 16439.1 | 0.0% |
| Botnet Ares | validation | 20,424 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 5023.7 | 0.0% |
| DDoS-HOIC | train | 757,606 | 96.2308 | 118.2 | 120.8 | 124.4 | 125.1 | 130 | 130 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 100.083 | 118.2 | 120.9 | 124.4 | 125.1 | 130 | 179.643 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| **DDoS-LOIC-UDP** | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 67.8571 | 94.791 | 127.2 | 139.25 | 158.778 | 277.9 | 423.733 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 75.5385 | 93.39 | 123.925 | 136.2 | 150.1 | 292.175 | 461.25 | 0.0% |
| DoS Hulk | train | 1,262,212 | 77.25 | 107.833 | 124 | 127.9 | 130.417 | 166.167 | 228.733 | 0.0% |
| DoS Hulk | validation | 132,699 | 81.7333 | 107.75 | 124.1 | 127.9 | 130.4 | 164.667 | 215.714 | 0.0% |
| DoS Slowloris | train | 5,943 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| DoS Slowloris | validation | 1,088 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 33 | 65.6782 | 72 | 77.1429 | 131.373 | 691.545 | 904.223 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 72 | 72 | 72 | 120.32 | 253.956 | 892.5 | 926.514 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 12.8333 | 12.8333 | 151.149 | 219.476 | 242.579 | 1034.84 | 1072.48 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 43.3125 | 43.3462 | 43.8734 | 43.8734 | 104.288 | 310.681 | 320 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 300 | 389.6 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 203.288 | 387 | 94.2% |
| SSH-BruteForce | train | 65,938 | 88.3269 | 93.7347 | 99.5 | 100.196 | 102.067 | 106.205 | 113.976 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 89.7451 | 93.7347 | 99.5 | 99.8478 | 102.067 | 105.114 | 112.024 | 0.0% |
| Web Attack | train | 202 | 81.5455 | 83.9873 | 490.296 | 490.338 | 792.071 | 802.242 | 803.315 | 0.0% |
| Web Attack | validation | 34 | 105.273 | 198.298 | 490.309 | 490.348 | 791.996 | 794.659 | 794.684 | 0.0% |

### DDoS-LOIC-UDP: distribution of Average Packet Size (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 54.5 | 110 | 170.562 | 767.604 | 4117.16 | 7.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 55.8571 | 117.5 | 170.562 | 718.443 | 4575.53 | 6.8% |
| Botnet Ares | train | 100,045 | 40.7 | 45.5 | 45.5 | 45.5 | 45.5 | 47.9 | 16439.1 | 0.0% |
| Botnet Ares | validation | 20,424 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 5023.7 | 0.0% |
| DDoS-HOIC | train | 757,606 | 96.2308 | 118.2 | 120.8 | 124.4 | 125.1 | 130 | 130 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 100.083 | 118.2 | 120.9 | 124.4 | 125.1 | 130 | 179.643 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 162.333 | 0.0% |
| **DDoS-LOIC-UDP** | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 67.8571 | 94.791 | 127.2 | 139.25 | 158.778 | 277.9 | 423.733 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 75.5385 | 93.39 | 123.925 | 136.2 | 150.1 | 292.175 | 461.25 | 0.0% |
| DoS Hulk | train | 1,262,212 | 77.25 | 107.833 | 124 | 127.9 | 130.417 | 166.167 | 228.733 | 0.0% |
| DoS Hulk | validation | 132,699 | 81.7333 | 107.75 | 124.1 | 127.9 | 130.4 | 164.667 | 215.714 | 0.0% |
| DoS Slowloris | train | 5,943 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| DoS Slowloris | validation | 1,088 | 4 | 4 | 4 | 140.556 | 140.556 | 148.824 | 148.824 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 33 | 65.6782 | 72 | 77.1429 | 131.373 | 691.545 | 904.223 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 72 | 72 | 72 | 120.32 | 253.956 | 892.5 | 926.514 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 12.8333 | 12.8333 | 151.149 | 219.476 | 242.579 | 1034.84 | 1072.48 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 43.3125 | 43.3462 | 43.8734 | 43.8734 | 104.288 | 310.681 | 320 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 300 | 389.6 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 203.288 | 387 | 94.2% |
| SSH-BruteForce | train | 65,938 | 88.3269 | 93.7347 | 99.5 | 100.196 | 102.067 | 106.205 | 113.976 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 89.7451 | 93.7347 | 99.5 | 99.8478 | 102.067 | 105.114 | 112.024 | 0.0% |
| Web Attack | train | 202 | 81.5455 | 83.9873 | 490.296 | 490.338 | 792.071 | 802.242 | 803.315 | 0.0% |
| Web Attack | validation | 34 | 105.273 | 198.298 | 490.309 | 490.348 | 791.996 | 794.659 | 794.684 | 0.0% |

### DDoS-LOIC-UDP: distribution of Fwd Act Data Pkts (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 1 | 4 | 5 | 19 | 5351 | 17.1% |
| BENIGN | validation | 308,869 | 0 | 0 | 1 | 4 | 5 | 18 | 3770 | 15.4% |
| Botnet Ares | train | 100,045 | 1 | 1 | 1 | 1 | 1 | 1 | 22 | 0.0% |
| Botnet Ares | validation | 20,424 | 1 | 1 | 1 | 1 | 1 | 1 | 35 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1 | 1 | 1 | 1 | 1 | 1 | 5 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-LOIC-UDP** | train | 1,769 | 1698 | 1821.36 | 109581 | 125136 | 138530 | 200588 | 309628 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 259 | 1785 | 1816.5 | 110340 | 120856 | 135349 | 163545 | 164720 | 0.0% |
| DoS GoldenEye | train | 15,792 | 1 | 1 | 1 | 1 | 1 | 9 | 11 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1 | 1 | 1 | 1 | 1 | 9 | 10 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 1 | 1 | 1 | 1 | 3 | 7 | 0.0% |
| DoS Hulk | validation | 132,699 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 1 | 11 | 11 | 11 | 11 | 10.6% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 1 | 11 | 11 | 11 | 11 | 11.9% |
| Infiltration - Communication Victim Attacker | train | 144 | 2 | 2 | 2 | 2 | 12 | 32.57 | 104 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 2 | 2 | 2 | 10 | 15 | 38.7 | 42 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 1 | 1 | 4 | 6 | 20 | 1281 | 1389 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 7 | 7.3 | 18.5 | 25 | 25 | 25 | 25 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 3 | 6 | 88.5% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 3 | 4 | 94.5% |
| SSH-BruteForce | train | 65,938 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |

### DDoS-LOIC-UDP: distribution of Total Fwd Packet (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 1 | 3 | 8 | 11 | 47 | 58091 | 0.1% |
| BENIGN | validation | 308,869 | 0 | 1 | 3 | 8 | 10 | 40 | 10053 | 0.1% |
| Botnet Ares | train | 100,045 | 5 | 5 | 5 | 5 | 5 | 5 | 26 | 0.0% |
| Botnet Ares | validation | 20,424 | 5 | 5 | 5 | 5 | 5 | 5 | 39 | 0.0% |
| DDoS-HOIC | train | 757,606 | 5 | 5 | 5 | 5 | 5 | 5 | 6 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 5 | 5 | 5 | 5 | 5 | 6 | 9 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 4 | 5 | 5 | 5 | 5 | 5 | 6 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 4 | 5 | 5 | 5 | 5 | 5 | 7 | 0.0% |
| **DDoS-LOIC-UDP** | train | 1,769 | 1699 | 1822.36 | 109582 | 125137 | 138531 | 200589 | 309629 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 259 | 1786 | 1817.5 | 110341 | 120857 | 135350 | 163546 | 164721 | 0.0% |
| DoS GoldenEye | train | 15,792 | 5 | 5 | 5 | 6 | 6 | 14 | 18 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 5 | 5 | 6 | 6 | 6 | 14 | 16 | 0.0% |
| DoS Hulk | train | 1,262,212 | 5 | 5 | 5 | 5 | 6 | 8 | 12 | 0.0% |
| DoS Hulk | validation | 132,699 | 5 | 5 | 5 | 5 | 6 | 7 | 11 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 2 | 14 | 15 | 16 | 16 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 2 | 14 | 15 | 16 | 16 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 2 | 2.43 | 4 | 4 | 13.25 | 109.83 | 293 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 3 | 3.3 | 4 | 11 | 17 | 127.7 | 155 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 4 | 4 | 10 | 11 | 42 | 1534.2 | 1722 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 15 | 15.42 | 37 | 52 | 52 | 52 | 52 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 1 | 1 | 1 | 1 | 1 | 8 | 20 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 1 | 1 | 1 | 1 | 1 | 8 | 20 | 0.0% |
| SSH-BruteForce | train | 65,938 | 20 | 21 | 23 | 23 | 24 | 27 | 29 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 20 | 21 | 23 | 23 | 24 | 27 | 28 | 0.0% |
| Web Attack | train | 202 | 6 | 6 | 155 | 155 | 205 | 206 | 207 | 0.0% |
| Web Attack | validation | 34 | 6 | 6.33 | 155 | 155 | 206 | 206 | 206 | 0.0% |

### DDoS-LOIC-UDP: distribution of Fwd Bytes/Bulk Avg (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 0 | 0 | 0 | 4.30476e+06 | 99.0% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 0 | 0 | 0 | 687660 | 99.1% |
| Botnet Ares | train | 100,045 | 0 | 0 | 0 | 0 | 0 | 0 | 658893 | 99.5% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 0 | 0 | 0 | 0 | 300039 | 99.7% |
| DDoS-HOIC | train | 757,606 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | validation | 143,128 | 0 | 0 | 0 | 0 | 0 | 0 | 1260 | 100.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DDoS-LOIC-UDP** | train | 1,769 | 54368 | 58315.5 | 3.45459e+06 | 3.99923e+06 | 4.4271e+06 | 6.41885e+06 | 9.90813e+06 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 259 | 57152 | 58160 | 3.53091e+06 | 3.86742e+06 | 4.3312e+06 | 5.23347e+06 | 5.27107e+06 | 0.0% |
| DoS GoldenEye | train | 15,792 | 0 | 0 | 0 | 0 | 0 | 2445 | 3750 | 95.7% |
| DoS GoldenEye | validation | 2,346 | 0 | 0 | 0 | 0 | 0 | 2540 | 3560 | 92.7% |
| DoS Hulk | train | 1,262,212 | 0 | 0 | 0 | 0 | 0 | 0 | 2090 | 99.5% |
| DoS Hulk | validation | 132,699 | 0 | 0 | 0 | 0 | 0 | 0 | 2085 | 99.6% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 1150 | 1150 | 1150 | 1150 | 44.2% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 1150 | 1150 | 1150 | 1150 | 44.1% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 1784.25 | 7342.48 | 101344 | 67.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 952 | 2488 | 24243.2 | 33440 | 45.2% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 0 | 0 | 25209.2 | 27692 | 80.3% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 1373.34 | 1461 | 85.7% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 0 | 1200 | 99.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 0 | 1200 | 99.6% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

### DDoS-LOIC-UDP: distribution of pair_fwd_bytes_std_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 0 | 19.753 | 1889.09 | 1.0669e+06 | 52.0% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 0 | 20.0492 | 1699.26 | 197481 | 52.8% |
| Botnet Ares | train | 100,045 | 0 | 0 | 0 | 0 | 27941.6 | 82444.7 | 111233 | 54.3% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 0 | 0 | 0 | 42979.8 | 50625.3 | 80.8% |
| DDoS-HOIC | train | 757,606 | 0 | 23.533 | 27.4101 | 28.9216 | 30.4678 | 47.5561 | 121 | 0.1% |
| DDoS-HOIC | validation | 143,128 | 20.7979 | 23.5271 | 29.1391 | 33.5385 | 49.322 | 87.5323 | 91.3324 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DDoS-LOIC-UDP** | train | 1,769 | 0 | 0 | 134592 | 200714 | 274393 | 1.0239e+06 | 1.22673e+06 | 10.1% |
| **DDoS-LOIC-UDP** | validation | 259 | 0 | 0 | 160394 | 209472 | 272517 | 371122 | 395776 | 10.8% |
| DoS GoldenEye | train | 15,792 | 84.4615 | 94.6252 | 513.98 | 586.021 | 626.172 | 692.852 | 723.922 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 363.835 | 366.203 | 536.48 | 633.681 | 738.019 | 782.094 | 815.974 | 0.0% |
| DoS Hulk | train | 1,262,212 | 0 | 57.3931 | 148.875 | 150.487 | 153.632 | 166.069 | 167.106 | 0.0% |
| DoS Hulk | validation | 132,699 | 138.158 | 138.828 | 139.864 | 142.815 | 144.972 | 148.637 | 148.892 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 1143.3 | 1211.75 | 1245.86 | 1261.36 | 1262.76 | 1.3% |
| DoS Slowloris | validation | 1,088 | 1070.01 | 1104.28 | 1205 | 1238.05 | 1249.31 | 1259.49 | 1260 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 585.747 | 158117 | 733107 | 744278 | 41.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 412.19 | 438.5 | 85.7% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 225.632 | 472.759 | 85.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 225.803 | 314.06 | 92.8% |
| SSH-BruteForce | train | 65,938 | 0 | 11.9608 | 14.8104 | 17.0992 | 21.3367 | 33.6651 | 36.6323 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 12.4868 | 12.7766 | 13.5451 | 14.0183 | 15.1514 | 23.2472 | 23.4563 | 0.0% |
| Web Attack | train | 202 | 0 | 0 | 123.5 | 488.998 | 27174.5 | 27174.5 | 27174.5 | 5.4% |
| Web Attack | validation | 34 | 0 | 0 | 123.5 | 13649 | 27174.5 | 27174.5 | 27174.5 | 11.8% |

## DoS GoldenEye

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 2,346
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Total Length of Bwd Packet | backward | 0.8243 | 1.0000 | 0.9037 |
| Bwd Packet Length Max | backward | 0.7553 | 1.0000 | 0.8606 |
| Bwd Packet Length Std | backward | 0.8613 | 0.6351 | 0.7311 |
| Bwd Packet Length Mean | backward | 0.4610 | 0.8384 | 0.5949 |
| Bwd Segment Size Avg | backward | 0.4610 | 0.8384 | 0.5949 |
| Packet Length Max | not direction-specific | 0.2813 | 0.9979 | 0.4389 |
| Active Min | not direction-specific | 0.1814 | 0.8099 | 0.2964 |
| Idle Min | not direction-specific | 0.1581 | 0.8397 | 0.2661 |

### Top features

- **single feature:** Total Length of Bwd Packet, Bwd Packet Length Max, Bwd Packet Length Std, Bwd Packet Length Mean, Bwd Segment Size Avg
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1

### DoS GoldenEye: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 168 | 768 | 1731 | 66107.2 | 1.56199e+08 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 170 | 860 | 1727 | 50936.1 | 2.84205e+07 | 11.3% |
| Botnet Ares | train | 100,045 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| Botnet Ares | validation | 20,424 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 1928 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 1928 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 15,792 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| **DoS GoldenEye** | validation | 2,346 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 256 | 256 | 256 | 237767 | 518386 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 256 | 256 | 256 | 321433 | 415058 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 3383 | 4099 | 4577 | 369439 | 500903 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 1607 | 1607.06 | 1608 | 1608 | 2702 | 9967.98 | 10362 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1880 | 3906 | 90.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 1548.52 | 3760 | 95.1% |
| SSH-BruteForce | train | 65,938 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| Web Attack | train | 202 | 386 | 388 | 72481.2 | 72492 | 189914 | 195108 | 195341 | 0.0% |
| Web Attack | validation | 34 | 528 | 1677.72 | 72485.2 | 72495.5 | 189908 | 190019 | 190022 | 0.0% |

### DoS GoldenEye: distribution of Bwd Packet Length Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 118 | 488 | 1173 | 1884 | 64240 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 121 | 706 | 1173 | 1884 | 51100 | 11.3% |
| Botnet Ares | train | 100,045 | 112 | 112 | 112 | 112 | 112 | 112 | 136 | 0.0% |
| Botnet Ares | validation | 20,424 | 112 | 112 | 112 | 112 | 112 | 112 | 123 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 15,792 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| **DoS GoldenEye** | validation | 2,346 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 128 | 128 | 128 | 947.01 | 1460 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 128 | 128 | 128 | 1460 | 1460 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 1460 | 1460 | 1460 | 1460 | 1460 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 256 | 256 | 256 | 256 | 858.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 90.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 976 | 1880 | 95.1% |
| SSH-BruteForce | train | 65,938 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 202 | 386 | 388 | 1068 | 1853.5 | 1935 | 2920 | 4012 | 0.0% |
| Web Attack | validation | 34 | 528 | 706.2 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### DoS GoldenEye: distribution of Bwd Packet Length Std (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 218.24 | 430.099 | 697.446 | 13830.6 | 31.9% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 218.24 | 430.099 | 696.628 | 9381.07 | 30.6% |
| Botnet Ares | train | 100,045 | 22.9741 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 59.3784 | 0.0% |
| Botnet Ares | validation | 20,424 | 10.1608 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 56.0301 | 0.0% |
| DDoS-HOIC | train | 757,606 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 381.712 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 431.114 | 482 | 482 | 482 | 482 | 482 | 497.807 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 431.114 | 482 | 482 | 482 | 482 | 482 | 497.807 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 15,792 | 270.26 | 296.055 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| **DoS GoldenEye** | validation | 2,346 | 296.055 | 331 | 331 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS Hulk | train | 1,262,212 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Hulk | validation | 132,699 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 48.0683 | 73.9008 | 73.9008 | 247.523 | 600.428 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 45.7601 | 68.8702 | 73.9008 | 568.105 | 671.146 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 341.37 | 593.66 | 605.631 | 690.183 | 710.95 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 57.223 | 57.228 | 57.3071 | 57.3071 | 285.073 | 633.572 | 641.287 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 936.5 | 1029.72 | 91.3% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 397.459 | 1029.72 | 95.3% |
| SSH-BruteForce | train | 65,938 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| Web Attack | train | 202 | 173.519 | 173.55 | 365.337 | 372.671 | 372.774 | 1184.17 | 2006 | 0.0% |
| Web Attack | validation | 34 | 236.129 | 278.73 | 365.299 | 372.635 | 372.724 | 1325.18 | 1794.22 | 0.0% |

### DoS GoldenEye: distribution of Bwd Packet Length Mean (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 52.5333 | 146 | 225.857 | 1075.76 | 11028.5 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 56 | 150.455 | 225.857 | 1022.54 | 4729.04 | 11.3% |
| Botnet Ares | train | 100,045 | 5.375 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 40.1667 | 0.0% |
| Botnet Ares | validation | 20,424 | 1.04032 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 40.1667 | 0.0% |
| DDoS-HOIC | train | 757,606 | 133.571 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 155.833 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 192.8 | 241 | 241 | 241 | 241 | 241 | 321.333 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 192.8 | 241 | 241 | 241 | 241 | 241 | 321.333 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 15,792 | 110.333 | 132.4 | 194.4 | 243 | 243 | 324 | 324 | 0.0% |
| **DoS GoldenEye** | validation | 2,346 | 132.4 | 165.5 | 165.5 | 243 | 243 | 324 | 324 | 0.0% |
| DoS Hulk | train | 1,262,212 | 133.571 | 187 | 187 | 187 | 187 | 233.75 | 233.75 | 0.0% |
| DoS Hulk | validation | 132,699 | 133.571 | 187 | 187 | 187 | 187 | 233.75 | 233.75 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 19.6923 | 64 | 64 | 668.474 | 1344.68 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 17.6762 | 44.9231 | 64 | 1245.48 | 1374.36 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 144.486 | 372.737 | 455.444 | 1107.49 | 1243.1 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 57.3929 | 57.5226 | 59.5556 | 59.5556 | 165.332 | 503.278 | 518.1 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 468.25 | 752 | 90.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 209.09 | 752 | 95.1% |
| SSH-BruteForce | train | 65,938 | 111.042 | 115.87 | 115.87 | 115.87 | 126.905 | 126.905 | 133.25 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 111.042 | 115.87 | 115.87 | 115.87 | 126.905 | 126.905 | 133.25 | 0.0% |
| Web Attack | train | 202 | 77.6 | 77.614 | 690.314 | 690.414 | 1808.62 | 1809.73 | 1809.79 | 0.0% |
| Web Attack | validation | 34 | 105.6 | 298.54 | 690.345 | 690.471 | 1808.65 | 1809.7 | 1809.73 | 0.0% |

### DoS GoldenEye: distribution of Bwd Segment Size Avg (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 52.5333 | 146 | 225.857 | 1075.76 | 11028.5 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 56 | 150.455 | 225.857 | 1022.54 | 4729.04 | 11.3% |
| Botnet Ares | train | 100,045 | 5.375 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 40.1667 | 0.0% |
| Botnet Ares | validation | 20,424 | 1.04032 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 40.1667 | 0.0% |
| DDoS-HOIC | train | 757,606 | 133.571 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 155.833 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 192.8 | 241 | 241 | 241 | 241 | 241 | 321.333 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 192.8 | 241 | 241 | 241 | 241 | 241 | 321.333 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 15,792 | 110.333 | 132.4 | 194.4 | 243 | 243 | 324 | 324 | 0.0% |
| **DoS GoldenEye** | validation | 2,346 | 132.4 | 165.5 | 165.5 | 243 | 243 | 324 | 324 | 0.0% |
| DoS Hulk | train | 1,262,212 | 133.571 | 187 | 187 | 187 | 187 | 233.75 | 233.75 | 0.0% |
| DoS Hulk | validation | 132,699 | 133.571 | 187 | 187 | 187 | 187 | 233.75 | 233.75 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 19.6923 | 64 | 64 | 668.474 | 1344.68 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 17.6762 | 44.9231 | 64 | 1245.48 | 1374.36 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 144.486 | 372.737 | 455.444 | 1107.49 | 1243.1 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 57.3929 | 57.5226 | 59.5556 | 59.5556 | 165.332 | 503.278 | 518.1 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 468.25 | 752 | 90.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 209.09 | 752 | 95.1% |
| SSH-BruteForce | train | 65,938 | 111.042 | 115.87 | 115.87 | 115.87 | 126.905 | 126.905 | 133.25 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 111.042 | 115.87 | 115.87 | 115.87 | 126.905 | 126.905 | 133.25 | 0.0% |
| Web Attack | train | 202 | 77.6 | 77.614 | 690.314 | 690.414 | 1808.62 | 1809.73 | 1809.79 | 0.0% |
| Web Attack | validation | 34 | 105.6 | 298.54 | 690.345 | 690.471 | 1808.65 | 1809.7 | 1809.73 | 0.0% |

## DoS Hulk

- Near-perfect in: logistic_regression, random_forest_balanced, random_forest_unweighted
- Validation rows: 132,699
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| pair_flows_60s | not direction-specific | 1.0000 | 1.0000 | 1.0000 |
| src_rst_syn_ratio_60s | not direction-specific | 0.9973 | 1.0000 | 0.9986 |
| FWD Init Win Bytes | forward | 0.8721 | 1.0000 | 0.9317 |
| Bwd Header Length | backward | 0.8611 | 0.9945 | 0.9230 |
| src_flows_60s | not direction-specific | 0.7977 | 1.0000 | 0.8875 |
| Fwd Seg Size Min | forward | 0.7314 | 0.9985 | 0.8443 |
| Total Length of Bwd Packet | backward | 0.4811 | 1.0000 | 0.6496 |
| Bwd Packet Length Max | backward | 0.4809 | 1.0000 | 0.6495 |

### Top features

- **single feature:** pair_flows_60s, src_rst_syn_ratio_60s, FWD Init Win Bytes, Bwd Header Length, src_flows_60s
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** pair_flows_60s
- **logistic_regression coefficient:** pair_flows_60s, src_flows_60s, Fwd Seg Size Min, FIN Flag Count, CWR Flag Count

### DoS Hulk: distribution of pair_flows_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 1 | 1 | 1 | 2 | 10 | 222 | 1981 | 0.0% |
| BENIGN | validation | 308,869 | 1 | 1 | 1 | 2 | 9 | 195 | 640 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 30 | 30 | 30 | 123 | 126 | 129 | 0.0% |
| Botnet Ares | validation | 20,424 | 28 | 30 | 30 | 30 | 30 | 125 | 129 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 758 | 2121 | 2388 | 2397 | 2400 | 2404 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1447 | 1503 | 1663 | 1842 | 1879 | 1937 | 1969 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 203 | 461 | 463 | 465 | 470 | 731 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 430 | 437 | 461 | 463 | 465 | 469 | 471 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DoS GoldenEye | train | 15,792 | 180 | 285 | 1528 | 1762.5 | 1979.25 | 2454.09 | 2601 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1401 | 1420 | 1591 | 1687.5 | 1816.75 | 2207.55 | 2231 | 0.0% |
| **DoS Hulk** | train | 1,262,212 | 1 | 12623.1 | 138340 | 139906 | 141538 | 144436 | 146035 | 0.0% |
| **DoS Hulk** | validation | 132,699 | 136533 | 136594 | 137086 | 137372 | 137876 | 138518 | 138591 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 60.42 | 196 | 260 | 322 | 469 | 561 | 0.0% |
| DoS Slowloris | validation | 1,088 | 146 | 150.87 | 205.75 | 251 | 301 | 362.13 | 366 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 1 | 1 | 1 | 2 | 5 | 8.4 | 9 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1 | 1 | 1 | 1 | 1 | 1.94 | 2 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 1 | 1 | 1 | 2 | 2 | 33 | 74 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 1 | 1 | 1 | 1 | 2 | 26.08 | 40 | 0.0% |
| SSH-BruteForce | train | 65,938 | 1 | 660.37 | 1035 | 1039 | 1043 | 1053 | 1059 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1029 | 1031 | 1034 | 1037 | 1040 | 1047 | 1053 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 2 | 3 | 4 | 4 | 4 | 0.0% |

### DoS Hulk: distribution of src_rst_syn_ratio_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0.121212 | 0.333333 | 0.490909 | 4 | 57 | 14.8% |
| BENIGN | validation | 308,869 | 0 | 0 | 0.122807 | 0.333333 | 0.492308 | 4 | 43 | 14.8% |
| Botnet Ares | train | 100,045 | 0 | 0 | 0 | 0 | 0 | 0 | 0.047619 | 99.1% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | train | 757,606 | 0 | 0 | 0 | 0 | 0 | 0 | 0.000208899 | 99.7% |
| DDoS-HOIC | validation | 143,128 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 0.333333 | 0.488055 | 0.499458 | 0.499461 | 0.499463 | 0.499469 | 0.499658 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 0.487805 | 0.488082 | 0.499458 | 0.499461 | 0.499463 | 0.499468 | 0.49947 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0.261438 | 0.324487 | 0.452287 | 0.471212 | 0.486127 | 0.498785 | 0.499157 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 0.450445 | 0.451587 | 0.457704 | 0.468871 | 0.485217 | 0.49234 | 0.492439 | 0.0% |
| **DoS Hulk** | train | 1,262,212 | 0 | 0 | 0.00161386 | 0.00197517 | 0.00241959 | 0.00306737 | 0.00314131 | 1.6% |
| **DoS Hulk** | validation | 132,699 | 0.00133184 | 0.0013324 | 0.00141456 | 0.00159148 | 0.00166689 | 0.00198022 | 0.0019964 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0.17089 | 0.188103 | 0.216015 | 0.257629 | 0.263658 | 2.3% |
| DoS Slowloris | validation | 1,088 | 0.16315 | 0.16457 | 0.174888 | 0.198984 | 0.232179 | 0.241389 | 0.243534 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0.147494 | 0.222496 | 7.57 | 9 | 44.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0.204724 | 0.279283 | 10.2 | 12 | 35.5% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 0.106383 | 0.2 | 0.302373 | 0.4 | 31.1% |
| Infiltration - Dropbox Download | validation | 7 | 0.179775 | 0.180989 | 0.202767 | 0.214008 | 0.267608 | 0.836695 | 0.869693 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0.122746 | 0.485315 | 0.823216 | 0.893253 | 0.9986 | 1 | 0.2% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0.145455 | 0.175887 | 0.660232 | 0.827789 | 0.894192 | 0.944537 | 0.951323 | 0.0% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0.909091 | 99.2% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 0 | 0 | 0 | 0 | 0 | 0.142857 | 0.2 | 98.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

### DoS Hulk: distribution of FWD Init Win Bytes (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 256 | 8192 | 8192 | 63998 | 65535 | 20.7% |
| BENIGN | validation | 308,869 | 0 | 0 | 256 | 8192 | 8192 | 64240 | 65535 | 19.4% |
| Botnet Ares | train | 100,045 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Botnet Ares | validation | 20,424 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-HOIC | train | 757,606 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| **DoS Hulk** | train | 1,262,212 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| **DoS Hulk** | validation | 132,699 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | train | 5,943 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | validation | 1,088 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 8192 | 8192 | 77.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 6350.3 | 8192 | 77.4% |
| Infiltration - Dropbox Download | train | 61 | 255 | 255 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 254 | 254 | 254.5 | 255 | 257 | 7715.96 | 8192 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 1024 | 1024 | 1024 | 65535 | 65535 | 2.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0.92 | 1024 | 1024 | 1024 | 32768 | 65535 | 1.0% |
| SSH-BruteForce | train | 65,938 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Web Attack | train | 202 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Web Attack | validation | 34 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |

### DoS Hulk: distribution of Bwd Header Length (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | -32712 | 0 | 40 | 152 | 212 | 1580 | 32712 | 1.4% |
| BENIGN | validation | 308,869 | -31548 | 0 | 40 | 152 | 212 | 1432 | 32736 | 1.4% |
| Botnet Ares | train | 100,045 | 92 | 112 | 112 | 112 | 112 | 112 | 492 | 0.0% |
| Botnet Ares | validation | 20,424 | 112 | 112 | 112 | 112 | 112 | 112 | 2492 | 0.0% |
| DDoS-HOIC | train | 757,606 | 112 | 112 | 112 | 112 | 112 | 112 | 152 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 108 | 112 | 112 | 112 | 112 | 112 | 132 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 92 | 92 | 92 | 92 | 92 | 92 | 132 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 92 | 92 | 92 | 92 | 92 | 92 | 132 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 104 | 104 | 136 | 136 | 136 | 156 | 196 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 104 | 104 | 136 | 136 | 136 | 156 | 176 | 0.0% |
| **DoS Hulk** | train | 1,262,212 | 136 | 136 | 168 | 168 | 168 | 168 | 220 | 0.0% |
| **DoS Hulk** | validation | 132,699 | 136 | 136 | 168 | 168 | 168 | 168 | 220 | 0.0% |
| DoS Slowloris | train | 5,943 | 32 | 32 | 64 | 100 | 100 | 136 | 136 | 0.0% |
| DoS Slowloris | validation | 1,088 | 20 | 32 | 64 | 100 | 100 | 100 | 100 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 80 | 80 | 80 | 80 | 245 | 3907.84 | 9232 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 80 | 80 | 80 | 220 | 350 | 4890.4 | 6052 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 40 | 40 | 192 | 212 | 560 | 21369.6 | 25896 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 292 | 298.48 | 470 | 540 | 540 | 558.8 | 560 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 20 | 20 | 20 | 192 | 368 | 7.5% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 20 | 20 | 20 | 184.64 | 368 | 3.7% |
| SSH-BruteForce | train | 65,938 | 648 | 680 | 680 | 744 | 744 | 744 | 776 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 648 | 680 | 680 | 744 | 744 | 744 | 776 | 0.0% |
| Web Attack | train | 202 | 92 | 92 | 2112 | 2112 | 2112 | 2212 | 2212 | 0.0% |
| Web Attack | validation | 34 | 112 | 112 | 2112 | 2112 | 2112 | 2112 | 2112 | 0.0% |

### DoS Hulk: distribution of src_flows_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 1 | 1 | 10 | 42 | 106 | 640 | 4183 | 0.0% |
| BENIGN | validation | 308,869 | 1 | 1 | 10 | 41 | 105 | 757 | 8728 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 30 | 30 | 32 | 124 | 128 | 131 | 0.0% |
| Botnet Ares | validation | 20,424 | 28 | 30 | 30 | 30 | 32 | 127 | 129 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 758 | 2121 | 2388 | 2397 | 2400 | 2404 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1447 | 1503 | 1663 | 1842 | 1879 | 1937 | 1969 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 203 | 461 | 463 | 465 | 470 | 731 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 430 | 437 | 461 | 463 | 465 | 469 | 471 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DoS GoldenEye | train | 15,792 | 180 | 285 | 1528 | 1762.5 | 1979.25 | 2454.09 | 2601 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1401 | 1420 | 1591 | 1687.5 | 1816.75 | 2207.55 | 2231 | 0.0% |
| **DoS Hulk** | train | 1,262,212 | 1 | 12623.1 | 138340 | 139906 | 141538 | 144436 | 146035 | 0.0% |
| **DoS Hulk** | validation | 132,699 | 136533 | 136594 | 137086 | 137372 | 137876 | 138518 | 138591 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 60.42 | 196 | 260 | 322 | 469 | 561 | 0.0% |
| DoS Slowloris | validation | 1,088 | 146 | 150.87 | 205.75 | 251 | 301 | 362.13 | 366 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 3.75 | 12.5 | 94.25 | 438.29 | 1822 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 5 | 22 | 100 | 839.1 | 1083 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2 | 2 | 18 | 83 | 129 | 161.4 | 162 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 19 | 23.14 | 93.5 | 105 | 117.5 | 2013.46 | 2134 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 2 | 32 | 267 | 864 | 1751 | 4026.34 | 4222 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 34 | 43 | 328 | 732 | 1490 | 2522.08 | 2570 | 0.0% |
| SSH-BruteForce | train | 65,938 | 31 | 660.37 | 1035 | 1039 | 1043 | 1053 | 1059 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1029 | 1031 | 1034 | 1037 | 1040 | 1047 | 1053 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 2 | 3 | 4 | 4 | 4 | 0.0% |

### DoS Hulk: distribution of Fwd Seg Size Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 8 | 20 | 20 | 20 | 28 | 48 | 1.0% |
| BENIGN | validation | 308,869 | 0 | 8 | 20 | 20 | 20 | 28 | 44 | 0.9% |
| Botnet Ares | train | 100,045 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Botnet Ares | validation | 20,424 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | train | 757,606 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DoS GoldenEye | train | 15,792 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DoS Hulk** | train | 1,262,212 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DoS Hulk** | validation | 132,699 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | train | 5,943 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | validation | 1,088 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 77.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 77.4% |
| Infiltration - Dropbox Download | train | 61 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 8 | 24 | 24 | 24 | 40 | 40 | 0.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 19.04 | 24 | 24 | 24 | 40 | 40 | 0.3% |
| SSH-BruteForce | train | 65,938 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Web Attack | train | 202 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Web Attack | validation | 34 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |

### DoS Hulk: distribution of FIN Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 0 | 2 | 2 | 18 | 58.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 0 | 2 | 2 | 11 | 59.9% |
| Botnet Ares | train | 100,045 | 1 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| Botnet Ares | validation | 20,424 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DDoS-HOIC | train | 757,606 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 24.7% |
| DoS GoldenEye | validation | 2,346 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 14.3% |
| **DoS Hulk** | train | 1,262,212 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| **DoS Hulk** | validation | 132,699 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 0.7 | 1 | 96.8% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 2 | 2 | 3 | 3 | 44.3% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 4 | 20 | 88.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 2 | 20 | 94.1% |
| SSH-BruteForce | train | 65,938 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| Web Attack | train | 202 | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 1.0% |
| Web Attack | validation | 34 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |

### DoS Hulk: distribution of CWR Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 0 | 1 | 2 | 9 | 60.9% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 0 | 1 | 2 | 8 | 57.9% |
| Botnet Ares | train | 100,045 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 20,424 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | validation | 2,346 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS Hulk** | train | 1,262,212 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS Hulk** | validation | 132,699 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 97.2% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 0.7 | 1 | 96.8% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 24.6% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0.94 | 1 | 85.7% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 2 | 7 | 87.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 2 | 6 | 93.8% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

## DoS Slowloris

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 1,088
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Total Length of Fwd Packet | forward | 0.8849 | 0.8483 | 0.8663 |
| Fwd Bytes/Bulk Avg | forward | 0.9351 | 0.5294 | 0.6761 |
| Fwd Bulk Rate Avg | forward | 0.9065 | 0.5349 | 0.6728 |
| Bwd IAT Min | backward | 0.5251 | 0.8741 | 0.6561 |
| Bwd IAT Max | backward | 0.4923 | 0.8217 | 0.6157 |
| FWD Init Win Bytes | forward | 1.0000 | 0.4412 | 0.6122 |
| Fwd Packet Length Min | forward | 1.0000 | 0.4403 | 0.6114 |
| Idle Std | not direction-specific | 0.6789 | 0.5441 | 0.6041 |

### Top features

- **single feature:** Total Length of Fwd Packet, Fwd Bytes/Bulk Avg, Fwd Bulk Rate Avg, Bwd IAT Min, Bwd IAT Max
- **random_forest_balanced permutation:** src_pcr_60s, Fwd Seg Size Min, Dst Port
- **random_forest_unweighted permutation:** Fwd Seg Size Min, Dst Port, Bwd Packet Length Max, Flow Bytes/s, Bwd Packet Length Std

### DoS Slowloris: distribution of Total Length of Fwd Packet (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 77 | 449 | 1144 | 9190 | 8.61017e+06 | 7.5% |
| BENIGN | validation | 308,869 | 0 | 0 | 77 | 459 | 1144 | 7872.88 | 687691 | 7.0% |
| Botnet Ares | train | 100,045 | 278 | 326 | 326 | 326 | 326 | 326 | 658893 | 0.0% |
| Botnet Ares | validation | 20,424 | 285 | 326 | 326 | 326 | 326 | 326 | 300039 | 0.0% |
| DDoS-HOIC | train | 757,606 | 73 | 247 | 273 | 309 | 316 | 365 | 365 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 247 | 247 | 274 | 309 | 316 | 365 | 1580 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 54368 | 58315.5 | 3.50662e+06 | 4.00438e+06 | 4.43299e+06 | 6.41885e+06 | 9.90813e+06 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 57152 | 58160 | 3.53091e+06 | 3.86742e+06 | 4.3312e+06 | 5.23347e+06 | 5.27107e+06 | 0.0% |
| DoS GoldenEye | train | 15,792 | 215 | 252 | 355 | 416 | 503 | 3759.09 | 7410 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 223 | 246.45 | 357 | 419 | 512 | 4196.85 | 6990 | 0.0% |
| DoS Hulk | train | 1,262,212 | 280 | 289 | 326 | 351 | 373 | 1083 | 2814 | 0.0% |
| DoS Hulk | validation | 132,699 | 280 | 289 | 325 | 351 | 373 | 1062 | 2292 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 8 | 8 | 16 | 2530 | 2530 | 2530 | 2530 | 0.0% |
| **DoS Slowloris** | validation | 1,088 | 8 | 8 | 16 | 2530 | 2530 | 2530 | 2530 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 320 | 320 | 320 | 320 | 4401.25 | 12669.3 | 115783 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 320 | 320 | 320 | 2992 | 6464 | 28894.9 | 37696 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 77 | 77 | 510 | 620 | 1855 | 1.48248e+06 | 1.52846e+06 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 981 | 1033.62 | 1858 | 1858 | 1858 | 3004.8 | 3078 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1200 | 1500 | 87.9% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 677 | 1500 | 94.3% |
| SSH-BruteForce | train | 65,938 | 1912 | 1912 | 1912 | 1928 | 1944 | 2008 | 2024 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1912 | 1912 | 1912 | 1928 | 1928 | 1976 | 2008 | 0.0% |
| Web Attack | train | 202 | 483 | 487.17 | 54995 | 54995 | 56083 | 56330 | 56330 | 0.0% |
| Web Attack | validation | 34 | 630 | 631.32 | 54995 | 54995 | 56083 | 56330 | 56330 | 0.0% |

### DoS Slowloris: distribution of Fwd Bytes/Bulk Avg (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 0 | 0 | 0 | 4.30476e+06 | 99.0% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 0 | 0 | 0 | 687660 | 99.1% |
| Botnet Ares | train | 100,045 | 0 | 0 | 0 | 0 | 0 | 0 | 658893 | 99.5% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 0 | 0 | 0 | 0 | 300039 | 99.7% |
| DDoS-HOIC | train | 757,606 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | validation | 143,128 | 0 | 0 | 0 | 0 | 0 | 0 | 1260 | 100.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | train | 1,769 | 54368 | 58315.5 | 3.45459e+06 | 3.99923e+06 | 4.4271e+06 | 6.41885e+06 | 9.90813e+06 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 57152 | 58160 | 3.53091e+06 | 3.86742e+06 | 4.3312e+06 | 5.23347e+06 | 5.27107e+06 | 0.0% |
| DoS GoldenEye | train | 15,792 | 0 | 0 | 0 | 0 | 0 | 2445 | 3750 | 95.7% |
| DoS GoldenEye | validation | 2,346 | 0 | 0 | 0 | 0 | 0 | 2540 | 3560 | 92.7% |
| DoS Hulk | train | 1,262,212 | 0 | 0 | 0 | 0 | 0 | 0 | 2090 | 99.5% |
| DoS Hulk | validation | 132,699 | 0 | 0 | 0 | 0 | 0 | 0 | 2085 | 99.6% |
| **DoS Slowloris** | train | 5,943 | 0 | 0 | 0 | 1150 | 1150 | 1150 | 1150 | 44.2% |
| **DoS Slowloris** | validation | 1,088 | 0 | 0 | 0 | 1150 | 1150 | 1150 | 1150 | 44.1% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 1784.25 | 7342.48 | 101344 | 67.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 952 | 2488 | 24243.2 | 33440 | 45.2% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 0 | 0 | 25209.2 | 27692 | 80.3% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 1373.34 | 1461 | 85.7% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 0 | 1200 | 99.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 0 | 1200 | 99.6% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

### DoS Slowloris: distribution of Fwd Bulk Rate Avg (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 0 | 0 | 0 | 2.7785e+09 | 99.0% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 0 | 0 | 0 | 2.92e+09 | 99.1% |
| Botnet Ares | train | 100,045 | 0 | 0 | 0 | 0 | 0 | 0 | 5.20379e+07 | 99.5% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 0 | 0 | 0 | 0 | 7.06359e+07 | 99.7% |
| DDoS-HOIC | train | 757,606 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | validation | 143,128 | 0 | 0 | 0 | 0 | 0 | 0 | 1105 | 100.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | train | 1,769 | 453 | 485.68 | 29284 | 33440 | 37013 | 53558.1 | 82641 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 476 | 484.48 | 29472.5 | 32309 | 36112.5 | 43700 | 43968 | 0.0% |
| DoS GoldenEye | train | 15,792 | 0 | 0 | 0 | 0 | 0 | 1546.09 | 3367 | 95.7% |
| DoS GoldenEye | validation | 2,346 | 0 | 0 | 0 | 0 | 0 | 1747.5 | 2744 | 92.7% |
| DoS Hulk | train | 1,262,212 | 0 | 0 | 0 | 0 | 0 | 0 | 2018 | 99.5% |
| DoS Hulk | validation | 132,699 | 0 | 0 | 0 | 0 | 0 | 0 | 1800 | 99.6% |
| **DoS Slowloris** | train | 5,943 | 0 | 0 | 0 | 683 | 691 | 692 | 1108 | 44.2% |
| **DoS Slowloris** | validation | 1,088 | 0 | 0 | 0 | 651 | 669 | 692.13 | 932 | 44.1% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 3093.5 | 3.39005e+07 | 4.32727e+08 | 67.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 1978 | 4104.5 | 2.48679e+07 | 3.54989e+07 | 45.2% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 0 | 0 | 2.48358e+06 | 2.69892e+06 | 80.3% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 943876 | 1.00412e+06 | 85.7% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 0 | 3209 | 99.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 0 | 2135 | 99.6% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

### DoS Slowloris: distribution of Bwd IAT Min (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 1 | 55 | 95608.5 | 5.30305e+07 | 1.19999e+08 | 24.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 1 | 128 | 103907 | 5.21752e+07 | 1.19995e+08 | 23.0% |
| Botnet Ares | train | 100,045 | 0 | 0 | 1 | 15 | 33 | 99 | 871 | 5.6% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 1 | 16 | 34 | 93 | 896 | 5.2% |
| DDoS-HOIC | train | 757,606 | 11 | 18 | 23 | 26 | 28 | 84 | 2747 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 11 | 17 | 22 | 25 | 29 | 237 | 5095 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 11 | 16 | 22 | 25 | 33 | 84 | 2060 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 12 | 16 | 22 | 26 | 34 | 95 | 1624 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 190 | 226 | 335 | 509 | 1177 | 5.00306e+06 | 6.85334e+06 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 213 | 224.45 | 344 | 1015.5 | 2530.5 | 5.00328e+06 | 6.22556e+06 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 16 | 24 | 27 | 43 | 27616 | 65162 | 0.0% |
| DoS Hulk | validation | 132,699 | 5 | 16 | 24 | 27 | 43 | 31160.2 | 64176 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 0 | 0 | 3.09967e+07 | 3.09983e+07 | 9.99994e+07 | 1.17247e+08 | 1.19464e+08 | 10.6% |
| **DoS Slowloris** | validation | 1,088 | 0 | 0 | 3.09969e+07 | 3.09988e+07 | 1.00002e+08 | 1.05168e+08 | 1.17239e+08 | 11.9% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0.43 | 357 | 51597 | 52971.5 | 213890 | 240147 | 1.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 294.5 | 49637 | 51759 | 57040 | 58291 | 6.5% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 1 | 17 | 544602 | 1.0245e+06 | 39.3% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 1.2 | 60.5 | 102 | 171 | 184.34 | 185 | 14.3% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 3.01474e+06 | 6.12702e+06 | 80.5% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 3.00424e+06 | 3.01182e+06 | 90.9% |
| SSH-BruteForce | train | 65,938 | 3 | 6 | 8 | 10 | 13 | 29 | 592 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 3 | 6 | 8 | 10 | 13 | 29 | 696 | 0.0% |
| Web Attack | train | 202 | 2 | 3 | 30 | 36 | 42.75 | 2954.53 | 3535 | 0.0% |
| Web Attack | validation | 34 | 25 | 25 | 27 | 33 | 39.75 | 482.8 | 496 | 0.0% |

### DoS Slowloris: distribution of Bwd IAT Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 631 | 953125 | 1.00326e+07 | 8.81014e+07 | 1.19999e+08 | 13.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 10488 | 953149 | 1.00311e+07 | 8.79433e+07 | 1.19995e+08 | 12.4% |
| Botnet Ares | train | 100,045 | 5023 | 7979 | 9265 | 9825 | 10369 | 25563.2 | 3.4233e+07 | 0.0% |
| Botnet Ares | validation | 20,424 | 6080 | 8433.69 | 9648 | 10197.5 | 10662 | 21200.5 | 149495 | 0.0% |
| DDoS-HOIC | train | 757,606 | 476 | 1312 | 3184 | 11689.5 | 21079 | 74793 | 185582 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 649 | 1366 | 14509 | 49631 | 105669 | 592836 | 3.85566e+06 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 301 | 549210 | 1.07657e+06 | 1.31882e+06 | 1.51807e+06 | 1.88775e+06 | 1.95487e+06 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 581909 | 729727 | 1.13528e+06 | 1.2985e+06 | 1.47294e+06 | 1.79944e+06 | 1.95712e+06 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 955362 | 5.00022e+06 | 5.00388e+06 | 6.5783e+06 | 6.95451e+06 | 1.03009e+08 | 1.11427e+08 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 3.70349e+06 | 5.0002e+06 | 5.00432e+06 | 6.56226e+06 | 6.92907e+06 | 1.03917e+08 | 1.0396e+08 | 0.0% |
| DoS Hulk | train | 1,262,212 | 443 | 21782.1 | 50473 | 66664 | 94220 | 541230 | 7.86496e+06 | 0.0% |
| DoS Hulk | validation | 132,699 | 951 | 26136.9 | 51916 | 67754 | 93740 | 534059 | 4.01804e+06 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 0 | 0 | 7.51122e+07 | 7.60717e+07 | 9.99995e+07 | 1.17247e+08 | 1.19464e+08 | 10.6% |
| **DoS Slowloris** | validation | 1,088 | 0 | 0 | 7.53415e+07 | 7.63455e+07 | 1.00002e+08 | 1.05168e+08 | 1.17239e+08 | 11.9% |
| Infiltration - Communication Victim Attacker | train | 144 | 32715 | 557029 | 6.00998e+07 | 6.01024e+07 | 6.01044e+07 | 7.07591e+07 | 9.89057e+07 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 23725 | 4.702e+06 | 6.00964e+07 | 6.01022e+07 | 6.01058e+07 | 6.23924e+07 | 6.24458e+07 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 1 | 16 | 109508 | 6.15334e+06 | 5.47013e+07 | 5.88856e+07 | 5.89617e+07 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 5.95235e+06 | 5.95616e+06 | 6.07015e+06 | 6.34202e+06 | 3.24267e+07 | 5.8847e+07 | 5.88763e+07 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1.59996e+07 | 2.19964e+07 | 80.2% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 1.59996e+07 | 1.60003e+07 | 90.7% |
| SSH-BruteForce | train | 65,938 | 55858 | 79303.8 | 117922 | 136852 | 160063 | 241458 | 400597 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 56309 | 81791.8 | 118278 | 137302 | 160256 | 244091 | 315524 | 0.0% |
| Web Attack | train | 202 | 1.00961e+06 | 1.0121e+06 | 1.02478e+06 | 1.16183e+06 | 1.31415e+06 | 5.00518e+06 | 5.0052e+06 | 0.0% |
| Web Attack | validation | 34 | 1.01837e+06 | 1.01842e+06 | 1.02736e+06 | 1.16739e+06 | 1.23341e+06 | 5.00379e+06 | 5.0052e+06 | 0.0% |

### DoS Slowloris: distribution of src_pcr_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | -1 | -0.987913 | -0.729648 | -0.258086 | -0.154473 | 0.627079 | 1 | 4.5% |
| BENIGN | validation | 308,869 | -1 | -0.980776 | -0.698498 | -0.240046 | -0.155975 | 0.647161 | 1 | 4.0% |
| Botnet Ares | train | 100,045 | -0.000152812 | 0.401564 | 0.432967 | 0.432967 | 0.933533 | 0.976444 | 0.986949 | 0.0% |
| Botnet Ares | validation | 20,424 | 0.0947218 | 0.404131 | 0.432967 | 0.432967 | 0.432967 | 0.962142 | 0.972092 | 0.0% |
| DDoS-HOIC | train | 757,606 | -0.855159 | -0.52975 | -0.518217 | -0.514959 | -0.511532 | -0.502687 | -0.46437 | 0.0% |
| DDoS-HOIC | validation | 143,128 | -0.529053 | -0.52626 | -0.515474 | -0.511719 | -0.507596 | -0.497635 | -0.490624 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | -0.95961 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | -0.959697 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | -0.95935 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | train | 15,792 | -0.361326 | -0.348475 | -0.264201 | -0.237454 | -0.215047 | -0.178473 | -0.169164 | 0.0% |
| DoS GoldenEye | validation | 2,346 | -0.316957 | -0.316595 | -0.270391 | -0.232194 | -0.185398 | -0.170714 | -0.146714 | 0.0% |
| DoS Hulk | train | 1,262,212 | -0.475927 | -0.454922 | -0.410884 | -0.409836 | -0.40886 | -0.402679 | -0.402037 | 0.0% |
| DoS Hulk | validation | 132,699 | -0.415642 | -0.415464 | -0.414159 | -0.412684 | -0.411901 | -0.410344 | -0.410206 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DoS Slowloris** | validation | 1,088 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | -0.954774 | -0.906207 | -0.411344 | -0.0201047 | 0.111111 | 0.827014 | 0.934881 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | -0.953994 | -0.939406 | -0.283238 | 0.040404 | 0.322955 | 0.966519 | 0.971779 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | -0.95067 | -0.939378 | -0.562058 | -0.101962 | 0.104942 | 0.962604 | 0.97711 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | -0.3244 | -0.316449 | -0.157287 | -0.10775 | 0.170588 | 0.714914 | 0.741835 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | -0.985165 | -0.961254 | -0.389825 | -0.151626 | 0.149185 | 0.932075 | 1 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | -0.865445 | -0.851444 | -0.097445 | -0.0408087 | -0.03501 | 0.0748215 | 0.133151 | 0.0% |
| SSH-BruteForce | train | 65,938 | -0.16242 | -0.162169 | -0.160808 | -0.159703 | -0.156623 | -0.142525 | -0.141166 | 0.0% |
| SSH-BruteForce | validation | 13,096 | -0.161977 | -0.16185 | -0.161443 | -0.161267 | -0.160671 | -0.156929 | -0.156855 | 0.0% |
| Web Attack | train | 202 | -0.740187 | -0.679025 | -0.543335 | -0.44368 | -0.133952 | -0.0442971 | 0.0708437 | 0.0% |
| Web Attack | validation | 34 | -0.564438 | -0.557702 | -0.543335 | -0.133989 | -0.133939 | 0.0148348 | 0.0880829 | 0.0% |

### DoS Slowloris: distribution of Fwd Seg Size Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 8 | 20 | 20 | 20 | 28 | 48 | 1.0% |
| BENIGN | validation | 308,869 | 0 | 8 | 20 | 20 | 20 | 28 | 44 | 0.9% |
| Botnet Ares | train | 100,045 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Botnet Ares | validation | 20,424 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | train | 757,606 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DoS GoldenEye | train | 15,792 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | train | 1,262,212 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | validation | 132,699 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DoS Slowloris** | validation | 1,088 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 77.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 77.4% |
| Infiltration - Dropbox Download | train | 61 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 8 | 24 | 24 | 24 | 40 | 40 | 0.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 19.04 | 24 | 24 | 24 | 40 | 40 | 0.3% |
| SSH-BruteForce | train | 65,938 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Web Attack | train | 202 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Web Attack | validation | 34 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |

### DoS Slowloris: distribution of Dst Port (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 53 | 80 | 443 | 3389 | 3389 | 65280 | 0.4% |
| BENIGN | validation | 308,869 | 0 | 53 | 80 | 443 | 3389 | 3389 | 65188 | 0.4% |
| Botnet Ares | train | 100,045 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| Botnet Ares | validation | 20,424 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| DDoS-HOIC | train | 757,606 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | train | 15,792 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | train | 1,262,212 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | validation | 132,699 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| **DoS Slowloris** | validation | 1,088 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 6 | 545 | 2701 | 8009 | 57797 | 65389 | 0.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 4 | 1045 | 3077 | 8083 | 58080 | 65389 | 0.3% |
| SSH-BruteForce | train | 65,938 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| Web Attack | train | 202 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Web Attack | validation | 34 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |

### DoS Slowloris: distribution of Bwd Packet Length Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 118 | 488 | 1173 | 1884 | 64240 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 121 | 706 | 1173 | 1884 | 51100 | 11.3% |
| Botnet Ares | train | 100,045 | 112 | 112 | 112 | 112 | 112 | 112 | 136 | 0.0% |
| Botnet Ares | validation | 20,424 | 112 | 112 | 112 | 112 | 112 | 112 | 123 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS Slowloris** | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 128 | 128 | 128 | 947.01 | 1460 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 128 | 128 | 128 | 1460 | 1460 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 1460 | 1460 | 1460 | 1460 | 1460 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 256 | 256 | 256 | 256 | 858.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 90.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 976 | 1880 | 95.1% |
| SSH-BruteForce | train | 65,938 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 202 | 386 | 388 | 1068 | 1853.5 | 1935 | 2920 | 4012 | 0.0% |
| Web Attack | validation | 34 | 528 | 706.2 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### DoS Slowloris: distribution of Flow Bytes/s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 43.8282 | 866.337 | 3609.75 | 685322 | 1.74e+08 | 7.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 50.4743 | 870.982 | 3005.74 | 674861 | 2.92e+09 | 6.8% |
| Botnet Ares | train | 100,045 | 13.2905 | 16818.5 | 37224.9 | 39049.1 | 41202.6 | 47985.7 | 2.71816e+07 | 0.0% |
| Botnet Ares | validation | 20,424 | 3076.62 | 19675 | 36307.1 | 37779.7 | 39689.5 | 44809.9 | 2.12049e+07 | 0.0% |
| DDoS-HOIC | train | 757,606 | 4070.05 | 15043.3 | 43383.5 | 81380.4 | 264304 | 478926 | 971038 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 130.65 | 1389.38 | 10205.2 | 19711.5 | 70087.5 | 453018 | 803934 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 9.49851 | 11.2782 | 29.469 | 43.587 | 82.282 | 593.022 | 2034.03 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 10.419 | 11.4891 | 30.2576 | 44.4199 | 83.2438 | 567.661 | 1633.91 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 453.606 | 486.269 | 29284.7 | 33419.2 | 37009.2 | 53558.8 | 82641.1 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 476.712 | 484.851 | 29462.1 | 32309.8 | 36112.8 | 43700.6 | 43968.9 | 0.0% |
| DoS GoldenEye | train | 15,792 | 10.5903 | 14.0383 | 72.9204 | 135.377 | 192.984 | 299.544 | 611.507 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 12.0388 | 16.1758 | 39.7612 | 64.9134 | 147.945 | 293.05 | 464.603 | 0.0% |
| DoS Hulk | train | 1,262,212 | 79.0876 | 1090.51 | 7054.84 | 9289.19 | 12053.2 | 34740.4 | 1.23496e+06 | 0.0% |
| DoS Hulk | validation | 132,699 | 79.0054 | 1074.56 | 7035.13 | 9113.58 | 11526.3 | 25720.4 | 546589 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 0.133931 | 0.136464 | 0.160001 | 23.4125 | 23.6435 | 4e+06 | 8e+06 | 0.0% |
| **DoS Slowloris** | validation | 1,088 | 0.136473 | 0.152138 | 0.159997 | 23.3769 | 23.6032 | 4e+06 | 7.93333e+07 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 9.49745 | 9.5074 | 9.56667 | 9.56695 | 68.4489 | 5949.87 | 46268.7 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 9.56432 | 9.565 | 9.56701 | 69.8994 | 84.174 | 45245.9 | 61678.4 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2.31619 | 2.79224 | 41.6421 | 1916.71 | 25079.9 | 49322.5 | 49844.3 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 29.3508 | 29.3698 | 29.6818 | 29.9542 | 35.2479 | 134.783 | 140.801 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 142582 | 9.85714e+06 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 45390.3 | 2.13402e+06 | 94.2% |
| SSH-BruteForce | train | 65,938 | 8119.55 | 10773.6 | 11895 | 12259.5 | 13031.5 | 17006.9 | 46811.5 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 9018.38 | 10669.6 | 11864.7 | 12225.9 | 12944.7 | 16906.7 | 41786.5 | 0.0% |
| Web Attack | train | 202 | 179.112 | 184.249 | 2244.86 | 2267.8 | 4310.4 | 4647.46 | 4879.8 | 0.0% |
| Web Attack | validation | 34 | 231.123 | 461.015 | 2245.49 | 2263.91 | 4280.09 | 4346.86 | 4349 | 0.0% |

### DoS Slowloris: distribution of Bwd Packet Length Std (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 218.24 | 430.099 | 697.446 | 13830.6 | 31.9% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 218.24 | 430.099 | 696.628 | 9381.07 | 30.6% |
| Botnet Ares | train | 100,045 | 22.9741 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 59.3784 | 0.0% |
| Botnet Ares | validation | 20,424 | 10.1608 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 56.0301 | 0.0% |
| DDoS-HOIC | train | 757,606 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 381.712 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 431.114 | 482 | 482 | 482 | 482 | 482 | 497.807 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 431.114 | 482 | 482 | 482 | 482 | 482 | 497.807 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 270.26 | 296.055 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 296.055 | 331 | 331 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS Hulk | train | 1,262,212 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Hulk | validation | 132,699 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS Slowloris** | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 48.0683 | 73.9008 | 73.9008 | 247.523 | 600.428 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 45.7601 | 68.8702 | 73.9008 | 568.105 | 671.146 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 341.37 | 593.66 | 605.631 | 690.183 | 710.95 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 57.223 | 57.228 | 57.3071 | 57.3071 | 285.073 | 633.572 | 641.287 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 936.5 | 1029.72 | 91.3% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 397.459 | 1029.72 | 95.3% |
| SSH-BruteForce | train | 65,938 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| Web Attack | train | 202 | 173.519 | 173.55 | 365.337 | 372.671 | 372.774 | 1184.17 | 2006 | 0.0% |
| Web Attack | validation | 34 | 236.129 | 278.73 | 365.299 | 372.635 | 372.724 | 1325.18 | 1794.22 | 0.0% |

## Infiltration - NMAP Portscan

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 4,193
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| src_unique_dst_port_60s | not direction-specific | 0.8977 | 1.0000 | 0.9461 |
| Fwd Seg Size Min | forward | 0.7208 | 0.8865 | 0.7951 |
| Total TCP Flow Time | not direction-specific | 0.6296 | 0.8593 | 0.7267 |
| FWD Init Win Bytes | forward | 0.3119 | 0.8822 | 0.4609 |
| Flow Duration | not direction-specific | 0.2489 | 0.8495 | 0.3850 |
| Flow IAT Mean | not direction-specific | 0.2339 | 0.7281 | 0.3540 |
| Fwd Header Length | forward | 0.2128 | 0.8793 | 0.3427 |
| Dst Port | not direction-specific | 0.2096 | 0.5748 | 0.3071 |

### Top features

- **single feature:** src_unique_dst_port_60s, Fwd Seg Size Min, Total TCP Flow Time, FWD Init Win Bytes, Flow Duration
- **random_forest_balanced permutation:** src_unique_dst_port_60s, Dst Port, FWD Init Win Bytes, src_rst_syn_ratio_60s
- **random_forest_unweighted permutation:** src_unique_dst_port_60s, Dst Port

### Infiltration - NMAP Portscan: distribution of src_unique_dst_port_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 1 | 1 | 1 | 2 | 3 | 6 | 1009 | 0.0% |
| BENIGN | validation | 308,869 | 1 | 1 | 1 | 2 | 3 | 6 | 35 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 1 | 1 | 1 | 2 | 5 | 7 | 0.0% |
| Botnet Ares | validation | 20,424 | 1 | 1 | 1 | 1 | 2 | 5 | 6 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | train | 15,792 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | validation | 132,699 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 2 | 3 | 13.25 | 17.57 | 890 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 2.5 | 4 | 15 | 18.7 | 19 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2 | 2 | 3 | 3 | 3 | 19.4 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 3 | 3.48 | 12.5 | 14 | 15.5 | 949.42 | 1009 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 36,084 | 1 | 5 | 105 | 584.5 | 1005 | 1010 | 1010 | 0.0% |
| **Infiltration - NMAP Portscan** | validation | 4,193 | 9 | 11 | 214 | 565 | 955 | 1011 | 1011 | 0.0% |
| SSH-BruteForce | train | 65,938 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

### Infiltration - NMAP Portscan: distribution of Fwd Seg Size Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 8 | 20 | 20 | 20 | 28 | 48 | 1.0% |
| BENIGN | validation | 308,869 | 0 | 8 | 20 | 20 | 20 | 28 | 44 | 0.9% |
| Botnet Ares | train | 100,045 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Botnet Ares | validation | 20,424 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | train | 757,606 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DoS GoldenEye | train | 15,792 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | train | 1,262,212 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | validation | 132,699 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | train | 5,943 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | validation | 1,088 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 77.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 77.4% |
| Infiltration - Dropbox Download | train | 61 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 36,084 | 0 | 8 | 24 | 24 | 24 | 40 | 40 | 0.4% |
| **Infiltration - NMAP Portscan** | validation | 4,193 | 0 | 19.04 | 24 | 24 | 24 | 40 | 40 | 0.3% |
| SSH-BruteForce | train | 65,938 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Web Attack | train | 202 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Web Attack | validation | 34 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |

### Infiltration - NMAP Portscan: distribution of Total TCP Flow Time (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 52949 | 2.34848e+06 | 9.01107e+07 | 3.36061e+09 | 2.31102e+10 | 20.0% |
| BENIGN | validation | 308,869 | 0 | 0 | 89715 | 2.40472e+06 | 9.01078e+07 | 2.2234e+10 | 2.8147e+10 | 18.9% |
| Botnet Ares | train | 100,045 | 7279 | 9771 | 11058 | 11660 | 12237 | 30441 | 3.4235e+07 | 0.0% |
| Botnet Ares | validation | 20,424 | 7850 | 10264.2 | 11474 | 12048.5 | 12539 | 23611.1 | 151465 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1243 | 2589 | 4674 | 15211 | 28479 | 81523.8 | 306139 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1525 | 2739 | 17623.2 | 62878.5 | 121285 | 1.00072e+06 | 9.30704e+06 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 483768 | 1.6593e+06 | 1.19671e+07 | 2.25973e+07 | 3.34196e+07 | 8.76263e+07 | 2.21229e+09 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 602236 | 1.73343e+06 | 1.18377e+07 | 2.21845e+07 | 3.25515e+07 | 8.57453e+07 | 2.10606e+09 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 5.04194e+06 | 5.04686e+06 | 6.99607e+06 | 1.14793e+07 | 2.08417e+07 | 1.37294e+09 | 1.43596e+09 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 5.04568e+06 | 6.49632e+06 | 1.36854e+07 | 2.81024e+07 | 5.6246e+07 | 1.40592e+09 | 1.406e+09 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1047 | 36878.1 | 106295 | 137810 | 181347 | 1.23215e+06 | 1.56561e+07 | 0.0% |
| DoS Hulk | validation | 132,699 | 2404 | 49704.8 | 111148 | 140547 | 181910 | 1.28198e+06 | 1.55455e+07 | 0.0% |
| DoS Slowloris | train | 5,943 | 578 | 2.9111e+07 | 1.07199e+08 | 1.08158e+08 | 7.23073e+08 | 1.75711e+09 | 1.83192e+09 | 0.0% |
| DoS Slowloris | validation | 1,088 | 6.36388e+07 | 1.0627e+08 | 1.07438e+08 | 1.08997e+08 | 1.98644e+09 | 2.16423e+09 | 2.18738e+09 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 6.78755e+07 | 8.65625e+07 | 1.77263e+09 | 5.16347e+09 | 9.46481e+09 | 1.3596e+10 | 1.37682e+10 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 6.13323e+07 | 1.07967e+08 | 1.1806e+09 | 3.02099e+09 | 1.43096e+10 | 1.51469e+10 | 1.51705e+10 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 92468 | 93453.2 | 184036 | 7.29648e+07 | 1.17841e+08 | 1.27433e+09 | 1.34896e+09 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1.17918e+08 | 1.24355e+08 | 8.47968e+08 | 1.59126e+09 | 1.77468e+09 | 1.94942e+09 | 1.95672e+09 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 36,084 | 0 | 0 | 231 | 270 | 5327.75 | 3.09962e+07 | 3.29555e+07 | 2.0% |
| **Infiltration - NMAP Portscan** | validation | 4,193 | 0 | 0.92 | 218 | 240 | 278 | 3.09968e+07 | 3.10011e+07 | 1.0% |
| SSH-BruteForce | train | 65,938 | 98117 | 270681 | 353261 | 375468 | 386929 | 427201 | 567642 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 109916 | 272150 | 354888 | 375606 | 386856 | 430615 | 507519 | 0.0% |
| Web Attack | train | 202 | 5.0025e+06 | 5.00531e+06 | 5.60798e+07 | 5.65687e+07 | 5.70065e+07 | 6.16859e+07 | 6.36042e+07 | 0.0% |
| Web Attack | validation | 34 | 5.00773e+06 | 5.00859e+06 | 5.65884e+07 | 5.67859e+07 | 5.72013e+07 | 6.20599e+07 | 6.30326e+07 | 0.0% |

### Infiltration - NMAP Portscan: distribution of FWD Init Win Bytes (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 256 | 8192 | 8192 | 63998 | 65535 | 20.7% |
| BENIGN | validation | 308,869 | 0 | 0 | 256 | 8192 | 8192 | 64240 | 65535 | 19.4% |
| Botnet Ares | train | 100,045 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Botnet Ares | validation | 20,424 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-HOIC | train | 757,606 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | train | 1,262,212 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | validation | 132,699 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | train | 5,943 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | validation | 1,088 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0 | 0 | 8192 | 8192 | 77.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0 | 0 | 6350.3 | 8192 | 77.4% |
| Infiltration - Dropbox Download | train | 61 | 255 | 255 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 254 | 254 | 254.5 | 255 | 257 | 7715.96 | 8192 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 36,084 | 0 | 0 | 1024 | 1024 | 1024 | 65535 | 65535 | 2.0% |
| **Infiltration - NMAP Portscan** | validation | 4,193 | 0 | 0.92 | 1024 | 1024 | 1024 | 32768 | 65535 | 1.0% |
| SSH-BruteForce | train | 65,938 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Web Attack | train | 202 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Web Attack | validation | 34 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |

### Infiltration - NMAP Portscan: distribution of Flow Duration (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 796 | 94755 | 1.87304e+06 | 6.00121e+07 | 1.18914e+08 | 1.2e+08 | 0.0% |
| BENIGN | validation | 308,869 | 1 | 863 | 98125 | 1.97851e+06 | 5.00674e+07 | 1.18914e+08 | 1.2e+08 | 0.0% |
| Botnet Ares | train | 100,045 | 7279 | 9771 | 11058 | 11660 | 12237 | 30441 | 3.4235e+07 | 0.0% |
| Botnet Ares | validation | 20,424 | 7850 | 10264.2 | 11474 | 12048.5 | 12539 | 23611.1 | 151465 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1243 | 2589 | 4674 | 15211 | 28479 | 81523.8 | 306139 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1525 | 2739 | 17623.2 | 62878.5 | 121285 | 1.00072e+06 | 9.30704e+06 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 483768 | 1.6593e+06 | 1.19589e+07 | 2.25761e+07 | 3.33917e+07 | 8.72476e+07 | 1.03595e+08 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 602236 | 1.73343e+06 | 1.18207e+07 | 2.2158e+07 | 3.25237e+07 | 8.56467e+07 | 9.44429e+07 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1.19229e+08 | 1.1938e+08 | 1.19679e+08 | 1.19791e+08 | 1.1992e+08 | 1.2e+08 | 1.2e+08 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1.19337e+08 | 1.19367e+08 | 1.19734e+08 | 1.19835e+08 | 1.19936e+08 | 1.2e+08 | 1.2e+08 | 0.0% |
| DoS GoldenEye | train | 15,792 | 5.04194e+06 | 5.04686e+06 | 6.99571e+06 | 1.14046e+07 | 2.0732e+07 | 1.09284e+08 | 1.16441e+08 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 5.04568e+06 | 6.47857e+06 | 1.00683e+07 | 2.09096e+07 | 2.82873e+07 | 1.08931e+08 | 1.08981e+08 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1047 | 36878.1 | 106295 | 137810 | 181347 | 1.23215e+06 | 1.56561e+07 | 0.0% |
| DoS Hulk | validation | 132,699 | 2404 | 49704.8 | 111148 | 140547 | 181910 | 1.28198e+06 | 1.55455e+07 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 2 | 9.99998e+07 | 1.06911e+08 | 1.07838e+08 | 1.17247e+08 | 1.19464e+08 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 2 | 1.00007e+08 | 1.06603e+08 | 1.08029e+08 | 1.1029e+08 | 1.17239e+08 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 38190 | 663446 | 6.0208e+07 | 6.02103e+07 | 6.73484e+07 | 1.18196e+08 | 1.19866e+08 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 29362 | 5.66612e+06 | 6.02085e+07 | 6.71446e+07 | 8.34519e+07 | 1.17995e+08 | 1.19385e+08 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 18144 | 18171.6 | 179714 | 5.42843e+07 | 1.06824e+08 | 1.1879e+08 | 1.19795e+08 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 9.54539e+07 | 9.66603e+07 | 1.15651e+08 | 1.16716e+08 | 1.17356e+08 | 1.18079e+08 | 1.18089e+08 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 36,084 | 1 | 1 | 233 | 274 | 48088.8 | 3.09962e+07 | 3.29555e+07 | 0.0% |
| **Infiltration - NMAP Portscan** | validation | 4,193 | 1 | 3 | 219 | 241 | 280 | 3.09968e+07 | 3.10011e+07 | 0.0% |
| SSH-BruteForce | train | 65,938 | 98117 | 270681 | 353261 | 375468 | 386929 | 427201 | 567642 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 109916 | 272150 | 354888 | 375606 | 386856 | 430615 | 507519 | 0.0% |
| Web Attack | train | 202 | 5.0025e+06 | 5.00531e+06 | 5.60798e+07 | 5.65687e+07 | 5.70065e+07 | 6.16859e+07 | 6.36042e+07 | 0.0% |
| Web Attack | validation | 34 | 5.00773e+06 | 5.00859e+06 | 5.65884e+07 | 5.67859e+07 | 5.72013e+07 | 6.20599e+07 | 6.30326e+07 | 0.0% |

### Infiltration - NMAP Portscan: distribution of Dst Port (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 53 | 80 | 443 | 3389 | 3389 | 65280 | 0.4% |
| BENIGN | validation | 308,869 | 0 | 53 | 80 | 443 | 3389 | 3389 | 65188 | 0.4% |
| Botnet Ares | train | 100,045 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| Botnet Ares | validation | 20,424 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| DDoS-HOIC | train | 757,606 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | train | 15,792 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | train | 1,262,212 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | validation | 132,699 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | train | 5,943 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | validation | 1,088 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 36,084 | 0 | 6 | 545 | 2701 | 8009 | 57797 | 65389 | 0.4% |
| **Infiltration - NMAP Portscan** | validation | 4,193 | 0 | 4 | 1045 | 3077 | 8083 | 58080 | 65389 | 0.3% |
| SSH-BruteForce | train | 65,938 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| Web Attack | train | 202 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Web Attack | validation | 34 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |

### Infiltration - NMAP Portscan: distribution of src_rst_syn_ratio_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0.121212 | 0.333333 | 0.490909 | 4 | 57 | 14.8% |
| BENIGN | validation | 308,869 | 0 | 0 | 0.122807 | 0.333333 | 0.492308 | 4 | 43 | 14.8% |
| Botnet Ares | train | 100,045 | 0 | 0 | 0 | 0 | 0 | 0 | 0.047619 | 99.1% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | train | 757,606 | 0 | 0 | 0 | 0 | 0 | 0 | 0.000208899 | 99.7% |
| DDoS-HOIC | validation | 143,128 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 0.333333 | 0.488055 | 0.499458 | 0.499461 | 0.499463 | 0.499469 | 0.499658 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 0.487805 | 0.488082 | 0.499458 | 0.499461 | 0.499463 | 0.499468 | 0.49947 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0.261438 | 0.324487 | 0.452287 | 0.471212 | 0.486127 | 0.498785 | 0.499157 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 0.450445 | 0.451587 | 0.457704 | 0.468871 | 0.485217 | 0.49234 | 0.492439 | 0.0% |
| DoS Hulk | train | 1,262,212 | 0 | 0 | 0.00161386 | 0.00197517 | 0.00241959 | 0.00306737 | 0.00314131 | 1.6% |
| DoS Hulk | validation | 132,699 | 0.00133184 | 0.0013324 | 0.00141456 | 0.00159148 | 0.00166689 | 0.00198022 | 0.0019964 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0.17089 | 0.188103 | 0.216015 | 0.257629 | 0.263658 | 2.3% |
| DoS Slowloris | validation | 1,088 | 0.16315 | 0.16457 | 0.174888 | 0.198984 | 0.232179 | 0.241389 | 0.243534 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 0 | 0.147494 | 0.222496 | 7.57 | 9 | 44.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 0 | 0.204724 | 0.279283 | 10.2 | 12 | 35.5% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 0.106383 | 0.2 | 0.302373 | 0.4 | 31.1% |
| Infiltration - Dropbox Download | validation | 7 | 0.179775 | 0.180989 | 0.202767 | 0.214008 | 0.267608 | 0.836695 | 0.869693 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 36,084 | 0 | 0.122746 | 0.485315 | 0.823216 | 0.893253 | 0.9986 | 1 | 0.2% |
| **Infiltration - NMAP Portscan** | validation | 4,193 | 0.145455 | 0.175887 | 0.660232 | 0.827789 | 0.894192 | 0.944537 | 0.951323 | 0.0% |
| SSH-BruteForce | train | 65,938 | 0 | 0 | 0 | 0 | 0 | 0 | 0.909091 | 99.2% |
| SSH-BruteForce | validation | 13,096 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 202 | 0 | 0 | 0 | 0 | 0 | 0.142857 | 0.2 | 98.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

## SSH-BruteForce

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 13,096
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| pair_flows_60s | not direction-specific | 1.0000 | 1.0000 | 1.0000 |
| Total Length of Bwd Packet | backward | 0.9985 | 1.0000 | 0.9992 |
| Fwd Packet Length Max | forward | 0.9805 | 1.0000 | 0.9902 |
| src_flows_60s | not direction-specific | 0.9643 | 1.0000 | 0.9818 |
| Bwd Packet Length Max | backward | 0.8830 | 1.0000 | 0.9378 |
| Bwd Init Win Bytes | backward | 0.8827 | 0.9999 | 0.9377 |
| Packet Length Max | not direction-specific | 0.8818 | 1.0000 | 0.9372 |
| PSH Flag Count | not direction-specific | 0.8745 | 1.0000 | 0.9330 |

### Top features

- **single feature:** pair_flows_60s, Total Length of Bwd Packet, Fwd Packet Length Max, src_flows_60s, Bwd Packet Length Max
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1

### SSH-BruteForce: distribution of pair_flows_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 1 | 1 | 1 | 2 | 10 | 222 | 1981 | 0.0% |
| BENIGN | validation | 308,869 | 1 | 1 | 1 | 2 | 9 | 195 | 640 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 30 | 30 | 30 | 123 | 126 | 129 | 0.0% |
| Botnet Ares | validation | 20,424 | 28 | 30 | 30 | 30 | 30 | 125 | 129 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 758 | 2121 | 2388 | 2397 | 2400 | 2404 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1447 | 1503 | 1663 | 1842 | 1879 | 1937 | 1969 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 203 | 461 | 463 | 465 | 470 | 731 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 430 | 437 | 461 | 463 | 465 | 469 | 471 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DoS GoldenEye | train | 15,792 | 180 | 285 | 1528 | 1762.5 | 1979.25 | 2454.09 | 2601 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1401 | 1420 | 1591 | 1687.5 | 1816.75 | 2207.55 | 2231 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 12623.1 | 138340 | 139906 | 141538 | 144436 | 146035 | 0.0% |
| DoS Hulk | validation | 132,699 | 136533 | 136594 | 137086 | 137372 | 137876 | 138518 | 138591 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 60.42 | 196 | 260 | 322 | 469 | 561 | 0.0% |
| DoS Slowloris | validation | 1,088 | 146 | 150.87 | 205.75 | 251 | 301 | 362.13 | 366 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 1 | 1 | 1 | 2 | 5 | 8.4 | 9 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1 | 1 | 1 | 1 | 1 | 1.94 | 2 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 1 | 1 | 1 | 2 | 2 | 33 | 74 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 1 | 1 | 1 | 1 | 2 | 26.08 | 40 | 0.0% |
| **SSH-BruteForce** | train | 65,938 | 1 | 660.37 | 1035 | 1039 | 1043 | 1053 | 1059 | 0.0% |
| **SSH-BruteForce** | validation | 13,096 | 1029 | 1031 | 1034 | 1037 | 1040 | 1047 | 1053 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 2 | 3 | 4 | 4 | 4 | 0.0% |

### SSH-BruteForce: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 168 | 768 | 1731 | 66107.2 | 1.56199e+08 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 170 | 860 | 1727 | 50936.1 | 2.84205e+07 | 11.3% |
| Botnet Ares | train | 100,045 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| Botnet Ares | validation | 20,424 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 1928 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 1928 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 256 | 256 | 256 | 237767 | 518386 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 256 | 256 | 256 | 321433 | 415058 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 3383 | 4099 | 4577 | 369439 | 500903 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 1607 | 1607.06 | 1608 | 1608 | 2702 | 9967.98 | 10362 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1880 | 3906 | 90.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 1548.52 | 3760 | 95.1% |
| **SSH-BruteForce** | train | 65,938 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| **SSH-BruteForce** | validation | 13,096 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| Web Attack | train | 202 | 386 | 388 | 72481.2 | 72492 | 189914 | 195108 | 195341 | 0.0% |
| Web Attack | validation | 34 | 528 | 1677.72 | 72485.2 | 72495.5 | 189908 | 190019 | 190022 | 0.0% |

### SSH-BruteForce: distribution of Fwd Packet Length Max (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 46 | 195 | 661 | 2333 | 51300 | 7.5% |
| BENIGN | validation | 308,869 | 0 | 0 | 46 | 201 | 661 | 2091 | 36500 | 7.0% |
| Botnet Ares | train | 100,045 | 278 | 326 | 326 | 326 | 326 | 326 | 64542 | 0.0% |
| Botnet Ares | validation | 20,424 | 285 | 326 | 326 | 326 | 326 | 326 | 64969 | 0.0% |
| DDoS-HOIC | train | 757,606 | 73 | 247 | 273 | 309 | 316 | 365 | 365 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 247 | 247 | 274 | 309 | 316 | 365 | 365 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 215 | 250 | 352 | 407 | 474 | 678 | 811 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 223 | 245.45 | 351 | 407.5 | 478.75 | 690 | 768 | 0.0% |
| DoS Hulk | train | 1,262,212 | 280 | 288 | 323 | 348 | 366 | 415 | 422 | 0.0% |
| DoS Hulk | validation | 132,699 | 280 | 288 | 323 | 348 | 366 | 415 | 422 | 0.0% |
| DoS Slowloris | train | 5,943 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| DoS Slowloris | validation | 1,088 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 160 | 160 | 160 | 160 | 944.25 | 1460 | 3936 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 160 | 160 | 160 | 784 | 1460 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 46 | 46 | 194 | 197 | 328 | 25344 | 28800 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 323 | 323.12 | 325 | 325 | 325 | 478.22 | 488 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 342 | 464 | 87.9% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 342 | 464 | 94.3% |
| **SSH-BruteForce** | train | 65,938 | 640 | 640 | 640 | 640 | 640 | 640 | 640 | 0.0% |
| **SSH-BruteForce** | validation | 13,096 | 640 | 640 | 640 | 640 | 640 | 640 | 640 | 0.0% |
| Web Attack | train | 202 | 483 | 487.17 | 646 | 646 | 680 | 694 | 733 | 0.0% |
| Web Attack | validation | 34 | 630 | 631.32 | 646 | 646 | 680 | 680 | 680 | 0.0% |

### SSH-BruteForce: distribution of src_flows_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 1 | 1 | 10 | 42 | 106 | 640 | 4183 | 0.0% |
| BENIGN | validation | 308,869 | 1 | 1 | 10 | 41 | 105 | 757 | 8728 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 30 | 30 | 32 | 124 | 128 | 131 | 0.0% |
| Botnet Ares | validation | 20,424 | 28 | 30 | 30 | 30 | 32 | 127 | 129 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 758 | 2121 | 2388 | 2397 | 2400 | 2404 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1447 | 1503 | 1663 | 1842 | 1879 | 1937 | 1969 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 203 | 461 | 463 | 465 | 470 | 731 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 430 | 437 | 461 | 463 | 465 | 469 | 471 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DoS GoldenEye | train | 15,792 | 180 | 285 | 1528 | 1762.5 | 1979.25 | 2454.09 | 2601 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1401 | 1420 | 1591 | 1687.5 | 1816.75 | 2207.55 | 2231 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 12623.1 | 138340 | 139906 | 141538 | 144436 | 146035 | 0.0% |
| DoS Hulk | validation | 132,699 | 136533 | 136594 | 137086 | 137372 | 137876 | 138518 | 138591 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 60.42 | 196 | 260 | 322 | 469 | 561 | 0.0% |
| DoS Slowloris | validation | 1,088 | 146 | 150.87 | 205.75 | 251 | 301 | 362.13 | 366 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 3.75 | 12.5 | 94.25 | 438.29 | 1822 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 5 | 22 | 100 | 839.1 | 1083 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2 | 2 | 18 | 83 | 129 | 161.4 | 162 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 19 | 23.14 | 93.5 | 105 | 117.5 | 2013.46 | 2134 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 2 | 32 | 267 | 864 | 1751 | 4026.34 | 4222 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 34 | 43 | 328 | 732 | 1490 | 2522.08 | 2570 | 0.0% |
| **SSH-BruteForce** | train | 65,938 | 31 | 660.37 | 1035 | 1039 | 1043 | 1053 | 1059 | 0.0% |
| **SSH-BruteForce** | validation | 13,096 | 1029 | 1031 | 1034 | 1037 | 1040 | 1047 | 1053 | 0.0% |
| Web Attack | train | 202 | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 2 | 3 | 4 | 4 | 4 | 0.0% |

### SSH-BruteForce: distribution of Bwd Packet Length Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 118 | 488 | 1173 | 1884 | 64240 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 121 | 706 | 1173 | 1884 | 51100 | 11.3% |
| Botnet Ares | train | 100,045 | 112 | 112 | 112 | 112 | 112 | 112 | 136 | 0.0% |
| Botnet Ares | validation | 20,424 | 112 | 112 | 112 | 112 | 112 | 112 | 123 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 128 | 128 | 128 | 947.01 | 1460 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 128 | 128 | 128 | 1460 | 1460 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 1460 | 1460 | 1460 | 1460 | 1460 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 256 | 256 | 256 | 256 | 858.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 90.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 976 | 1880 | 95.1% |
| **SSH-BruteForce** | train | 65,938 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| **SSH-BruteForce** | validation | 13,096 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 202 | 386 | 388 | 1068 | 1853.5 | 1935 | 2920 | 4012 | 0.0% |
| Web Attack | validation | 34 | 528 | 706.2 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

## Web Attack

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 34
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Bwd Init Win Bytes | backward | 1.0000 | 0.5000 | 0.6667 |
| Bwd PSH Flags | backward | 0.4444 | 0.9412 | 0.6038 |
| Fwd PSH Flags | forward | 0.4444 | 0.9412 | 0.6038 |
| Total Length of Bwd Packet | backward | 0.4595 | 0.5000 | 0.4789 |
| Total Fwd Packet | forward | 0.4474 | 0.5000 | 0.4722 |
| PSH Flag Count | not direction-specific | 0.2857 | 0.9412 | 0.4384 |
| Down/Up Ratio | not direction-specific | 0.2983 | 0.5000 | 0.3736 |
| Bwd Packet Length Std | backward | 0.2982 | 0.5000 | 0.3736 |

### Top features

- **single feature:** Bwd Init Win Bytes, Bwd PSH Flags, Fwd PSH Flags, Total Length of Bwd Packet, Total Fwd Packet
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** Dst Port, src_unique_dst_ip_60s, src_flows_60s

### Web Attack: distribution of Bwd Init Win Bytes (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 141 | 7156 | 62968 | 65535 | 41.0% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 149 | 62852 | 63957 | 65535 | 38.0% |
| Botnet Ares | train | 100,045 | 219 | 219 | 219 | 219 | 219 | 219 | 6689 | 0.0% |
| Botnet Ares | validation | 20,424 | 219 | 219 | 219 | 219 | 219 | 219 | 3085 | 0.0% |
| DDoS-HOIC | train | 757,606 | 0 | 219 | 219 | 219 | 219 | 219 | 219 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 219 | 219 | 219 | 219 | 219 | 219 | 27872 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 211 | 211 | 211 | 211 | 211 | 211 | 211 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 211 | 211 | 211 | 211 | 211 | 211 | 211 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0 | 0 | 219 | 219 | 219 | 221 | 223 | 4.8% |
| DoS GoldenEye | validation | 2,346 | 0 | 0 | 219 | 219 | 219 | 221 | 222 | 2.2% |
| DoS Hulk | train | 1,262,212 | 0 | 219 | 219 | 219 | 237 | 237 | 237 | 0.2% |
| DoS Hulk | validation | 132,699 | 0 | 219 | 219 | 219 | 237 | 237 | 237 | 0.2% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 219 | 219 | 219 | 55.4% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 219 | 219 | 26847 | 55.9% |
| Infiltration - Communication Victim Attacker | train | 144 | 244 | 304.63 | 2533.25 | 3891 | 3891 | 3891 | 3891 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 137.1 | 1531 | 2016 | 3891 | 3891 | 3891 | 3.2% |
| Infiltration - Dropbox Download | train | 61 | 61 | 61 | 61 | 63 | 95 | 1697.8 | 1732 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 63 | 66.18 | 118 | 124 | 131 | 1463.1 | 1548 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 26847 | 63958 | 94.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 26847 | 26883 | 96.3% |
| SSH-BruteForce | train | 65,938 | 230 | 230 | 230 | 230 | 230 | 230 | 240 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 230 | 230 | 230 | 230 | 230 | 230 | 240 | 0.0% |
| **Web Attack** | train | 202 | 219 | 219 | 1228 | 1228 | 1281 | 1284 | 1284 | 0.0% |
| **Web Attack** | validation | 34 | 220 | 220 | 1228 | 1228 | 1281 | 1284 | 1284 | 0.0% |

### Web Attack: distribution of Bwd PSH Flags (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 2 | 5 | 18 | 16172 | 31.0% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 3 | 5 | 17 | 800 | 29.6% |
| Botnet Ares | train | 100,045 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| Botnet Ares | validation | 20,424 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | validation | 132,699 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 2 | 2 | 2 | 15.14 | 35 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 2 | 2 | 2 | 17.9 | 20 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 4 | 5 | 18 | 430.8 | 483 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 7 | 7.06 | 17 | 26 | 26 | 26 | 26 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 2 | 6 | 91.3% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 95.3% |
| SSH-BruteForce | train | 65,938 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 0.0% |
| **Web Attack** | train | 202 | 1 | 1 | 101 | 101 | 101 | 101 | 102 | 0.0% |
| **Web Attack** | validation | 34 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |

### Web Attack: distribution of Fwd PSH Flags (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 3 | 5 | 13 | 2941 | 27.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 3 | 5 | 12 | 436 | 26.0% |
| Botnet Ares | train | 100,045 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 20,424 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1 | 1 | 1 | 1 | 1 | 1 | 5 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 1 | 1 | 1 | 1 | 1 | 9 | 11 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1 | 1 | 1 | 1 | 1 | 9 | 10 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 1 | 1 | 1 | 1 | 3 | 7 | 0.0% |
| DoS Hulk | validation | 132,699 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 2 | 11 | 11 | 11 | 11 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 2 | 11 | 11 | 11 | 11 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 2 | 2 | 2 | 2 | 10.25 | 32.14 | 33 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 2 | 2 | 2 | 8 | 14.5 | 29.6 | 32 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2 | 2 | 4 | 6 | 21 | 366.4 | 472 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 7 | 7.36 | 19.5 | 26 | 26 | 26 | 26 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 4 | 20 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 3 | 20 | 94.1% |
| SSH-BruteForce | train | 65,938 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| **Web Attack** | train | 202 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |
| **Web Attack** | validation | 34 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |

### Web Attack: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 168 | 768 | 1731 | 66107.2 | 1.56199e+08 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 170 | 860 | 1727 | 50936.1 | 2.84205e+07 | 11.3% |
| Botnet Ares | train | 100,045 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| Botnet Ares | validation | 20,424 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 1928 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 1928 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 256 | 256 | 256 | 237767 | 518386 | 18.8% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 256 | 256 | 256 | 321433 | 415058 | 19.4% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 3383 | 4099 | 4577 | 369439 | 500903 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 1607 | 1607.06 | 1608 | 1608 | 2702 | 9967.98 | 10362 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1880 | 3906 | 90.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 1548.52 | 3760 | 95.1% |
| SSH-BruteForce | train | 65,938 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| **Web Attack** | train | 202 | 386 | 388 | 72481.2 | 72492 | 189914 | 195108 | 195341 | 0.0% |
| **Web Attack** | validation | 34 | 528 | 1677.72 | 72485.2 | 72495.5 | 189908 | 190019 | 190022 | 0.0% |

### Web Attack: distribution of Total Fwd Packet (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 1 | 3 | 8 | 11 | 47 | 58091 | 0.1% |
| BENIGN | validation | 308,869 | 0 | 1 | 3 | 8 | 10 | 40 | 10053 | 0.1% |
| Botnet Ares | train | 100,045 | 5 | 5 | 5 | 5 | 5 | 5 | 26 | 0.0% |
| Botnet Ares | validation | 20,424 | 5 | 5 | 5 | 5 | 5 | 5 | 39 | 0.0% |
| DDoS-HOIC | train | 757,606 | 5 | 5 | 5 | 5 | 5 | 5 | 6 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 5 | 5 | 5 | 5 | 5 | 6 | 9 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 4 | 5 | 5 | 5 | 5 | 5 | 6 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 4 | 5 | 5 | 5 | 5 | 5 | 7 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1699 | 1822.36 | 109582 | 125137 | 138531 | 200589 | 309629 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1786 | 1817.5 | 110341 | 120857 | 135350 | 163546 | 164721 | 0.0% |
| DoS GoldenEye | train | 15,792 | 5 | 5 | 5 | 6 | 6 | 14 | 18 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 5 | 5 | 6 | 6 | 6 | 14 | 16 | 0.0% |
| DoS Hulk | train | 1,262,212 | 5 | 5 | 5 | 5 | 6 | 8 | 12 | 0.0% |
| DoS Hulk | validation | 132,699 | 5 | 5 | 5 | 5 | 6 | 7 | 11 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 2 | 14 | 15 | 16 | 16 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 2 | 14 | 15 | 16 | 16 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 2 | 2.43 | 4 | 4 | 13.25 | 109.83 | 293 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 3 | 3.3 | 4 | 11 | 17 | 127.7 | 155 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 4 | 4 | 10 | 11 | 42 | 1534.2 | 1722 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 15 | 15.42 | 37 | 52 | 52 | 52 | 52 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 1 | 1 | 1 | 1 | 1 | 8 | 20 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 1 | 1 | 1 | 1 | 1 | 8 | 20 | 0.0% |
| SSH-BruteForce | train | 65,938 | 20 | 21 | 23 | 23 | 24 | 27 | 29 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 20 | 21 | 23 | 23 | 24 | 27 | 28 | 0.0% |
| **Web Attack** | train | 202 | 6 | 6 | 155 | 155 | 205 | 206 | 207 | 0.0% |
| **Web Attack** | validation | 34 | 6 | 6.33 | 155 | 155 | 206 | 206 | 206 | 0.0% |

### Web Attack: distribution of Dst Port (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 53 | 80 | 443 | 3389 | 3389 | 65280 | 0.4% |
| BENIGN | validation | 308,869 | 0 | 53 | 80 | 443 | 3389 | 3389 | 65188 | 0.4% |
| Botnet Ares | train | 100,045 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| Botnet Ares | validation | 20,424 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| DDoS-HOIC | train | 757,606 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | train | 15,792 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | train | 1,262,212 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | validation | 132,699 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | train | 5,943 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | validation | 1,088 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 6 | 545 | 2701 | 8009 | 57797 | 65389 | 0.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 4 | 1045 | 3077 | 8083 | 58080 | 65389 | 0.3% |
| SSH-BruteForce | train | 65,938 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| **Web Attack** | train | 202 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| **Web Attack** | validation | 34 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |

### Web Attack: distribution of src_unique_dst_ip_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 1 | 1 | 3 | 10 | 30 | 270 | 424 | 0.0% |
| BENIGN | validation | 308,869 | 1 | 1 | 3 | 10 | 31 | 282 | 402 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 1 | 1 | 1 | 2 | 5 | 7 | 0.0% |
| Botnet Ares | validation | 20,424 | 1 | 1 | 1 | 1 | 2 | 5 | 6 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | train | 15,792 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | validation | 132,699 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 2 | 4 | 8 | 54.69 | 103 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 2.5 | 6 | 10 | 128.2 | 166 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2 | 2 | 8 | 11 | 19 | 34 | 34 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 3 | 3.12 | 5 | 6 | 7.5 | 24.04 | 25 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 1 | 3 | 5 | 8 | 11 | 140 | 165 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 2 | 3 | 5 | 6 | 9 | 23 | 31 | 0.0% |
| SSH-BruteForce | train | 65,938 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **Web Attack** | train | 202 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **Web Attack** | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

### Web Attack: distribution of src_flows_60s (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 1 | 1 | 10 | 42 | 106 | 640 | 4183 | 0.0% |
| BENIGN | validation | 308,869 | 1 | 1 | 10 | 41 | 105 | 757 | 8728 | 0.0% |
| Botnet Ares | train | 100,045 | 1 | 30 | 30 | 32 | 124 | 128 | 131 | 0.0% |
| Botnet Ares | validation | 20,424 | 28 | 30 | 30 | 30 | 32 | 127 | 129 | 0.0% |
| DDoS-HOIC | train | 757,606 | 1 | 758 | 2121 | 2388 | 2397 | 2400 | 2404 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1447 | 1503 | 1663 | 1842 | 1879 | 1937 | 1969 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 203 | 461 | 463 | 465 | 470 | 731 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 430 | 437 | 461 | 463 | 465 | 469 | 471 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1 | 1 | 3 | 5 | 8 | 10 | 10 | 0.0% |
| DoS GoldenEye | train | 15,792 | 180 | 285 | 1528 | 1762.5 | 1979.25 | 2454.09 | 2601 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1401 | 1420 | 1591 | 1687.5 | 1816.75 | 2207.55 | 2231 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 12623.1 | 138340 | 139906 | 141538 | 144436 | 146035 | 0.0% |
| DoS Hulk | validation | 132,699 | 136533 | 136594 | 137086 | 137372 | 137876 | 138518 | 138591 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 60.42 | 196 | 260 | 322 | 469 | 561 | 0.0% |
| DoS Slowloris | validation | 1,088 | 146 | 150.87 | 205.75 | 251 | 301 | 362.13 | 366 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 1 | 1 | 3.75 | 12.5 | 94.25 | 438.29 | 1822 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 1 | 1 | 5 | 22 | 100 | 839.1 | 1083 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2 | 2 | 18 | 83 | 129 | 161.4 | 162 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 19 | 23.14 | 93.5 | 105 | 117.5 | 2013.46 | 2134 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 2 | 32 | 267 | 864 | 1751 | 4026.34 | 4222 | 0.0% |
| Infiltration - NMAP Portscan | validation | 4,193 | 34 | 43 | 328 | 732 | 1490 | 2522.08 | 2570 | 0.0% |
| SSH-BruteForce | train | 65,938 | 31 | 660.37 | 1035 | 1039 | 1043 | 1053 | 1059 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1029 | 1031 | 1034 | 1037 | 1040 | 1047 | 1053 | 0.0% |
| **Web Attack** | train | 202 | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 0.0% |
| **Web Attack** | validation | 34 | 1 | 1 | 2 | 3 | 4 | 4 | 4 | 0.0% |

