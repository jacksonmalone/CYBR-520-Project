# Checks on near-perfect classes (train and validation only)

Classes with F1 >= 0.99 in at least one model.
Forward means sent by the host that started the flow, which is not always the attacker.
Impute-filled values are included.

## BENIGN

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 308,869
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Total Length of Bwd Packet | backward | 0.9957 | 0.9987 | 0.9972 |
| Bwd Packet Length Max | backward | 0.9957 | 0.9979 | 0.9968 |
| Packet Length Max | not direction-specific | 0.9957 | 0.9978 | 0.9968 |
| Bwd Init Win Bytes | backward | 0.9991 | 0.9926 | 0.9958 |
| Bwd Packet Length Std | backward | 0.9896 | 1.0000 | 0.9948 |
| Bwd Packet Length Mean | backward | 0.9896 | 0.9994 | 0.9945 |
| Bwd Segment Size Avg | backward | 0.9896 | 0.9994 | 0.9945 |
| FWD Init Win Bytes | forward | 0.9902 | 0.9889 | 0.9895 |

### Top features

- **single feature:** Total Length of Bwd Packet, Bwd Packet Length Max, Packet Length Max, Bwd Init Win Bytes, Bwd Packet Length Std
- **random_forest_balanced permutation:** FWD Init Win Bytes, Fwd Seg Size Min, CWR Flag Count, Subflow Bwd Bytes, Subflow Fwd Bytes
- **random_forest_unweighted permutation:** FWD Init Win Bytes, Fwd Header Length, Bwd Packet Length Std, FIN Flag Count, Bwd Packet Length Max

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

### BENIGN: distribution of Bwd Packet Length Std (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 0 | 0 | 218.24 | 430.099 | 697.446 | 13830.6 | 31.9% |
| **BENIGN** | validation | 308,869 | 0 | 0 | 0 | 218.24 | 430.099 | 696.628 | 9381.07 | 30.6% |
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

### BENIGN: distribution of CWR Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 0 | 0 | 0 | 1 | 2 | 9 | 60.9% |
| **BENIGN** | validation | 308,869 | 0 | 0 | 0 | 0 | 1 | 2 | 8 | 57.9% |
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

### BENIGN: distribution of Subflow Bwd Bytes (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 0 | 25 | 69 | 105 | 690 | 2864 | 11.8% |
| **BENIGN** | validation | 308,869 | 0 | 0 | 27 | 72 | 105 | 644 | 2110 | 11.4% |
| Botnet Ares | train | 100,045 | 2 | 12 | 12 | 12 | 12 | 12 | 21 | 0.0% |
| Botnet Ares | validation | 20,424 | 0 | 12 | 12 | 12 | 12 | 12 | 21 | 0.0% |
| DDoS-HOIC | train | 757,606 | 71 | 93 | 93 | 93 | 93 | 93 | 93 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 66 | 85 | 93 | 93 | 93 | 93 | 93 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 87 | 107 | 107 | 107 | 107 | 107 | 160 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 87 | 107 | 107 | 107 | 107 | 107 | 160 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 28 | 44 | 73 | 97 | 97 | 121 | 121 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 31 | 41 | 66 | 97 | 97 | 121 | 121 | 0.0% |
| DoS Hulk | train | 1,262,212 | 55 | 71 | 85 | 93 | 93 | 93 | 93 | 0.0% |
| DoS Hulk | validation | 132,699 | 58 | 77 | 85 | 93 | 93 | 93 | 93 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 9 | 32 | 32 | 409.65 | 884 | 20.1% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 8 | 23 | 32 | 814.1 | 908 | 22.6% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 68 | 169 | 215 | 664.8 | 813 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 75 | 239.04 | 246 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 208 | 376 | 91.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 104.68 | 376 | 95.5% |
| SSH-BruteForce | train | 65,938 | 51 | 54 | 57 | 57 | 59 | 60 | 65 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 52 | 54 | 57 | 57 | 59 | 60 | 65 | 0.0% |
| Web Attack | train | 202 | 35 | 35 | 278 | 278 | 610 | 625.94 | 628 | 0.0% |
| Web Attack | validation | 34 | 48 | 123.9 | 278 | 278 | 610 | 612 | 612 | 0.0% |

### BENIGN: distribution of Subflow Fwd Bytes (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 0 | 16 | 26 | 60 | 203 | 4030 | 8.0% |
| **BENIGN** | validation | 308,869 | 0 | 0 | 16 | 27 | 62 | 193 | 4549 | 7.4% |
| Botnet Ares | train | 100,045 | 27 | 32 | 32 | 32 | 32 | 32 | 16435 | 0.0% |
| Botnet Ares | validation | 20,424 | 28 | 32 | 32 | 32 | 32 | 32 | 5020 | 0.0% |
| DDoS-HOIC | train | 757,606 | 7 | 24 | 27 | 30 | 31 | 36 | 36 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 22 | 24 | 27 | 30 | 31 | 36 | 112 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 18 | 25 | 37 | 44 | 54 | 223 | 358 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 19 | 24 | 36 | 42 | 53 | 241.75 | 400 | 0.0% |
| DoS Hulk | train | 1,262,212 | 18 | 26 | 31 | 34 | 37 | 89 | 166 | 0.0% |
| DoS Hulk | validation | 132,699 | 19 | 26 | 31 | 34 | 37 | 87 | 148 | 0.0% |
| DoS Slowloris | train | 5,943 | 4 | 4 | 4 | 140 | 140 | 148 | 148 | 0.0% |
| DoS Slowloris | validation | 1,088 | 4 | 4 | 4 | 140 | 140 | 148 | 148 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 20 | 33.16 | 40 | 42.5 | 128.5 | 351.99 | 464 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 18 | 24.6 | 40 | 107 | 208 | 290 | 296 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 8 | 10.4 | 24 | 26 | 36 | 785 | 824 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 23 | 23 | 23 | 23 | 28 | 70.6 | 73 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 300 | 300 | 87.9% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 50 | 300 | 94.3% |
| SSH-BruteForce | train | 65,938 | 37 | 39 | 41 | 42 | 43 | 45 | 48 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 37 | 39 | 41 | 41 | 42 | 44 | 47 | 0.0% |
| Web Attack | train | 202 | 42 | 44.02 | 180 | 181 | 211 | 211 | 211 | 0.0% |
| Web Attack | validation | 34 | 52 | 53.65 | 180 | 196 | 211 | 211 | 211 | 0.0% |

### BENIGN: distribution of Fwd Header Length (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | -32664 | 8 | 72 | 168 | 232 | 900 | 32752 | 0.5% |
| **BENIGN** | validation | 308,869 | -32324 | 8 | 80 | 172 | 224 | 800 | 30692 | 0.5% |
| Botnet Ares | train | 100,045 | 112 | 112 | 112 | 112 | 112 | 112 | 532 | 0.0% |
| Botnet Ares | validation | 20,424 | 112 | 112 | 112 | 112 | 112 | 112 | 792 | 0.0% |
| DDoS-HOIC | train | 757,606 | 112 | 112 | 112 | 112 | 112 | 112 | 132 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 112 | 112 | 112 | 112 | 112 | 132 | 192 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 92 | 112 | 112 | 112 | 112 | 112 | 144 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 92 | 112 | 112 | 112 | 112 | 112 | 164 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | -32736 | -31541.1 | -16216 | 1848 | 16736 | 31876.5 | 32736 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | -32464 | -31930.4 | -17980 | -240 | 14832 | 32354.4 | 32688 | 0.0% |
| DoS GoldenEye | train | 15,792 | 168 | 168 | 168 | 200 | 200 | 464 | 608 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 168 | 168 | 200 | 200 | 200 | 464 | 528 | 0.0% |
| DoS Hulk | train | 1,262,212 | 168 | 168 | 168 | 168 | 200 | 264 | 392 | 0.0% |
| DoS Hulk | validation | 132,699 | 168 | 168 | 168 | 168 | 200 | 248 | 360 | 0.0% |
| DoS Slowloris | train | 5,943 | 32 | 32 | 64 | 456 | 496 | 536 | 536 | 0.0% |
| DoS Slowloris | validation | 1,088 | 32 | 32 | 64 | 456 | 496 | 536 | 536 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 40 | 48.6 | 80 | 80 | 265 | 2203.44 | 5872 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 60 | 66 | 80 | 220 | 340 | 2562.4 | 3112 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | -31084 | -12385.6 | 212 | 232 | 792 | 16492 | 28192 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 312 | 319.68 | 740 | 1040 | 1040 | 1040 | 1040 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 24 | 24 | 24 | 24 | 320 | 800 | 0.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 24 | 24 | 24 | 24 | 200 | 800 | 0.3% |
| SSH-BruteForce | train | 65,938 | 648 | 680 | 744 | 744 | 776 | 872 | 936 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 648 | 680 | 744 | 744 | 776 | 872 | 904 | 0.0% |
| Web Attack | train | 202 | 132 | 132 | 3112 | 3112 | 4112 | 4132 | 4164 | 0.0% |
| Web Attack | validation | 34 | 132 | 138.6 | 3112 | 3112 | 4132 | 4132 | 4132 | 0.0% |

### BENIGN: distribution of FIN Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 1,459,359 | 0 | 0 | 0 | 0 | 2 | 2 | 18 | 58.6% |
| **BENIGN** | validation | 308,869 | 0 | 0 | 0 | 0 | 2 | 2 | 11 | 59.9% |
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
| DoS Hulk | train | 1,262,212 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Hulk | validation | 132,699 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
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

## Botnet Ares

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 20,424
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Bwd Packet Length Std | backward | 0.9931 | 0.9938 | 0.9935 |
| Packet Length Mean | not direction-specific | 0.9941 | 0.9892 | 0.9916 |
| Average Packet Size | not direction-specific | 0.9941 | 0.9892 | 0.9916 |
| Packet Length Max | not direction-specific | 0.9741 | 0.9938 | 0.9839 |
| Bwd Packet Length Mean | backward | 0.9640 | 0.9969 | 0.9802 |
| Bwd Segment Size Avg | backward | 0.9640 | 0.9969 | 0.9802 |
| Total Length of Bwd Packet | backward | 0.9057 | 0.9969 | 0.9491 |
| Packet Length Std | not direction-specific | 0.8849 | 0.9937 | 0.9361 |

### Top features

- **single feature:** Bwd Packet Length Std, Packet Length Mean, Average Packet Size, Packet Length Max, Bwd Packet Length Mean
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

### Botnet Ares: distribution of Packet Length Max (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 120 | 695 | 1173 | 2342 | 64240 | 7.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 125 | 788 | 1173 | 2092 | 51100 | 6.8% |
| **Botnet Ares** | train | 100,045 | 278 | 326 | 326 | 326 | 326 | 326 | 64542 | 0.0% |
| **Botnet Ares** | validation | 20,424 | 285 | 326 | 326 | 326 | 326 | 326 | 64969 | 0.0% |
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

### Botnet Ares: distribution of Bwd Packet Length Mean (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 52.5333 | 146 | 225.857 | 1075.76 | 11028.5 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 56 | 150.455 | 225.857 | 1022.54 | 4729.04 | 11.3% |
| **Botnet Ares** | train | 100,045 | 5.375 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 40.1667 | 0.0% |
| **Botnet Ares** | validation | 20,424 | 1.04032 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 40.1667 | 0.0% |
| DDoS-HOIC | train | 757,606 | 133.571 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 155.833 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 192.8 | 241 | 241 | 241 | 241 | 241 | 321.333 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 192.8 | 241 | 241 | 241 | 241 | 241 | 321.333 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 110.333 | 132.4 | 194.4 | 243 | 243 | 324 | 324 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 132.4 | 165.5 | 165.5 | 243 | 243 | 324 | 324 | 0.0% |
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

## DDoS-HOIC

- Near-perfect in: logistic_regression, random_forest_balanced, random_forest_unweighted
- Validation rows: 143,128
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| FWD Init Win Bytes | forward | 0.7239 | 1.0000 | 0.8399 |
| Packet Length Std | not direction-specific | 0.5010 | 0.7628 | 0.6048 |
| Packet Length Variance | not direction-specific | 0.5010 | 0.7628 | 0.6048 |
| Packet Length Mean | not direction-specific | 0.4744 | 0.7628 | 0.5850 |
| Average Packet Size | not direction-specific | 0.4744 | 0.7628 | 0.5850 |
| Fwd Packet Length Max | forward | 0.4628 | 0.7717 | 0.5786 |
| Fwd IAT Min | forward | 0.3613 | 0.9033 | 0.5162 |
| Total TCP Flow Time | not direction-specific | 0.4901 | 0.4807 | 0.4854 |

### Top features

- **single feature:** FWD Init Win Bytes, Packet Length Std, Packet Length Variance, Packet Length Mean, Average Packet Size
- **random_forest_balanced permutation:** FWD Init Win Bytes, CWR Flag Count, Bwd Packet Length Mean, Total Length of Bwd Packet, Bwd Segment Size Avg
- **random_forest_unweighted permutation:** FWD Init Win Bytes, FIN Flag Count, Packet Length Max, Fwd Header Length, Bwd Packet Length Max
- **logistic_regression coefficient:** FWD Init Win Bytes, FIN Flag Count, CWR Flag Count, Bwd Packet Length Std, ECE Flag Count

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

### DDoS-HOIC: distribution of Average Packet Size (not direction-specific)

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

### DDoS-HOIC: distribution of Bwd Packet Length Mean (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 52.5333 | 146 | 225.857 | 1075.76 | 11028.5 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 56 | 150.455 | 225.857 | 1022.54 | 4729.04 | 11.3% |
| Botnet Ares | train | 100,045 | 5.375 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 40.1667 | 0.0% |
| Botnet Ares | validation | 20,424 | 1.04032 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 40.1667 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 133.571 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 155.833 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 192.8 | 241 | 241 | 241 | 241 | 241 | 321.333 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 192.8 | 241 | 241 | 241 | 241 | 241 | 321.333 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 110.333 | 132.4 | 194.4 | 243 | 243 | 324 | 324 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 132.4 | 165.5 | 165.5 | 243 | 243 | 324 | 324 | 0.0% |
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

### DDoS-HOIC: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 168 | 768 | 1731 | 66107.2 | 1.56199e+08 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 170 | 860 | 1727 | 50936.1 | 2.84205e+07 | 11.3% |
| Botnet Ares | train | 100,045 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| Botnet Ares | validation | 20,424 | 129 | 129 | 129 | 129 | 129 | 129 | 241 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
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

### DDoS-HOIC: distribution of Bwd Segment Size Avg (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 52.5333 | 146 | 225.857 | 1075.76 | 11028.5 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 56 | 150.455 | 225.857 | 1022.54 | 4729.04 | 11.3% |
| Botnet Ares | train | 100,045 | 5.375 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 40.1667 | 0.0% |
| Botnet Ares | validation | 20,424 | 1.04032 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 40.1667 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 133.571 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 155.833 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 192.8 | 241 | 241 | 241 | 241 | 241 | 321.333 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 192.8 | 241 | 241 | 241 | 241 | 241 | 321.333 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 110.333 | 132.4 | 194.4 | 243 | 243 | 324 | 324 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 132.4 | 165.5 | 165.5 | 243 | 243 | 324 | 324 | 0.0% |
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

### DDoS-HOIC: distribution of FIN Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 0 | 2 | 2 | 18 | 58.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 0 | 2 | 2 | 11 | 59.9% |
| Botnet Ares | train | 100,045 | 1 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| Botnet Ares | validation | 20,424 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 24.7% |
| DoS GoldenEye | validation | 2,346 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 14.3% |
| DoS Hulk | train | 1,262,212 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Hulk | validation | 132,699 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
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

### DDoS-HOIC: distribution of Packet Length Max (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 120 | 695 | 1173 | 2342 | 64240 | 7.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 125 | 788 | 1173 | 2092 | 51100 | 6.8% |
| Botnet Ares | train | 100,045 | 278 | 326 | 326 | 326 | 326 | 326 | 64542 | 0.0% |
| Botnet Ares | validation | 20,424 | 285 | 326 | 326 | 326 | 326 | 326 | 64969 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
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

### DDoS-HOIC: distribution of Fwd Header Length (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | -32664 | 8 | 72 | 168 | 232 | 900 | 32752 | 0.5% |
| BENIGN | validation | 308,869 | -32324 | 8 | 80 | 172 | 224 | 800 | 30692 | 0.5% |
| Botnet Ares | train | 100,045 | 112 | 112 | 112 | 112 | 112 | 112 | 532 | 0.0% |
| Botnet Ares | validation | 20,424 | 112 | 112 | 112 | 112 | 112 | 112 | 792 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 112 | 112 | 112 | 112 | 112 | 112 | 132 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 112 | 112 | 112 | 112 | 112 | 132 | 192 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 92 | 112 | 112 | 112 | 112 | 112 | 144 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 92 | 112 | 112 | 112 | 112 | 112 | 164 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | -32736 | -31541.1 | -16216 | 1848 | 16736 | 31876.5 | 32736 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | -32464 | -31930.4 | -17980 | -240 | 14832 | 32354.4 | 32688 | 0.0% |
| DoS GoldenEye | train | 15,792 | 168 | 168 | 168 | 200 | 200 | 464 | 608 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 168 | 168 | 200 | 200 | 200 | 464 | 528 | 0.0% |
| DoS Hulk | train | 1,262,212 | 168 | 168 | 168 | 168 | 200 | 264 | 392 | 0.0% |
| DoS Hulk | validation | 132,699 | 168 | 168 | 168 | 168 | 200 | 248 | 360 | 0.0% |
| DoS Slowloris | train | 5,943 | 32 | 32 | 64 | 456 | 496 | 536 | 536 | 0.0% |
| DoS Slowloris | validation | 1,088 | 32 | 32 | 64 | 456 | 496 | 536 | 536 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 40 | 48.6 | 80 | 80 | 265 | 2203.44 | 5872 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 60 | 66 | 80 | 220 | 340 | 2562.4 | 3112 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | -31084 | -12385.6 | 212 | 232 | 792 | 16492 | 28192 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 312 | 319.68 | 740 | 1040 | 1040 | 1040 | 1040 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 24 | 24 | 24 | 24 | 320 | 800 | 0.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 24 | 24 | 24 | 24 | 200 | 800 | 0.3% |
| SSH-BruteForce | train | 65,938 | 648 | 680 | 744 | 744 | 776 | 872 | 936 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 648 | 680 | 744 | 744 | 776 | 872 | 904 | 0.0% |
| Web Attack | train | 202 | 132 | 132 | 3112 | 3112 | 4112 | 4132 | 4164 | 0.0% |
| Web Attack | validation | 34 | 132 | 138.6 | 3112 | 3112 | 4132 | 4132 | 4132 | 0.0% |

### DDoS-HOIC: distribution of Bwd Packet Length Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 118 | 488 | 1173 | 1884 | 64240 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 121 | 706 | 1173 | 1884 | 51100 | 11.3% |
| Botnet Ares | train | 100,045 | 112 | 112 | 112 | 112 | 112 | 112 | 136 | 0.0% |
| Botnet Ares | validation | 20,424 | 112 | 112 | 112 | 112 | 112 | 112 | 123 | 0.0% |
| **DDoS-HOIC** | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DDoS-HOIC** | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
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
| Bwd Packet Length Max | backward | 0.9990 | 1.0000 | 0.9995 |
| Packet Length Mean | not direction-specific | 0.9997 | 0.9989 | 0.9993 |
| Average Packet Size | not direction-specific | 0.9997 | 0.9989 | 0.9993 |
| Packet Length Std | not direction-specific | 0.9974 | 0.9991 | 0.9982 |
| Packet Length Variance | not direction-specific | 0.9974 | 0.9991 | 0.9982 |

### Top features

- **single feature:** Packet Length Max, Total Length of Bwd Packet, Fwd Packet Length Std, Bwd Packet Length Max, Packet Length Mean
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1
- **logistic_regression coefficient:** Bwd Packet Length Std, Fwd Packet Length Std, Fwd Packet Length Max, Fwd PSH Flags, Subflow Fwd Bytes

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

### DDoS-LOIC-HTTP: distribution of Bwd Packet Length Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 118 | 488 | 1173 | 1884 | 64240 | 11.6% |
| BENIGN | validation | 308,869 | 0 | 0 | 121 | 706 | 1173 | 1884 | 51100 | 11.3% |
| Botnet Ares | train | 100,045 | 112 | 112 | 112 | 112 | 112 | 112 | 136 | 0.0% |
| Botnet Ares | validation | 20,424 | 112 | 112 | 112 | 112 | 112 | 112 | 123 | 0.0% |
| DDoS-HOIC | train | 757,606 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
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

### DDoS-LOIC-HTTP: distribution of Fwd Packet Length Max (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 46 | 195 | 661 | 2333 | 51300 | 7.5% |
| BENIGN | validation | 308,869 | 0 | 0 | 46 | 201 | 661 | 2091 | 36500 | 7.0% |
| Botnet Ares | train | 100,045 | 278 | 326 | 326 | 326 | 326 | 326 | 64542 | 0.0% |
| Botnet Ares | validation | 20,424 | 285 | 326 | 326 | 326 | 326 | 326 | 64969 | 0.0% |
| DDoS-HOIC | train | 757,606 | 73 | 247 | 273 | 309 | 316 | 365 | 365 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 247 | 247 | 274 | 309 | 316 | 365 | 365 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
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
| SSH-BruteForce | train | 65,938 | 640 | 640 | 640 | 640 | 640 | 640 | 640 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 640 | 640 | 640 | 640 | 640 | 640 | 640 | 0.0% |
| Web Attack | train | 202 | 483 | 487.17 | 646 | 646 | 680 | 694 | 733 | 0.0% |
| Web Attack | validation | 34 | 630 | 631.32 | 646 | 646 | 680 | 680 | 680 | 0.0% |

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

### DDoS-LOIC-HTTP: distribution of Subflow Fwd Bytes (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 16 | 26 | 60 | 203 | 4030 | 8.0% |
| BENIGN | validation | 308,869 | 0 | 0 | 16 | 27 | 62 | 193 | 4549 | 7.4% |
| Botnet Ares | train | 100,045 | 27 | 32 | 32 | 32 | 32 | 32 | 16435 | 0.0% |
| Botnet Ares | validation | 20,424 | 28 | 32 | 32 | 32 | 32 | 32 | 5020 | 0.0% |
| DDoS-HOIC | train | 757,606 | 7 | 24 | 27 | 30 | 31 | 36 | 36 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 22 | 24 | 27 | 30 | 31 | 36 | 112 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 202,530 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 38,775 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 18 | 25 | 37 | 44 | 54 | 223 | 358 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 19 | 24 | 36 | 42 | 53 | 241.75 | 400 | 0.0% |
| DoS Hulk | train | 1,262,212 | 18 | 26 | 31 | 34 | 37 | 89 | 166 | 0.0% |
| DoS Hulk | validation | 132,699 | 19 | 26 | 31 | 34 | 37 | 87 | 148 | 0.0% |
| DoS Slowloris | train | 5,943 | 4 | 4 | 4 | 140 | 140 | 148 | 148 | 0.0% |
| DoS Slowloris | validation | 1,088 | 4 | 4 | 4 | 140 | 140 | 148 | 148 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 20 | 33.16 | 40 | 42.5 | 128.5 | 351.99 | 464 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 18 | 24.6 | 40 | 107 | 208 | 290 | 296 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 8 | 10.4 | 24 | 26 | 36 | 785 | 824 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 23 | 23 | 23 | 23 | 28 | 70.6 | 73 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 300 | 300 | 87.9% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 50 | 300 | 94.3% |
| SSH-BruteForce | train | 65,938 | 37 | 39 | 41 | 42 | 43 | 45 | 48 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 37 | 39 | 41 | 41 | 42 | 44 | 47 | 0.0% |
| Web Attack | train | 202 | 42 | 44.02 | 180 | 181 | 211 | 211 | 211 | 0.0% |
| Web Attack | validation | 34 | 52 | 53.65 | 180 | 196 | 211 | 211 | 211 | 0.0% |

## DoS GoldenEye

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 2,346
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Total Length of Bwd Packet | backward | 0.8243 | 1.0000 | 0.9037 |
| Bwd Packet Length Max | backward | 0.7505 | 1.0000 | 0.8575 |
| Bwd Packet Length Std | backward | 0.9141 | 0.6351 | 0.7495 |
| Bwd Packet Length Mean | backward | 0.4676 | 0.8384 | 0.6003 |
| Bwd Segment Size Avg | backward | 0.4676 | 0.8384 | 0.6003 |
| Packet Length Max | not direction-specific | 0.2827 | 0.9979 | 0.4406 |
| Active Min | not direction-specific | 0.1803 | 0.8095 | 0.2949 |
| Idle Min | not direction-specific | 0.1580 | 0.8389 | 0.2659 |

### Top features

- **single feature:** Total Length of Bwd Packet, Bwd Packet Length Max, Bwd Packet Length Std, Bwd Packet Length Mean, Bwd Segment Size Avg
- **random_forest_balanced permutation:** Fwd Seg Size Min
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

### DoS GoldenEye: distribution of Fwd Seg Size Min (forward)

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
| **DoS GoldenEye** | train | 15,792 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DoS GoldenEye** | validation | 2,346 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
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

## DoS Hulk

- Near-perfect in: logistic_regression, random_forest_balanced, random_forest_unweighted
- Validation rows: 132,699
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| FWD Init Win Bytes | forward | 0.8722 | 1.0000 | 0.9317 |
| Bwd Header Length | backward | 0.8611 | 0.9945 | 0.9230 |
| Fwd Seg Size Min | forward | 0.7314 | 0.9985 | 0.8443 |
| Total Length of Bwd Packet | backward | 0.4811 | 1.0000 | 0.6496 |
| Bwd Packet Length Max | backward | 0.4809 | 1.0000 | 0.6495 |
| Packet Length Max | not direction-specific | 0.4808 | 1.0000 | 0.6494 |
| Bwd Packet Length Std | backward | 0.4722 | 0.9657 | 0.6342 |
| Bwd Packet Length Mean | backward | 0.4665 | 0.9657 | 0.6291 |

### Top features

- **single feature:** FWD Init Win Bytes, Bwd Header Length, Fwd Seg Size Min, Total Length of Bwd Packet, Bwd Packet Length Max
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** Fwd Seg Size Min
- **logistic_regression coefficient:** FIN Flag Count, Fwd Seg Size Min, Bwd Packet Length Std, FWD Init Win Bytes, Fwd PSH Flags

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

### DoS Hulk: distribution of Total Length of Bwd Packet (backward)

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
| **DoS Hulk** | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DoS Hulk** | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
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

### DoS Hulk: distribution of Bwd Packet Length Max (backward)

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
| **DoS Hulk** | train | 1,262,212 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DoS Hulk** | validation | 132,699 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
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

### DoS Hulk: distribution of Bwd Packet Length Std (backward)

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
| **DoS Hulk** | train | 1,262,212 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| **DoS Hulk** | validation | 132,699 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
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

### DoS Hulk: distribution of Fwd PSH Flags (forward)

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
| **DoS Hulk** | train | 1,262,212 | 1 | 1 | 1 | 1 | 1 | 3 | 7 | 0.0% |
| **DoS Hulk** | validation | 132,699 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 0.0% |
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

## DoS Slowloris

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 1,088
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Total Length of Fwd Packet | forward | 0.8849 | 0.8483 | 0.8663 |
| Fwd Bulk Rate Avg | forward | 0.8533 | 0.5561 | 0.6733 |
| Fwd Bytes/Bulk Avg | forward | 0.8264 | 0.5294 | 0.6454 |
| Bwd IAT Min | backward | 0.4995 | 0.8805 | 0.6374 |
| FWD Init Win Bytes | forward | 1.0000 | 0.4412 | 0.6122 |
| Fwd Packet Length Min | forward | 1.0000 | 0.4403 | 0.6114 |
| Idle Std | not direction-specific | 0.6796 | 0.5460 | 0.6055 |
| Bwd IAT Max | backward | 0.4944 | 0.7748 | 0.6037 |

### Top features

- **single feature:** Total Length of Fwd Packet, Fwd Bulk Rate Avg, Fwd Bytes/Bulk Avg, Bwd IAT Min, FWD Init Win Bytes
- **random_forest_balanced permutation:** Fwd Seg Size Min, FIN Flag Count, Bwd Packet Length Max, Flow IAT Min, Subflow Bwd Bytes
- **random_forest_unweighted permutation:** Fwd Seg Size Min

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

### DoS Slowloris: distribution of FWD Init Win Bytes (forward)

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
| **DoS Slowloris** | train | 5,943 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| **DoS Slowloris** | validation | 1,088 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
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

### DoS Slowloris: distribution of FIN Flag Count (not direction-specific)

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
| DoS Hulk | train | 1,262,212 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Hulk | validation | 132,699 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS Slowloris** | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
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

### DoS Slowloris: distribution of Flow IAT Min (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 1 | 15 | 54 | 410825 | 1.19984e+08 | 12.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 1 | 13 | 52 | 378878 | 1.19927e+08 | 12.3% |
| Botnet Ares | train | 100,045 | 0 | 0 | 1 | 10 | 13 | 22 | 36 | 5.6% |
| Botnet Ares | validation | 20,424 | 0 | 0 | 1 | 10 | 13 | 21 | 39 | 5.2% |
| DDoS-HOIC | train | 757,606 | 1 | 1 | 2 | 3 | 3 | 6 | 15 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 1 | 1 | 2 | 3 | 3 | 6 | 11 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 0 | 1 | 2 | 3 | 5 | 12 | 27 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 0 | 1 | 2 | 3 | 5 | 12 | 24 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 1 | 3341.52 | 9985 | 64.4% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 1 | 3926.98 | 7977 | 69.5% |
| DoS GoldenEye | train | 15,792 | 1 | 1 | 3 | 4 | 6 | 16 | 31 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1 | 2 | 3 | 4 | 6 | 17 | 31 | 0.0% |
| DoS Hulk | train | 1,262,212 | 1 | 2 | 4 | 5 | 6 | 9 | 23 | 0.0% |
| DoS Hulk | validation | 132,699 | 1 | 2 | 4 | 5 | 6 | 9 | 21 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 1 | 1 | 2 | 2 | 3 | 18 | 31 | 0.0% |
| **DoS Slowloris** | validation | 1,088 | 1 | 1 | 2 | 2 | 3 | 20 | 35 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0.43 | 16 | 86.5 | 118 | 448.14 | 454 | 1.4% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 9 | 17 | 102 | 263.4 | 276 | 6.5% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 0 | 1 | 7 | 49.4 | 50 | 39.3% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0.72 | 24.5 | 43 | 47.5 | 52.88 | 53 | 14.3% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 1 | 47 | 249 | 305 | 3.01031e+06 | 4.24997e+06 | 0.5% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 1 | 213 | 235 | 265 | 218723 | 3.01533e+06 | 0.3% |
| SSH-BruteForce | train | 65,938 | 1 | 1 | 3 | 4 | 5 | 7 | 12 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 1 | 1 | 3 | 4 | 5 | 7 | 9 | 0.0% |
| Web Attack | train | 202 | 2 | 2 | 3 | 4 | 5 | 19 | 22 | 0.0% |
| Web Attack | validation | 34 | 2 | 2 | 3 | 4 | 4 | 6.67 | 7 | 0.0% |

### DoS Slowloris: distribution of Subflow Bwd Bytes (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 25 | 69 | 105 | 690 | 2864 | 11.8% |
| BENIGN | validation | 308,869 | 0 | 0 | 27 | 72 | 105 | 644 | 2110 | 11.4% |
| Botnet Ares | train | 100,045 | 2 | 12 | 12 | 12 | 12 | 12 | 21 | 0.0% |
| Botnet Ares | validation | 20,424 | 0 | 12 | 12 | 12 | 12 | 12 | 21 | 0.0% |
| DDoS-HOIC | train | 757,606 | 71 | 93 | 93 | 93 | 93 | 93 | 93 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 66 | 85 | 93 | 93 | 93 | 93 | 93 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 87 | 107 | 107 | 107 | 107 | 107 | 160 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 87 | 107 | 107 | 107 | 107 | 107 | 160 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 28 | 44 | 73 | 97 | 97 | 121 | 121 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 31 | 41 | 66 | 97 | 97 | 121 | 121 | 0.0% |
| DoS Hulk | train | 1,262,212 | 55 | 71 | 85 | 93 | 93 | 93 | 93 | 0.0% |
| DoS Hulk | validation | 132,699 | 58 | 77 | 85 | 93 | 93 | 93 | 93 | 0.0% |
| **DoS Slowloris** | train | 5,943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS Slowloris** | validation | 1,088 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 0 | 0 | 9 | 32 | 32 | 409.65 | 884 | 20.1% |
| Infiltration - Communication Victim Attacker | validation | 31 | 0 | 0 | 8 | 23 | 32 | 814.1 | 908 | 22.6% |
| Infiltration - Dropbox Download | train | 61 | 0 | 0 | 68 | 169 | 215 | 664.8 | 813 | 3.3% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 75 | 239.04 | 246 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 208 | 376 | 91.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 104.68 | 376 | 95.5% |
| SSH-BruteForce | train | 65,938 | 51 | 54 | 57 | 57 | 59 | 60 | 65 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 52 | 54 | 57 | 57 | 59 | 60 | 65 | 0.0% |
| Web Attack | train | 202 | 35 | 35 | 278 | 278 | 610 | 625.94 | 628 | 0.0% |
| Web Attack | validation | 34 | 48 | 123.9 | 278 | 278 | 610 | 612 | 612 | 0.0% |

## SSH-BruteForce

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 13,096
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Total Length of Bwd Packet | backward | 0.9985 | 1.0000 | 0.9992 |
| Fwd Packet Length Max | forward | 0.9805 | 1.0000 | 0.9902 |
| Bwd Packet Length Max | backward | 0.8830 | 1.0000 | 0.9378 |
| Bwd Init Win Bytes | backward | 0.8827 | 0.9999 | 0.9377 |
| Packet Length Max | not direction-specific | 0.8794 | 1.0000 | 0.9358 |
| PSH Flag Count | not direction-specific | 0.8745 | 1.0000 | 0.9330 |
| Fwd PSH Flags | forward | 0.8322 | 1.0000 | 0.9084 |
| Bwd Packet Length Std | backward | 0.6735 | 0.9986 | 0.8045 |

### Top features

- **single feature:** Total Length of Bwd Packet, Fwd Packet Length Max, Bwd Packet Length Max, Bwd Init Win Bytes, Packet Length Max
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1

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

### SSH-BruteForce: distribution of Bwd Init Win Bytes (backward)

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
| **SSH-BruteForce** | train | 65,938 | 230 | 230 | 230 | 230 | 230 | 230 | 240 | 0.0% |
| **SSH-BruteForce** | validation | 13,096 | 230 | 230 | 230 | 230 | 230 | 230 | 240 | 0.0% |
| Web Attack | train | 202 | 219 | 219 | 1228 | 1228 | 1281 | 1284 | 1284 | 0.0% |
| Web Attack | validation | 34 | 220 | 220 | 1228 | 1228 | 1281 | 1284 | 1284 | 0.0% |

### SSH-BruteForce: distribution of Packet Length Max (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 120 | 695 | 1173 | 2342 | 64240 | 7.2% |
| BENIGN | validation | 308,869 | 0 | 0 | 125 | 788 | 1173 | 2092 | 51100 | 6.8% |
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
| **SSH-BruteForce** | train | 65,938 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| **SSH-BruteForce** | validation | 13,096 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 202 | 509 | 526.03 | 1068 | 1853.5 | 1935 | 2920 | 4012 | 0.0% |
| Web Attack | validation | 34 | 630 | 774.54 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

## Web Attack

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 34
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Fwd Header Length | forward | 0.9444 | 0.5000 | 0.6538 |
| PSH Flag Count | not direction-specific | 0.4444 | 0.9412 | 0.6038 |
| Fwd Act Data Pkts | forward | 0.4444 | 0.9412 | 0.6038 |
| Bwd PSH Flags | backward | 0.3478 | 0.9412 | 0.5079 |
| Fwd PSH Flags | forward | 0.3478 | 0.9412 | 0.5079 |
| Total Fwd Packet | forward | 0.4474 | 0.5000 | 0.4722 |
| Fwd Packet Length Std | forward | 0.3864 | 0.5000 | 0.4359 |
| Bwd Init Win Bytes | backward | 0.2208 | 0.5000 | 0.3063 |

### Top features

- **single feature:** Fwd Header Length, PSH Flag Count, Fwd Act Data Pkts, Bwd PSH Flags, Fwd PSH Flags
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** Bwd IAT Max, Flow IAT Std, Subflow Fwd Bytes, Flow Bytes/s, Fwd Packet Length Std

### Web Attack: distribution of Fwd Header Length (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | -32664 | 8 | 72 | 168 | 232 | 900 | 32752 | 0.5% |
| BENIGN | validation | 308,869 | -32324 | 8 | 80 | 172 | 224 | 800 | 30692 | 0.5% |
| Botnet Ares | train | 100,045 | 112 | 112 | 112 | 112 | 112 | 112 | 532 | 0.0% |
| Botnet Ares | validation | 20,424 | 112 | 112 | 112 | 112 | 112 | 112 | 792 | 0.0% |
| DDoS-HOIC | train | 757,606 | 112 | 112 | 112 | 112 | 112 | 112 | 132 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 112 | 112 | 112 | 112 | 112 | 132 | 192 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 92 | 112 | 112 | 112 | 112 | 112 | 144 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 92 | 112 | 112 | 112 | 112 | 112 | 164 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | -32736 | -31541.1 | -16216 | 1848 | 16736 | 31876.5 | 32736 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | -32464 | -31930.4 | -17980 | -240 | 14832 | 32354.4 | 32688 | 0.0% |
| DoS GoldenEye | train | 15,792 | 168 | 168 | 168 | 200 | 200 | 464 | 608 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 168 | 168 | 200 | 200 | 200 | 464 | 528 | 0.0% |
| DoS Hulk | train | 1,262,212 | 168 | 168 | 168 | 168 | 200 | 264 | 392 | 0.0% |
| DoS Hulk | validation | 132,699 | 168 | 168 | 168 | 168 | 200 | 248 | 360 | 0.0% |
| DoS Slowloris | train | 5,943 | 32 | 32 | 64 | 456 | 496 | 536 | 536 | 0.0% |
| DoS Slowloris | validation | 1,088 | 32 | 32 | 64 | 456 | 496 | 536 | 536 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 40 | 48.6 | 80 | 80 | 265 | 2203.44 | 5872 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 60 | 66 | 80 | 220 | 340 | 2562.4 | 3112 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | -31084 | -12385.6 | 212 | 232 | 792 | 16492 | 28192 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 312 | 319.68 | 740 | 1040 | 1040 | 1040 | 1040 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 24 | 24 | 24 | 24 | 320 | 800 | 0.4% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 24 | 24 | 24 | 24 | 200 | 800 | 0.3% |
| SSH-BruteForce | train | 65,938 | 648 | 680 | 744 | 744 | 776 | 872 | 936 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 648 | 680 | 744 | 744 | 776 | 872 | 904 | 0.0% |
| **Web Attack** | train | 202 | 132 | 132 | 3112 | 3112 | 4112 | 4132 | 4164 | 0.0% |
| **Web Attack** | validation | 34 | 132 | 138.6 | 3112 | 3112 | 4132 | 4132 | 4132 | 0.0% |

### Web Attack: distribution of PSH Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 5 | 10 | 31 | 16300 | 27.4% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 6 | 10 | 28 | 827 | 25.7% |
| Botnet Ares | train | 100,045 | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 0.0% |
| Botnet Ares | validation | 20,424 | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 0.0% |
| DDoS-HOIC | train | 757,606 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 2 | 2 | 2 | 2 | 2 | 2 | 6 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 259 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 15,792 | 2 | 2 | 2 | 2 | 2 | 10 | 12 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 2 | 2 | 2 | 2 | 2 | 10 | 11 | 0.0% |
| DoS Hulk | train | 1,262,212 | 2 | 2 | 2 | 2 | 2 | 4 | 8 | 0.0% |
| DoS Hulk | validation | 132,699 | 2 | 2 | 2 | 2 | 2 | 4 | 7 | 0.0% |
| DoS Slowloris | train | 5,943 | 1 | 1 | 2 | 11 | 11 | 11 | 11 | 0.0% |
| DoS Slowloris | validation | 1,088 | 1 | 1 | 2 | 11 | 11 | 11 | 11 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 4 | 4 | 4 | 4 | 12.25 | 41.28 | 68 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 4 | 4 | 4 | 10 | 17.5 | 37.6 | 40 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2 | 2 | 8 | 12 | 40 | 797.2 | 955 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 14 | 14.42 | 36.5 | 52 | 52 | 52 | 52 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 6 | 20 | 87.7% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 5 | 20 | 93.9% |
| SSH-BruteForce | train | 65,938 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 0.0% |
| **Web Attack** | train | 202 | 2 | 2 | 202 | 202 | 202 | 202 | 203 | 0.0% |
| **Web Attack** | validation | 34 | 2 | 2 | 202 | 202 | 202 | 202 | 202 | 0.0% |

### Web Attack: distribution of Fwd Act Data Pkts (forward)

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
| DDoS-LOIC-UDP | train | 1,769 | 1698 | 1821.36 | 109581 | 125136 | 138530 | 200588 | 309628 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 1785 | 1816.5 | 110340 | 120856 | 135349 | 163545 | 164720 | 0.0% |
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
| **Web Attack** | train | 202 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |
| **Web Attack** | validation | 34 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |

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

### Web Attack: distribution of Bwd IAT Max (backward)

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
| DoS Slowloris | train | 5,943 | 0 | 0 | 7.51122e+07 | 7.60717e+07 | 9.99995e+07 | 1.17247e+08 | 1.19464e+08 | 10.6% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 7.53415e+07 | 7.63455e+07 | 1.00002e+08 | 1.05168e+08 | 1.17239e+08 | 11.9% |
| Infiltration - Communication Victim Attacker | train | 144 | 32715 | 557029 | 6.00998e+07 | 6.01024e+07 | 6.01044e+07 | 7.07591e+07 | 9.89057e+07 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 23725 | 4.702e+06 | 6.00964e+07 | 6.01022e+07 | 6.01058e+07 | 6.23924e+07 | 6.24458e+07 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 1 | 16 | 109508 | 6.15334e+06 | 5.47013e+07 | 5.88856e+07 | 5.89617e+07 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 5.95235e+06 | 5.95616e+06 | 6.07015e+06 | 6.34202e+06 | 3.24267e+07 | 5.8847e+07 | 5.88763e+07 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 1.59996e+07 | 2.19964e+07 | 80.2% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 1.59996e+07 | 1.60003e+07 | 90.7% |
| SSH-BruteForce | train | 65,938 | 55858 | 79303.8 | 117922 | 136852 | 160063 | 241458 | 400597 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 56309 | 81791.8 | 118278 | 137302 | 160256 | 244091 | 315524 | 0.0% |
| **Web Attack** | train | 202 | 1.00961e+06 | 1.0121e+06 | 1.02478e+06 | 1.16183e+06 | 1.31415e+06 | 5.00518e+06 | 5.0052e+06 | 0.0% |
| **Web Attack** | validation | 34 | 1.01837e+06 | 1.01842e+06 | 1.02736e+06 | 1.16739e+06 | 1.23341e+06 | 5.00379e+06 | 5.0052e+06 | 0.0% |

### Web Attack: distribution of Flow IAT Std (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 23091.3 | 245708 | 4.10423e+06 | 2.67762e+07 | 8.48044e+07 | 9.9% |
| BENIGN | validation | 308,869 | 0 | 0 | 29930.3 | 246468 | 3.86693e+06 | 2.67242e+07 | 8.47914e+07 | 8.5% |
| Botnet Ares | train | 100,045 | 1019.89 | 2564.36 | 3020.38 | 3205.51 | 3386.98 | 8356.27 | 1.14109e+07 | 0.0% |
| Botnet Ares | validation | 20,424 | 565.909 | 2732.16 | 3146.51 | 3328.58 | 3483.78 | 6989.14 | 49750.1 | 0.0% |
| DDoS-HOIC | train | 757,606 | 124.843 | 358.798 | 938.977 | 3927.64 | 6996.48 | 24724.3 | 63388.5 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 156.944 | 380.338 | 4673.37 | 17320.8 | 35978.6 | 222284 | 1.97103e+06 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 150135 | 467940 | 3.71276e+06 | 7.47695e+06 | 1.12842e+07 | 3.03841e+07 | 3.61316e+07 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 215592 | 473443 | 3.67364e+06 | 7.3114e+06 | 1.09708e+07 | 2.97531e+07 | 3.28841e+07 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 11125.4 | 14501.1 | 17913.8 | 19278.2 | 21808.8 | 60755.7 | 67493 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 15692 | 15911.1 | 18010.9 | 19859 | 21694.2 | 58801.4 | 63877.6 | 0.0% |
| DoS GoldenEye | train | 15,792 | 626545 | 1.63879e+06 | 1.76708e+06 | 2.62961e+06 | 3.2829e+06 | 3.24216e+07 | 3.50801e+07 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 1.25881e+06 | 1.5542e+06 | 2.52713e+06 | 3.61871e+06 | 7.66195e+06 | 3.2708e+07 | 3.27209e+07 | 0.0% |
| DoS Hulk | train | 1,262,212 | 114.547 | 7889.82 | 16971.5 | 21486.1 | 32023.7 | 322384 | 2.44365e+06 | 0.0% |
| DoS Hulk | validation | 132,699 | 314.064 | 9203.29 | 17306.4 | 21525.5 | 31935.1 | 322520 | 2.43954e+06 | 0.0% |
| DoS Slowloris | train | 5,943 | 0 | 0 | 1.34377e+07 | 1.35334e+07 | 5.77347e+07 | 6.76927e+07 | 6.89728e+07 | 10.6% |
| DoS Slowloris | validation | 1,088 | 0 | 0 | 1.34611e+07 | 1.36014e+07 | 5.7736e+07 | 6.07188e+07 | 6.7688e+07 | 11.9% |
| Infiltration - Communication Victim Attacker | train | 144 | 8843.83 | 144631 | 1.19693e+07 | 2.27081e+07 | 2.27102e+07 | 2.58501e+07 | 2.68611e+07 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 6359.17 | 848784 | 9.37971e+06 | 1.2436e+07 | 2.27096e+07 | 2.39827e+07 | 2.45279e+07 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 7474.09 | 7550.38 | 19449.5 | 2.21386e+06 | 9.37355e+06 | 1.99372e+07 | 2.10802e+07 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 2.24774e+06 | 2.24882e+06 | 2.2825e+06 | 2.31569e+06 | 6.30832e+06 | 1.50876e+07 | 1.5396e+07 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 129.503 | 5.13061e+06 | 7.81147e+06 | 73.2% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 5.17031e+06 | 6.01441e+06 | 87.2% |
| SSH-BruteForce | train | 65,938 | 7076.15 | 13181.1 | 17444.3 | 19926.4 | 22659.7 | 32251.9 | 51364.4 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 7764.8 | 13300 | 17580.9 | 19969.1 | 22630.1 | 32602.1 | 42541.9 | 0.0% |
| **Web Attack** | train | 202 | 344890 | 346937 | 362142 | 411114 | 415948 | 1.66795e+06 | 1.82177e+06 | 0.0% |
| **Web Attack** | validation | 34 | 361027 | 361028 | 361801 | 411672 | 415200 | 1.53906e+06 | 1.56409e+06 | 0.0% |

### Web Attack: distribution of Subflow Fwd Bytes (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 16 | 26 | 60 | 203 | 4030 | 8.0% |
| BENIGN | validation | 308,869 | 0 | 0 | 16 | 27 | 62 | 193 | 4549 | 7.4% |
| Botnet Ares | train | 100,045 | 27 | 32 | 32 | 32 | 32 | 32 | 16435 | 0.0% |
| Botnet Ares | validation | 20,424 | 28 | 32 | 32 | 32 | 32 | 32 | 5020 | 0.0% |
| DDoS-HOIC | train | 757,606 | 7 | 24 | 27 | 30 | 31 | 36 | 36 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 22 | 24 | 27 | 30 | 31 | 36 | 112 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-UDP | train | 1,769 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 259 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 15,792 | 18 | 25 | 37 | 44 | 54 | 223 | 358 | 0.0% |
| DoS GoldenEye | validation | 2,346 | 19 | 24 | 36 | 42 | 53 | 241.75 | 400 | 0.0% |
| DoS Hulk | train | 1,262,212 | 18 | 26 | 31 | 34 | 37 | 89 | 166 | 0.0% |
| DoS Hulk | validation | 132,699 | 19 | 26 | 31 | 34 | 37 | 87 | 148 | 0.0% |
| DoS Slowloris | train | 5,943 | 4 | 4 | 4 | 140 | 140 | 148 | 148 | 0.0% |
| DoS Slowloris | validation | 1,088 | 4 | 4 | 4 | 140 | 140 | 148 | 148 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 20 | 33.16 | 40 | 42.5 | 128.5 | 351.99 | 464 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 18 | 24.6 | 40 | 107 | 208 | 290 | 296 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 8 | 10.4 | 24 | 26 | 36 | 785 | 824 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 23 | 23 | 23 | 23 | 28 | 70.6 | 73 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 300 | 300 | 87.9% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 50 | 300 | 94.3% |
| SSH-BruteForce | train | 65,938 | 37 | 39 | 41 | 42 | 43 | 45 | 48 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 37 | 39 | 41 | 41 | 42 | 44 | 47 | 0.0% |
| **Web Attack** | train | 202 | 42 | 44.02 | 180 | 181 | 211 | 211 | 211 | 0.0% |
| **Web Attack** | validation | 34 | 52 | 53.65 | 180 | 196 | 211 | 211 | 211 | 0.0% |

### Web Attack: distribution of Flow Bytes/s (not direction-specific)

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
| DoS Slowloris | train | 5,943 | 0.133931 | 0.136464 | 0.160001 | 23.4125 | 23.6435 | 4e+06 | 8e+06 | 0.0% |
| DoS Slowloris | validation | 1,088 | 0.136473 | 0.152138 | 0.159997 | 23.3769 | 23.6032 | 4e+06 | 7.93333e+07 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 144 | 9.49745 | 9.5074 | 9.56667 | 9.56695 | 68.4489 | 5949.87 | 46268.7 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 31 | 9.56432 | 9.565 | 9.56701 | 69.8994 | 84.174 | 45245.9 | 61678.4 | 0.0% |
| Infiltration - Dropbox Download | train | 61 | 2.31619 | 2.79224 | 41.6421 | 1916.71 | 25079.9 | 49322.5 | 49844.3 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 29.3508 | 29.3698 | 29.6818 | 29.9542 | 35.2479 | 134.783 | 140.801 | 0.0% |
| Infiltration - NMAP Portscan | train | 36,084 | 0 | 0 | 0 | 0 | 0 | 142582 | 9.85714e+06 | 87.8% |
| Infiltration - NMAP Portscan | validation | 4,193 | 0 | 0 | 0 | 0 | 0 | 45390.3 | 2.13402e+06 | 94.2% |
| SSH-BruteForce | train | 65,938 | 8119.55 | 10773.6 | 11895 | 12259.5 | 13031.5 | 17006.9 | 46811.5 | 0.0% |
| SSH-BruteForce | validation | 13,096 | 9018.38 | 10669.6 | 11864.7 | 12225.9 | 12944.7 | 16906.7 | 41786.5 | 0.0% |
| **Web Attack** | train | 202 | 179.112 | 184.249 | 2244.86 | 2267.8 | 4310.4 | 4647.46 | 4879.8 | 0.0% |
| **Web Attack** | validation | 34 | 231.123 | 461.015 | 2245.49 | 2263.91 | 4280.09 | 4346.86 | 4349 | 0.0% |

### Web Attack: distribution of Fwd Packet Length Std (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 1,459,359 | 0 | 0 | 0 | 72.0014 | 196.152 | 818.412 | 11999.8 | 26.9% |
| BENIGN | validation | 308,869 | 0 | 0 | 0 | 80.0567 | 200.639 | 793.006 | 10173.1 | 25.3% |
| Botnet Ares | train | 100,045 | 124.325 | 145.792 | 145.792 | 145.792 | 145.792 | 145.792 | 25412.4 | 0.0% |
| Botnet Ares | validation | 20,424 | 127.456 | 145.792 | 145.792 | 145.792 | 145.792 | 145.792 | 23863.7 | 0.0% |
| DDoS-HOIC | train | 757,606 | 32.6466 | 110.462 | 122.089 | 138.189 | 141.32 | 163.233 | 163.233 | 0.0% |
| DDoS-HOIC | validation | 143,128 | 100.539 | 110.462 | 122.537 | 138.189 | 141.32 | 163.233 | 195.101 | 0.0% |
| DDoS-LOIC-HTTP | train | 202,530 | 8.16497 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 10 | 0.0% |
| DDoS-LOIC-HTTP | validation | 38,775 | 7.55929 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 10 | 0.0% |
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
| **Web Attack** | train | 202 | 197.184 | 198.886 | 272.703 | 272.703 | 291.539 | 296.408 | 300.649 | 0.0% |
| **Web Attack** | validation | 34 | 239.629 | 245.427 | 272.703 | 272.703 | 291.539 | 292.709 | 292.709 | 0.0% |

