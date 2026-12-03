# Checks on near-perfect classes (train and validation only)

Classes with F1 >= 0.99 in at least one model.
Forward means sent by the host that started the flow, which is not always the attacker.
Impute-filled values are included.

## BENIGN

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 6,178
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Total Length of Bwd Packet | backward | 0.9957 | 0.9989 | 0.9973 |
| Bwd Packet Length Max | backward | 0.9957 | 0.9985 | 0.9971 |
| Packet Length Max | not direction-specific | 0.9957 | 0.9984 | 0.9970 |
| Bwd Init Win Bytes | backward | 0.9992 | 0.9929 | 0.9960 |
| Bwd Packet Length Std | backward | 0.9897 | 0.9998 | 0.9948 |
| FWD Init Win Bytes | forward | 0.9902 | 0.9880 | 0.9891 |
| Fwd Seg Size Min | forward | 0.9678 | 0.9888 | 0.9782 |
| Subflow Bwd Bytes | backward | 0.9885 | 0.9220 | 0.9541 |

### Top features

- **single feature:** Total Length of Bwd Packet, Bwd Packet Length Max, Packet Length Max, Bwd Init Win Bytes, Bwd Packet Length Std
- **random_forest_balanced permutation:** FWD Init Win Bytes, Fwd Seg Size Min, Total Length of Bwd Packet, FIN Flag Count, CWR Flag Count
- **random_forest_unweighted permutation:** FWD Init Win Bytes, FIN Flag Count, Dst Port, Bwd Packet Length Std, SYN Flag Count

### BENIGN: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 29,188 | 0 | 0 | 163.75 | 706 | 1731 | 60996.5 | 3.73262e+07 | 11.7% |
| **BENIGN** | validation | 6,178 | 0 | 0 | 170 | 835 | 1640 | 38807.1 | 1.04069e+06 | 11.6% |
| Botnet Ares | train | 2,001 | 129 | 129 | 129 | 129 | 129 | 129 | 140 | 0.0% |
| Botnet Ares | validation | 409 | 129 | 129 | 129 | 129 | 129 | 129 | 129 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 256 | 256 | 256 | 300.24 | 301 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 256 | 256 | 256 | 83632.5 | 102976 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 3383 | 4099 | 4790 | 240527 | 261081 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1607 | 1607.06 | 1608 | 1608 | 2702 | 9967.98 | 10362 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 3746 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1892.41 | 1953 | 91.7% |
| SSH-BruteForce | train | 1,319 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| SSH-BruteForce | validation | 262 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| Web Attack | train | 60 | 388 | 388 | 2157.5 | 72488 | 189906 | 192199 | 195331 | 0.0% |
| Web Attack | validation | 34 | 528 | 1677.72 | 72485.2 | 72495.5 | 189908 | 190019 | 190022 | 0.0% |

### BENIGN: distribution of Bwd Packet Length Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 29,188 | 0 | 0 | 116 | 488 | 1173 | 1884 | 14592 | 11.7% |
| **BENIGN** | validation | 6,178 | 0 | 0 | 122 | 706 | 1173 | 1884 | 1884 | 11.6% |
| Botnet Ares | train | 2,001 | 112 | 112 | 112 | 112 | 112 | 112 | 123 | 0.0% |
| Botnet Ares | validation | 409 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 128 | 128 | 128 | 267 | 267 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 128 | 128 | 128 | 1213 | 1460 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 1460 | 1460 | 1460 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 256 | 256 | 256 | 256 | 858.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1878.34 | 1880 | 91.7% |
| SSH-BruteForce | train | 1,319 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 262 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 60 | 388 | 388 | 1068 | 1870 | 1935 | 4012 | 4012 | 0.0% |
| Web Attack | validation | 34 | 528 | 706.2 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### BENIGN: distribution of Packet Length Max (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 29,188 | 0 | 0 | 119 | 637 | 1173 | 2469 | 35040 | 7.2% |
| **BENIGN** | validation | 6,178 | 0 | 0 | 126 | 788 | 1173 | 1945.23 | 35040 | 6.9% |
| Botnet Ares | train | 2,001 | 285 | 326 | 326 | 326 | 326 | 365 | 64240 | 0.0% |
| Botnet Ares | validation | 409 | 285 | 326 | 326 | 326 | 326 | 326 | 64240 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| DoS Slowloris | validation | 22 | 8 | 8 | 8 | 119 | 230 | 230 | 230 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 160 | 160 | 160 | 160 | 479.5 | 988.2 | 1049 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 160 | 160 | 160 | 176 | 912 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 1460 | 1460 | 1460 | 18939.8 | 23040 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 325 | 325 | 325 | 325 | 892.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 88.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1878.34 | 1880 | 90.5% |
| SSH-BruteForce | train | 1,319 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 262 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 60 | 509 | 509.59 | 1068 | 1870 | 1935 | 4012 | 4012 | 0.0% |
| Web Attack | validation | 34 | 630 | 774.54 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### BENIGN: distribution of Bwd Init Win Bytes (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 29,188 | 0 | 0 | 0 | 141 | 7170 | 62968 | 65535 | 40.6% |
| **BENIGN** | validation | 6,178 | 0 | 0 | 0 | 149 | 62852 | 64000 | 65535 | 37.4% |
| Botnet Ares | train | 2,001 | 219 | 219 | 219 | 219 | 219 | 219 | 5617 | 0.0% |
| Botnet Ares | validation | 409 | 219 | 219 | 219 | 219 | 219 | 219 | 1488 | 0.0% |
| DDoS-HOIC | train | 15,153 | 211 | 219 | 219 | 219 | 219 | 219 | 219 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 219 | 219 | 219 | 219 | 219 | 219 | 219 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 211 | 211 | 211 | 211 | 211 | 211 | 211 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 211 | 211 | 211 | 211 | 211 | 211 | 211 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 219 | 219 | 219 | 220 | 221 | 5.4% |
| DoS GoldenEye | validation | 47 | 0 | 0 | 219 | 219 | 219 | 219 | 219 | 4.3% |
| DoS Hulk | train | 25,245 | 0 | 219 | 219 | 219 | 237 | 237 | 237 | 0.2% |
| DoS Hulk | validation | 2,654 | 0 | 219 | 219 | 219 | 237 | 237 | 237 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 219 | 219 | 219 | 53.8% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 109.5 | 219 | 219 | 219 | 50.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 244 | 252.17 | 1531 | 3891 | 3891 | 3891 | 3891 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 108.49 | 1531 | 3096 | 3891 | 3891 | 3891 | 5.0% |
| Infiltration - Dropbox Download | train | 20 | 61 | 61 | 61 | 65 | 90 | 1675 | 1675 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 63 | 66.18 | 118 | 124 | 131 | 1463.1 | 1548 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 26847 | 26847 | 95.3% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 11363.4 | 26847 | 92.9% |
| SSH-BruteForce | train | 1,319 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 0.0% |
| SSH-BruteForce | validation | 262 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 0.0% |
| Web Attack | train | 60 | 219 | 219 | 221 | 1228 | 1281 | 1284 | 1284 | 0.0% |
| Web Attack | validation | 34 | 220 | 220 | 1228 | 1228 | 1281 | 1284 | 1284 | 0.0% |

### BENIGN: distribution of Bwd Packet Length Std (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 29,188 | 0 | 0 | 0 | 218.24 | 430.099 | 697.086 | 5936.52 | 32.2% |
| **BENIGN** | validation | 6,178 | 0 | 0 | 0 | 218.24 | 430.099 | 696.628 | 763.684 | 30.5% |
| Botnet Ares | train | 2,001 | 23.4613 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 53.6144 | 0.0% |
| Botnet Ares | validation | 409 | 15.8156 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 0.0% |
| DDoS-HOIC | train | 15,153 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 431.114 | 482 | 482 | 482 | 482 | 482 | 482 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 431.114 | 482 | 482 | 482 | 482 | 482 | 482 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 296.055 | 296.055 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS GoldenEye | validation | 47 | 331 | 331 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS Hulk | train | 25,245 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Hulk | validation | 2,654 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 42.5437 | 73.9008 | 73.9008 | 73.9008 | 73.9008 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 51.2899 | 73.9008 | 73.9008 | 557.923 | 671.146 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 23.7543 | 24.287 | 458.481 | 570.149 | 606.418 | 694.418 | 710.95 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 57.223 | 57.228 | 57.3071 | 57.3071 | 285.073 | 633.572 | 641.287 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 837.631 | 1025.88 | 92.8% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 850.456 | 940 | 91.7% |
| SSH-BruteForce | train | 1,319 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| SSH-BruteForce | validation | 262 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 263.575 | 0.0% |
| Web Attack | train | 60 | 173.519 | 173.519 | 365.334 | 372.699 | 590.238 | 1881.05 | 2006 | 0.0% |
| Web Attack | validation | 34 | 236.129 | 278.73 | 365.299 | 372.635 | 372.724 | 1325.18 | 1794.22 | 0.0% |

### BENIGN: distribution of FWD Init Win Bytes (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 29,188 | 0 | 0 | 256 | 8192 | 8192 | 63825 | 65535 | 20.7% |
| **BENIGN** | validation | 6,178 | 0 | 0 | 257 | 8192 | 8192 | 65535 | 65535 | 19.0% |
| Botnet Ares | train | 2,001 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Botnet Ares | validation | 409 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-HOIC | train | 15,153 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS GoldenEye | validation | 47 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | train | 25,245 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | validation | 2,654 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | train | 119 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | validation | 22 | 211 | 211 | 211 | 13547 | 26883 | 26883 | 26883 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 255 | 8192 | 8192 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 2053 | 2053 | 90.0% |
| Infiltration - Dropbox Download | train | 20 | 257 | 257.19 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 254 | 254 | 254.5 | 255 | 257 | 7715.96 | 8192 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 1024 | 1024 | 1024 | 32768 | 65535 | 2.2% |
| Infiltration - NMAP Portscan | validation | 84 | 128 | 446.72 | 1024 | 1024 | 1024 | 8192 | 8192 | 0.0% |
| SSH-BruteForce | train | 1,319 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| SSH-BruteForce | validation | 262 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Web Attack | train | 60 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Web Attack | validation | 34 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |

### BENIGN: distribution of Fwd Seg Size Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 29,188 | 0 | 0 | 20 | 20 | 20 | 28 | 44 | 1.1% |
| **BENIGN** | validation | 6,178 | 0 | 8 | 20 | 20 | 20 | 32 | 44 | 0.8% |
| Botnet Ares | train | 2,001 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Botnet Ares | validation | 409 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | train | 15,153 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DoS GoldenEye | train | 316 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | validation | 47 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | train | 25,245 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | validation | 2,654 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | train | 119 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | validation | 22 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 20 | 20 | 20 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 90.0% |
| Infiltration - Dropbox Download | train | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 8 | 24 | 24 | 24 | 40 | 40 | 0.3% |
| Infiltration - NMAP Portscan | validation | 84 | 20 | 20 | 24 | 24 | 24 | 36.68 | 40 | 0.0% |
| SSH-BruteForce | train | 1,319 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| SSH-BruteForce | validation | 262 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Web Attack | train | 60 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Web Attack | validation | 34 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |

### BENIGN: distribution of FIN Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 29,188 | 0 | 0 | 0 | 0 | 2 | 2 | 11 | 58.7% |
| **BENIGN** | validation | 6,178 | 0 | 0 | 0 | 0 | 2 | 2 | 10 | 59.9% |
| Botnet Ares | train | 2,001 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| Botnet Ares | validation | 409 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-HOIC | train | 15,153 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 20.9% |
| DoS GoldenEye | validation | 47 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 17.0% |
| DoS Hulk | train | 25,245 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Hulk | validation | 2,654 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0.81 | 1 | 95.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 0 | 2 | 2 | 3 | 3 | 35.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 4 | 8 | 89.9% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 90.5% |
| SSH-BruteForce | train | 1,319 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| SSH-BruteForce | validation | 262 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| Web Attack | train | 60 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| Web Attack | validation | 34 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |

### BENIGN: distribution of CWR Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 29,188 | 0 | 0 | 0 | 0 | 1 | 2 | 6 | 61.1% |
| **BENIGN** | validation | 6,178 | 0 | 0 | 0 | 0 | 1 | 2 | 6 | 58.2% |
| Botnet Ares | train | 2,001 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 409 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | train | 15,153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | validation | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | train | 25,245 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | validation | 2,654 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 90.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 20.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0.94 | 1 | 85.7% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 88.1% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 90.5% |
| SSH-BruteForce | train | 1,319 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 60 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

### BENIGN: distribution of Dst Port (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 29,188 | 0 | 53 | 80 | 443 | 3389 | 3389 | 62688 | 0.4% |
| **BENIGN** | validation | 6,178 | 0 | 53 | 80 | 443 | 3389 | 3389 | 54481 | 0.4% |
| Botnet Ares | train | 2,001 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| Botnet Ares | validation | 409 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| DDoS-HOIC | train | 15,153 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | train | 316 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | validation | 47 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | train | 25,245 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | validation | 2,654 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | train | 119 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | validation | 22 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 19.21 | 687.25 | 3006 | 8087.5 | 59330.6 | 62380 | 0.3% |
| Infiltration - NMAP Portscan | validation | 84 | 22 | 22 | 1132.5 | 2637.5 | 6945.25 | 51603.1 | 54045 | 0.0% |
| SSH-BruteForce | train | 1,319 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| SSH-BruteForce | validation | 262 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| Web Attack | train | 60 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Web Attack | validation | 34 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |

### BENIGN: distribution of SYN Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **BENIGN** | train | 29,188 | 0 | 0 | 0 | 2 | 2 | 3 | 21 | 29.1% |
| **BENIGN** | validation | 6,178 | 0 | 0 | 0 | 2 | 2 | 4 | 9 | 27.7% |
| Botnet Ares | train | 2,001 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| Botnet Ares | validation | 409 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-HOIC | train | 15,153 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 2 | 2 | 2 | 2 | 2 | 3 | 5 | 0.0% |
| DoS GoldenEye | validation | 47 | 2 | 2 | 2 | 2 | 2 | 3 | 3 | 0.0% |
| DoS Hulk | train | 25,245 | 2 | 2 | 2 | 2 | 2 | 3 | 6 | 0.0% |
| DoS Hulk | validation | 2,654 | 2 | 2 | 2 | 2 | 2 | 3 | 5 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 3 | 4 | 4 | 5 | 41.2% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 1.5 | 4 | 4.79 | 5 | 50.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 90.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 2 | 2 | 2 | 2 | 2 | 20.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 1.88 | 2 | 85.7% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 1 | 1 | 1 | 8 | 11 | 5.4% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0.83 | 1 | 1 | 1 | 5.19 | 11 | 1.2% |
| SSH-BruteForce | train | 1,319 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| SSH-BruteForce | validation | 262 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| Web Attack | train | 60 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| Web Attack | validation | 34 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |

## Botnet Ares

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 409
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Bwd Packet Length Std | backward | 1.0000 | 0.9976 | 0.9988 |
| Packet Length Max | not direction-specific | 1.0000 | 0.9902 | 0.9951 |
| Packet Length Std | not direction-specific | 1.0000 | 0.9902 | 0.9951 |
| Packet Length Mean | not direction-specific | 1.0000 | 0.9878 | 0.9938 |
| Packet Length Variance | not direction-specific | 1.0000 | 0.9878 | 0.9938 |
| Average Packet Size | not direction-specific | 1.0000 | 0.9878 | 0.9938 |
| Dst Port | not direction-specific | 0.9533 | 1.0000 | 0.9761 |
| Bwd Packet Length Mean | backward | 0.9106 | 0.9976 | 0.9521 |

### Top features

- **single feature:** Bwd Packet Length Std, Packet Length Max, Packet Length Std, Packet Length Mean, Packet Length Variance
- **random_forest_balanced permutation:** Dst Port
- **random_forest_unweighted permutation:** Dst Port

### Botnet Ares: distribution of Bwd Packet Length Std (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 218.24 | 430.099 | 697.086 | 5936.52 | 32.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 218.24 | 430.099 | 696.628 | 763.684 | 30.5% |
| **Botnet Ares** | train | 2,001 | 23.4613 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 53.6144 | 0.0% |
| **Botnet Ares** | validation | 409 | 15.8156 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 0.0% |
| DDoS-HOIC | train | 15,153 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 431.114 | 482 | 482 | 482 | 482 | 482 | 482 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 431.114 | 482 | 482 | 482 | 482 | 482 | 482 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 296.055 | 296.055 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS GoldenEye | validation | 47 | 331 | 331 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS Hulk | train | 25,245 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Hulk | validation | 2,654 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 42.5437 | 73.9008 | 73.9008 | 73.9008 | 73.9008 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 51.2899 | 73.9008 | 73.9008 | 557.923 | 671.146 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 23.7543 | 24.287 | 458.481 | 570.149 | 606.418 | 694.418 | 710.95 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 57.223 | 57.228 | 57.3071 | 57.3071 | 285.073 | 633.572 | 641.287 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 837.631 | 1025.88 | 92.8% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 850.456 | 940 | 91.7% |
| SSH-BruteForce | train | 1,319 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| SSH-BruteForce | validation | 262 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 263.575 | 0.0% |
| Web Attack | train | 60 | 173.519 | 173.519 | 365.334 | 372.699 | 590.238 | 1881.05 | 2006 | 0.0% |
| Web Attack | validation | 34 | 236.129 | 278.73 | 365.299 | 372.635 | 372.724 | 1325.18 | 1794.22 | 0.0% |

### Botnet Ares: distribution of Packet Length Max (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 119 | 637 | 1173 | 2469 | 35040 | 7.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 126 | 788 | 1173 | 1945.23 | 35040 | 6.9% |
| **Botnet Ares** | train | 2,001 | 285 | 326 | 326 | 326 | 326 | 365 | 64240 | 0.0% |
| **Botnet Ares** | validation | 409 | 285 | 326 | 326 | 326 | 326 | 326 | 64240 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| DoS Slowloris | validation | 22 | 8 | 8 | 8 | 119 | 230 | 230 | 230 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 160 | 160 | 160 | 160 | 479.5 | 988.2 | 1049 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 160 | 160 | 160 | 176 | 912 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 1460 | 1460 | 1460 | 18939.8 | 23040 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 325 | 325 | 325 | 325 | 892.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 88.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1878.34 | 1880 | 90.5% |
| SSH-BruteForce | train | 1,319 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 262 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 60 | 509 | 509.59 | 1068 | 1870 | 1935 | 4012 | 4012 | 0.0% |
| Web Attack | validation | 34 | 630 | 774.54 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### Botnet Ares: distribution of Packet Length Std (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 49.4975 | 157.037 | 327.254 | 712.492 | 6874.51 | 7.8% |
| BENIGN | validation | 6,178 | 0 | 0 | 53.2393 | 187.071 | 325.569 | 703.924 | 5888.87 | 7.5% |
| **Botnet Ares** | train | 2,001 | 92.4472 | 104.566 | 104.566 | 104.566 | 104.566 | 116.263 | 22377.3 | 0.0% |
| **Botnet Ares** | validation | 409 | 92.4472 | 104.566 | 104.566 | 104.566 | 104.566 | 104.566 | 11306.8 | 0.0% |
| DDoS-HOIC | train | 15,153 | 294.004 | 297.307 | 298.669 | 300.916 | 301.401 | 305.223 | 305.223 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 265.431 | 290.195 | 298.669 | 300.916 | 301.401 | 305.223 | 305.223 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 290.116 | 320.568 | 320.568 | 320.568 | 320.568 | 320.568 | 339.887 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 304.206 | 320.568 | 320.568 | 320.568 | 320.568 | 320.568 | 320.568 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 190.993 | 218.063 | 261.766 | 316.096 | 332.149 | 365.643 | 390.246 | 0.0% |
| DoS GoldenEye | validation | 47 | 228.583 | 229.194 | 249.89 | 318.221 | 327.227 | 364.005 | 368.242 | 0.0% |
| DoS Hulk | train | 25,245 | 250.136 | 277.723 | 296.191 | 302.268 | 304.548 | 309.774 | 310.584 | 0.0% |
| DoS Hulk | validation | 2,654 | 258.167 | 278.66 | 296.483 | 302.268 | 304.632 | 309.721 | 310.584 | 0.0% |
| DoS Slowloris | train | 119 | 4.6188 | 4.6188 | 4.6188 | 113.296 | 115.375 | 120.799 | 120.799 | 0.0% |
| DoS Slowloris | validation | 22 | 4.6188 | 4.6188 | 4.87832 | 59.4765 | 115.375 | 116.397 | 116.669 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 75.7258 | 76.1419 | 77.9157 | 77.9157 | 96.733 | 239.38 | 240.427 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 77.9157 | 77.9157 | 77.9157 | 79.7762 | 239.613 | 647.792 | 689.723 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 22.6601 | 22.6746 | 335.875 | 439.949 | 468.292 | 2631.61 | 3082.61 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 62.3966 | 62.4114 | 62.6444 | 62.6444 | 217.164 | 484.762 | 491.983 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 561.3 | 783.218 | 89.6% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 550.473 | 623.146 | 90.5% |
| SSH-BruteForce | train | 1,319 | 194.013 | 197.1 | 202.018 | 202.033 | 203.741 | 205.495 | 211.008 | 0.0% |
| SSH-BruteForce | validation | 262 | 197.117 | 198.692 | 202.018 | 202.026 | 203.737 | 205.495 | 207.287 | 0.0% |
| Web Attack | train | 60 | 183.434 | 183.571 | 356.674 | 579.497 | 794.104 | 1199.99 | 1263.29 | 0.0% |
| Web Attack | validation | 34 | 235.325 | 275.349 | 356.663 | 356.746 | 794.069 | 1036.63 | 1155.99 | 0.0% |

### Botnet Ares: distribution of Packet Length Mean (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 53.9006 | 107.712 | 170.562 | 762.81 | 3014.97 | 7.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 54.5 | 116 | 170.562 | 665.675 | 2309.32 | 6.9% |
| **Botnet Ares** | train | 2,001 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 49.4 | 14186.4 | 0.0% |
| **Botnet Ares** | validation | 409 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 3632.4 | 0.0% |
| DDoS-HOIC | train | 15,153 | 100.8 | 118.2 | 120.8 | 124.4 | 125.1 | 130 | 130 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 107.727 | 118.2 | 120.9 | 124.4 | 125.1 | 130 | 167.308 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 123 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 98.4 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 76.7692 | 94.75 | 127.195 | 137.7 | 154.781 | 287.492 | 343.688 | 0.0% |
| DoS GoldenEye | validation | 47 | 103.5 | 103.96 | 122.3 | 138.6 | 147.4 | 189.271 | 189.714 | 0.0% |
| DoS Hulk | train | 25,245 | 84.2667 | 108.657 | 124.1 | 127.9 | 130.5 | 165.917 | 227.933 | 0.0% |
| DoS Hulk | validation | 2,654 | 90 | 108.682 | 124.1 | 127.9 | 130.4 | 164.667 | 191.308 | 0.0% |
| DoS Slowloris | train | 119 | 4 | 4 | 4 | 140 | 140.556 | 148.824 | 148.824 | 0.0% |
| DoS Slowloris | validation | 22 | 4 | 4 | 4 | 68.5789 | 140.556 | 148.824 | 148.824 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 33 | 38.3027 | 72 | 72 | 85.7143 | 137.992 | 138.438 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 72 | 72 | 72 | 79.1598 | 133.228 | 716.848 | 813.133 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 18.6429 | 18.6685 | 165.716 | 194.9 | 242.579 | 974.134 | 1009.75 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 43.3125 | 43.3462 | 43.8734 | 43.8734 | 104.288 | 310.681 | 320 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 300 | 389.6 | 88.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 219.497 | 221.111 | 90.5% |
| SSH-BruteForce | train | 1,319 | 90.3726 | 93.7347 | 99.5 | 100.196 | 102.067 | 106.205 | 112.415 | 0.0% |
| SSH-BruteForce | validation | 262 | 94.0612 | 95.3542 | 99.5 | 99.8478 | 101.711 | 104.892 | 106.814 | 0.0% |
| Web Attack | train | 60 | 81.5455 | 81.5991 | 259.043 | 490.319 | 792 | 798.223 | 803.315 | 0.0% |
| Web Attack | validation | 34 | 105.273 | 198.298 | 490.309 | 490.348 | 791.996 | 794.659 | 794.684 | 0.0% |

### Botnet Ares: distribution of Packet Length Variance (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 2450 | 24660.5 | 107095 | 507645 | 4.72589e+07 | 7.8% |
| BENIGN | validation | 6,178 | 0 | 0 | 2834.46 | 34995.5 | 105995 | 495510 | 3.46788e+07 | 7.5% |
| **Botnet Ares** | train | 2,001 | 8546.49 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 13517.2 | 5.00741e+08 | 0.0% |
| **Botnet Ares** | validation | 409 | 8546.49 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 1.27845e+08 | 0.0% |
| DDoS-HOIC | train | 15,153 | 86438.6 | 88391.3 | 89203.1 | 90550.3 | 90842.3 | 93161.1 | 93161.1 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 70453.7 | 84213.7 | 89203.1 | 90550.3 | 90842.3 | 93161.1 | 93161.1 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 84167.3 | 102764 | 102764 | 102764 | 102764 | 102764 | 115523 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 92541.2 | 102764 | 102764 | 102764 | 102764 | 102764 | 102764 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 36478.5 | 47551.5 | 68521.6 | 99916.9 | 110323 | 133695 | 152292 | 0.0% |
| DoS GoldenEye | validation | 47 | 52250.1 | 52530.1 | 62452.1 | 101264 | 107078 | 132520 | 135602 | 0.0% |
| DoS Hulk | train | 25,245 | 62568.1 | 77130.3 | 87729.4 | 91365.8 | 92749.7 | 95960.1 | 96462.7 | 0.0% |
| DoS Hulk | validation | 2,654 | 66650 | 77651.5 | 87902.3 | 91365.8 | 92800.5 | 95927.3 | 96462.7 | 0.0% |
| DoS Slowloris | train | 119 | 21.3333 | 21.3333 | 21.3333 | 12836 | 13311.4 | 14592.4 | 14592.4 | 0.0% |
| DoS Slowloris | validation | 22 | 21.3333 | 21.3333 | 24 | 6434.01 | 13311.4 | 13548.6 | 13611.7 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 5734.4 | 5798.33 | 6070.86 | 6070.86 | 10204.6 | 57307.4 | 57805.3 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 6070.86 | 6070.86 | 6070.86 | 6367.15 | 58293.6 | 427130 | 475718 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 513.478 | 514.137 | 113950 | 193555 | 219297 | 7.79249e+06 | 9.50247e+06 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 3893.33 | 3895.19 | 3924.32 | 3924.32 | 71023.3 | 235811 | 242047 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 315059 | 613431 | 89.6% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 304102 | 388311 | 90.5% |
| SSH-BruteForce | train | 1,319 | 37641 | 38848.4 | 40811.3 | 40817.2 | 41510.4 | 42228.1 | 44524.3 | 0.0% |
| SSH-BruteForce | validation | 262 | 38855.2 | 39478.4 | 40811.3 | 40814.4 | 41508.8 | 42228.1 | 42967.9 | 0.0% |
| Web Attack | train | 60 | 33647.9 | 33698.4 | 127216 | 335817 | 630601 | 1.44277e+06 | 1.5959e+06 | 0.0% |
| Web Attack | validation | 34 | 55377.8 | 79069.7 | 127208 | 127267 | 630546 | 1.10353e+06 | 1.3363e+06 | 0.0% |

### Botnet Ares: distribution of Dst Port (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 53 | 80 | 443 | 3389 | 3389 | 62688 | 0.4% |
| BENIGN | validation | 6,178 | 0 | 53 | 80 | 443 | 3389 | 3389 | 54481 | 0.4% |
| **Botnet Ares** | train | 2,001 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| **Botnet Ares** | validation | 409 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| DDoS-HOIC | train | 15,153 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | train | 316 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | validation | 47 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | train | 25,245 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | validation | 2,654 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | train | 119 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | validation | 22 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 19.21 | 687.25 | 3006 | 8087.5 | 59330.6 | 62380 | 0.3% |
| Infiltration - NMAP Portscan | validation | 84 | 22 | 22 | 1132.5 | 2637.5 | 6945.25 | 51603.1 | 54045 | 0.0% |
| SSH-BruteForce | train | 1,319 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| SSH-BruteForce | validation | 262 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| Web Attack | train | 60 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Web Attack | validation | 34 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |

## DDoS-HOIC

- Near-perfect in: logistic_regression, random_forest_balanced, random_forest_unweighted
- Validation rows: 2,863
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| FWD Init Win Bytes | forward | 0.6944 | 1.0000 | 0.8196 |
| Fwd Packet Length Max | forward | 0.4892 | 0.7737 | 0.5994 |
| Packet Length Std | not direction-specific | 0.4926 | 0.7639 | 0.5989 |
| Packet Length Variance | not direction-specific | 0.4926 | 0.7639 | 0.5989 |
| Packet Length Mean | not direction-specific | 0.4489 | 0.7639 | 0.5655 |
| Average Packet Size | not direction-specific | 0.4489 | 0.7639 | 0.5655 |
| Total Length of Fwd Packet | forward | 0.4152 | 0.7684 | 0.5391 |
| Fwd IAT Min | forward | 0.3863 | 0.8638 | 0.5339 |

### Top features

- **single feature:** FWD Init Win Bytes, Fwd Packet Length Max, Packet Length Std, Packet Length Variance, Packet Length Mean
- **random_forest_balanced permutation:** FWD Init Win Bytes, FIN Flag Count, Total Length of Bwd Packet, ECE Flag Count, Bwd Packet Length Std
- **random_forest_unweighted permutation:** FWD Init Win Bytes, FIN Flag Count, Dst Port, Bwd Packet Length Std, Bwd Packet Length Max
- **logistic_regression coefficient:** FWD Init Win Bytes, CWR Flag Count, RST Flag Count, Fwd Seg Size Min, Fwd RST Flags

### DDoS-HOIC: distribution of FWD Init Win Bytes (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 256 | 8192 | 8192 | 63825 | 65535 | 20.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 257 | 8192 | 8192 | 65535 | 65535 | 19.0% |
| Botnet Ares | train | 2,001 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Botnet Ares | validation | 409 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS GoldenEye | validation | 47 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | train | 25,245 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | validation | 2,654 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | train | 119 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | validation | 22 | 211 | 211 | 211 | 13547 | 26883 | 26883 | 26883 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 255 | 8192 | 8192 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 2053 | 2053 | 90.0% |
| Infiltration - Dropbox Download | train | 20 | 257 | 257.19 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 254 | 254 | 254.5 | 255 | 257 | 7715.96 | 8192 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 1024 | 1024 | 1024 | 32768 | 65535 | 2.2% |
| Infiltration - NMAP Portscan | validation | 84 | 128 | 446.72 | 1024 | 1024 | 1024 | 8192 | 8192 | 0.0% |
| SSH-BruteForce | train | 1,319 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| SSH-BruteForce | validation | 262 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Web Attack | train | 60 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Web Attack | validation | 34 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |

### DDoS-HOIC: distribution of Fwd Packet Length Max (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 46 | 194 | 661 | 2460.3 | 35040 | 7.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 46 | 201 | 661 | 1945.23 | 35040 | 7.1% |
| Botnet Ares | train | 2,001 | 285 | 326 | 326 | 326 | 326 | 365 | 64240 | 0.0% |
| Botnet Ares | validation | 409 | 285 | 326 | 326 | 326 | 326 | 326 | 64240 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 73 | 247 | 273 | 309 | 316 | 365 | 365 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 247 | 247 | 274 | 309 | 316 | 365 | 365 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 259 | 266.15 | 349 | 400.5 | 478.25 | 661.35 | 691 | 0.0% |
| DoS GoldenEye | validation | 47 | 246 | 278.2 | 379.5 | 424 | 473.5 | 543.4 | 548 | 0.0% |
| DoS Hulk | train | 25,245 | 280 | 288 | 323 | 348 | 366 | 415 | 422 | 0.0% |
| DoS Hulk | validation | 2,654 | 283 | 289 | 322 | 348 | 365 | 415 | 422 | 0.0% |
| DoS Slowloris | train | 119 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| DoS Slowloris | validation | 22 | 8 | 8 | 8 | 119 | 230 | 230 | 230 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 160 | 160 | 160 | 160 | 479.5 | 988.2 | 1049 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 160 | 160 | 160 | 176 | 912 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 194 | 197 | 561.25 | 18936 | 23040 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 323 | 323.12 | 325 | 325 | 325 | 478.22 | 488 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 300 | 464 | 88.4% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 361.38 | 456 | 90.5% |
| SSH-BruteForce | train | 1,319 | 640 | 640 | 640 | 640 | 640 | 640 | 640 | 0.0% |
| SSH-BruteForce | validation | 262 | 640 | 640 | 640 | 640 | 640 | 640 | 640 | 0.0% |
| Web Attack | train | 60 | 504 | 506.95 | 631.25 | 646 | 680 | 694.82 | 696 | 0.0% |
| Web Attack | validation | 34 | 630 | 631.32 | 646 | 646 | 680 | 680 | 680 | 0.0% |

### DDoS-HOIC: distribution of Packet Length Std (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 49.4975 | 157.037 | 327.254 | 712.492 | 6874.51 | 7.8% |
| BENIGN | validation | 6,178 | 0 | 0 | 53.2393 | 187.071 | 325.569 | 703.924 | 5888.87 | 7.5% |
| Botnet Ares | train | 2,001 | 92.4472 | 104.566 | 104.566 | 104.566 | 104.566 | 116.263 | 22377.3 | 0.0% |
| Botnet Ares | validation | 409 | 92.4472 | 104.566 | 104.566 | 104.566 | 104.566 | 104.566 | 11306.8 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 294.004 | 297.307 | 298.669 | 300.916 | 301.401 | 305.223 | 305.223 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 265.431 | 290.195 | 298.669 | 300.916 | 301.401 | 305.223 | 305.223 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 290.116 | 320.568 | 320.568 | 320.568 | 320.568 | 320.568 | 339.887 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 304.206 | 320.568 | 320.568 | 320.568 | 320.568 | 320.568 | 320.568 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 190.993 | 218.063 | 261.766 | 316.096 | 332.149 | 365.643 | 390.246 | 0.0% |
| DoS GoldenEye | validation | 47 | 228.583 | 229.194 | 249.89 | 318.221 | 327.227 | 364.005 | 368.242 | 0.0% |
| DoS Hulk | train | 25,245 | 250.136 | 277.723 | 296.191 | 302.268 | 304.548 | 309.774 | 310.584 | 0.0% |
| DoS Hulk | validation | 2,654 | 258.167 | 278.66 | 296.483 | 302.268 | 304.632 | 309.721 | 310.584 | 0.0% |
| DoS Slowloris | train | 119 | 4.6188 | 4.6188 | 4.6188 | 113.296 | 115.375 | 120.799 | 120.799 | 0.0% |
| DoS Slowloris | validation | 22 | 4.6188 | 4.6188 | 4.87832 | 59.4765 | 115.375 | 116.397 | 116.669 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 75.7258 | 76.1419 | 77.9157 | 77.9157 | 96.733 | 239.38 | 240.427 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 77.9157 | 77.9157 | 77.9157 | 79.7762 | 239.613 | 647.792 | 689.723 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 22.6601 | 22.6746 | 335.875 | 439.949 | 468.292 | 2631.61 | 3082.61 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 62.3966 | 62.4114 | 62.6444 | 62.6444 | 217.164 | 484.762 | 491.983 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 561.3 | 783.218 | 89.6% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 550.473 | 623.146 | 90.5% |
| SSH-BruteForce | train | 1,319 | 194.013 | 197.1 | 202.018 | 202.033 | 203.741 | 205.495 | 211.008 | 0.0% |
| SSH-BruteForce | validation | 262 | 197.117 | 198.692 | 202.018 | 202.026 | 203.737 | 205.495 | 207.287 | 0.0% |
| Web Attack | train | 60 | 183.434 | 183.571 | 356.674 | 579.497 | 794.104 | 1199.99 | 1263.29 | 0.0% |
| Web Attack | validation | 34 | 235.325 | 275.349 | 356.663 | 356.746 | 794.069 | 1036.63 | 1155.99 | 0.0% |

### DDoS-HOIC: distribution of Packet Length Variance (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 2450 | 24660.5 | 107095 | 507645 | 4.72589e+07 | 7.8% |
| BENIGN | validation | 6,178 | 0 | 0 | 2834.46 | 34995.5 | 105995 | 495510 | 3.46788e+07 | 7.5% |
| Botnet Ares | train | 2,001 | 8546.49 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 13517.2 | 5.00741e+08 | 0.0% |
| Botnet Ares | validation | 409 | 8546.49 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 10934.1 | 1.27845e+08 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 86438.6 | 88391.3 | 89203.1 | 90550.3 | 90842.3 | 93161.1 | 93161.1 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 70453.7 | 84213.7 | 89203.1 | 90550.3 | 90842.3 | 93161.1 | 93161.1 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 84167.3 | 102764 | 102764 | 102764 | 102764 | 102764 | 115523 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 92541.2 | 102764 | 102764 | 102764 | 102764 | 102764 | 102764 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 36478.5 | 47551.5 | 68521.6 | 99916.9 | 110323 | 133695 | 152292 | 0.0% |
| DoS GoldenEye | validation | 47 | 52250.1 | 52530.1 | 62452.1 | 101264 | 107078 | 132520 | 135602 | 0.0% |
| DoS Hulk | train | 25,245 | 62568.1 | 77130.3 | 87729.4 | 91365.8 | 92749.7 | 95960.1 | 96462.7 | 0.0% |
| DoS Hulk | validation | 2,654 | 66650 | 77651.5 | 87902.3 | 91365.8 | 92800.5 | 95927.3 | 96462.7 | 0.0% |
| DoS Slowloris | train | 119 | 21.3333 | 21.3333 | 21.3333 | 12836 | 13311.4 | 14592.4 | 14592.4 | 0.0% |
| DoS Slowloris | validation | 22 | 21.3333 | 21.3333 | 24 | 6434.01 | 13311.4 | 13548.6 | 13611.7 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 5734.4 | 5798.33 | 6070.86 | 6070.86 | 10204.6 | 57307.4 | 57805.3 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 6070.86 | 6070.86 | 6070.86 | 6367.15 | 58293.6 | 427130 | 475718 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 513.478 | 514.137 | 113950 | 193555 | 219297 | 7.79249e+06 | 9.50247e+06 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 3893.33 | 3895.19 | 3924.32 | 3924.32 | 71023.3 | 235811 | 242047 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 315059 | 613431 | 89.6% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 304102 | 388311 | 90.5% |
| SSH-BruteForce | train | 1,319 | 37641 | 38848.4 | 40811.3 | 40817.2 | 41510.4 | 42228.1 | 44524.3 | 0.0% |
| SSH-BruteForce | validation | 262 | 38855.2 | 39478.4 | 40811.3 | 40814.4 | 41508.8 | 42228.1 | 42967.9 | 0.0% |
| Web Attack | train | 60 | 33647.9 | 33698.4 | 127216 | 335817 | 630601 | 1.44277e+06 | 1.5959e+06 | 0.0% |
| Web Attack | validation | 34 | 55377.8 | 79069.7 | 127208 | 127267 | 630546 | 1.10353e+06 | 1.3363e+06 | 0.0% |

### DDoS-HOIC: distribution of Packet Length Mean (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 53.9006 | 107.712 | 170.562 | 762.81 | 3014.97 | 7.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 54.5 | 116 | 170.562 | 665.675 | 2309.32 | 6.9% |
| Botnet Ares | train | 2,001 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 49.4 | 14186.4 | 0.0% |
| Botnet Ares | validation | 409 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 3632.4 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 100.8 | 118.2 | 120.8 | 124.4 | 125.1 | 130 | 130 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 107.727 | 118.2 | 120.9 | 124.4 | 125.1 | 130 | 167.308 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 123 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 98.4 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 76.7692 | 94.75 | 127.195 | 137.7 | 154.781 | 287.492 | 343.688 | 0.0% |
| DoS GoldenEye | validation | 47 | 103.5 | 103.96 | 122.3 | 138.6 | 147.4 | 189.271 | 189.714 | 0.0% |
| DoS Hulk | train | 25,245 | 84.2667 | 108.657 | 124.1 | 127.9 | 130.5 | 165.917 | 227.933 | 0.0% |
| DoS Hulk | validation | 2,654 | 90 | 108.682 | 124.1 | 127.9 | 130.4 | 164.667 | 191.308 | 0.0% |
| DoS Slowloris | train | 119 | 4 | 4 | 4 | 140 | 140.556 | 148.824 | 148.824 | 0.0% |
| DoS Slowloris | validation | 22 | 4 | 4 | 4 | 68.5789 | 140.556 | 148.824 | 148.824 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 33 | 38.3027 | 72 | 72 | 85.7143 | 137.992 | 138.438 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 72 | 72 | 72 | 79.1598 | 133.228 | 716.848 | 813.133 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 18.6429 | 18.6685 | 165.716 | 194.9 | 242.579 | 974.134 | 1009.75 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 43.3125 | 43.3462 | 43.8734 | 43.8734 | 104.288 | 310.681 | 320 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 300 | 389.6 | 88.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 219.497 | 221.111 | 90.5% |
| SSH-BruteForce | train | 1,319 | 90.3726 | 93.7347 | 99.5 | 100.196 | 102.067 | 106.205 | 112.415 | 0.0% |
| SSH-BruteForce | validation | 262 | 94.0612 | 95.3542 | 99.5 | 99.8478 | 101.711 | 104.892 | 106.814 | 0.0% |
| Web Attack | train | 60 | 81.5455 | 81.5991 | 259.043 | 490.319 | 792 | 798.223 | 803.315 | 0.0% |
| Web Attack | validation | 34 | 105.273 | 198.298 | 490.309 | 490.348 | 791.996 | 794.659 | 794.684 | 0.0% |

### DDoS-HOIC: distribution of FIN Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 2 | 2 | 11 | 58.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 0 | 2 | 2 | 10 | 59.9% |
| Botnet Ares | train | 2,001 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| Botnet Ares | validation | 409 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 20.9% |
| DoS GoldenEye | validation | 47 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 17.0% |
| DoS Hulk | train | 25,245 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Hulk | validation | 2,654 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0.81 | 1 | 95.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 0 | 2 | 2 | 3 | 3 | 35.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 4 | 8 | 89.9% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 90.5% |
| SSH-BruteForce | train | 1,319 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| SSH-BruteForce | validation | 262 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| Web Attack | train | 60 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| Web Attack | validation | 34 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |

### DDoS-HOIC: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 163.75 | 706 | 1731 | 60996.5 | 3.73262e+07 | 11.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 170 | 835 | 1640 | 38807.1 | 1.04069e+06 | 11.6% |
| Botnet Ares | train | 2,001 | 129 | 129 | 129 | 129 | 129 | 129 | 140 | 0.0% |
| Botnet Ares | validation | 409 | 129 | 129 | 129 | 129 | 129 | 129 | 129 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 256 | 256 | 256 | 300.24 | 301 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 256 | 256 | 256 | 83632.5 | 102976 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 3383 | 4099 | 4790 | 240527 | 261081 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1607 | 1607.06 | 1608 | 1608 | 2702 | 9967.98 | 10362 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 3746 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1892.41 | 1953 | 91.7% |
| SSH-BruteForce | train | 1,319 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| SSH-BruteForce | validation | 262 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| Web Attack | train | 60 | 388 | 388 | 2157.5 | 72488 | 189906 | 192199 | 195331 | 0.0% |
| Web Attack | validation | 34 | 528 | 1677.72 | 72485.2 | 72495.5 | 189908 | 190019 | 190022 | 0.0% |

### DDoS-HOIC: distribution of ECE Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 1 | 2 | 4 | 61.1% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 0 | 1 | 2 | 4 | 58.2% |
| Botnet Ares | train | 2,001 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 409 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | validation | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | train | 25,245 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | validation | 2,654 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 90.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 20.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0.94 | 1 | 85.7% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 2 | 5 | 88.1% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 90.5% |
| SSH-BruteForce | train | 1,319 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 60 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

### DDoS-HOIC: distribution of Bwd Packet Length Std (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 218.24 | 430.099 | 697.086 | 5936.52 | 32.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 218.24 | 430.099 | 696.628 | 763.684 | 30.5% |
| Botnet Ares | train | 2,001 | 23.4613 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 53.6144 | 0.0% |
| Botnet Ares | validation | 409 | 15.8156 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 431.114 | 482 | 482 | 482 | 482 | 482 | 482 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 431.114 | 482 | 482 | 482 | 482 | 482 | 482 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 296.055 | 296.055 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS GoldenEye | validation | 47 | 331 | 331 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS Hulk | train | 25,245 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Hulk | validation | 2,654 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 42.5437 | 73.9008 | 73.9008 | 73.9008 | 73.9008 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 51.2899 | 73.9008 | 73.9008 | 557.923 | 671.146 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 23.7543 | 24.287 | 458.481 | 570.149 | 606.418 | 694.418 | 710.95 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 57.223 | 57.228 | 57.3071 | 57.3071 | 285.073 | 633.572 | 641.287 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 837.631 | 1025.88 | 92.8% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 850.456 | 940 | 91.7% |
| SSH-BruteForce | train | 1,319 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| SSH-BruteForce | validation | 262 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 263.575 | 0.0% |
| Web Attack | train | 60 | 173.519 | 173.519 | 365.334 | 372.699 | 590.238 | 1881.05 | 2006 | 0.0% |
| Web Attack | validation | 34 | 236.129 | 278.73 | 365.299 | 372.635 | 372.724 | 1325.18 | 1794.22 | 0.0% |

### DDoS-HOIC: distribution of Dst Port (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 53 | 80 | 443 | 3389 | 3389 | 62688 | 0.4% |
| BENIGN | validation | 6,178 | 0 | 53 | 80 | 443 | 3389 | 3389 | 54481 | 0.4% |
| Botnet Ares | train | 2,001 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| Botnet Ares | validation | 409 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 8080 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | train | 316 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS GoldenEye | validation | 47 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | train | 25,245 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Hulk | validation | 2,654 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | train | 119 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| DoS Slowloris | validation | 22 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 31337 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 443 | 443 | 443 | 443 | 443 | 443 | 443 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 19.21 | 687.25 | 3006 | 8087.5 | 59330.6 | 62380 | 0.3% |
| Infiltration - NMAP Portscan | validation | 84 | 22 | 22 | 1132.5 | 2637.5 | 6945.25 | 51603.1 | 54045 | 0.0% |
| SSH-BruteForce | train | 1,319 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| SSH-BruteForce | validation | 262 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 0.0% |
| Web Attack | train | 60 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |
| Web Attack | validation | 34 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 0.0% |

### DDoS-HOIC: distribution of Bwd Packet Length Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 116 | 488 | 1173 | 1884 | 14592 | 11.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 122 | 706 | 1173 | 1884 | 1884 | 11.6% |
| Botnet Ares | train | 2,001 | 112 | 112 | 112 | 112 | 112 | 112 | 123 | 0.0% |
| Botnet Ares | validation | 409 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 128 | 128 | 128 | 267 | 267 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 128 | 128 | 128 | 1213 | 1460 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 1460 | 1460 | 1460 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 256 | 256 | 256 | 256 | 858.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1878.34 | 1880 | 91.7% |
| SSH-BruteForce | train | 1,319 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 262 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 60 | 388 | 388 | 1068 | 1870 | 1935 | 4012 | 4012 | 0.0% |
| Web Attack | validation | 34 | 528 | 706.2 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### DDoS-HOIC: distribution of CWR Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 1 | 2 | 6 | 61.1% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 0 | 1 | 2 | 6 | 58.2% |
| Botnet Ares | train | 2,001 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 409 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | validation | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | train | 25,245 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | validation | 2,654 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 90.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 20.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0.94 | 1 | 85.7% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 88.1% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 90.5% |
| SSH-BruteForce | train | 1,319 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 60 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

### DDoS-HOIC: distribution of RST Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 1 | 2 | 5 | 50.5% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 1 | 1 | 2 | 3 | 49.9% |
| Botnet Ares | train | 2,001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Botnet Ares | validation | 409 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DDoS-HOIC** | train | 15,153 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DDoS-HOIC** | validation | 2,863 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0.1% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 9.5% |
| DoS GoldenEye | validation | 47 | 0 | 0.46 | 1 | 1 | 1 | 1 | 1 | 2.1% |
| DoS Hulk | train | 25,245 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 99.5% |
| DoS Hulk | validation | 2,654 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 99.7% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 46.2% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0.5 | 1 | 1 | 1 | 50.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0.81 | 1 | 95.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 60.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0.94 | 1 | 85.7% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 1 | 1 | 1 | 1 | 5 | 12.9% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 8.3% |
| SSH-BruteForce | train | 1,319 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

### DDoS-HOIC: distribution of Fwd Seg Size Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 20 | 20 | 20 | 28 | 44 | 1.1% |
| BENIGN | validation | 6,178 | 0 | 8 | 20 | 20 | 20 | 32 | 44 | 0.8% |
| Botnet Ares | train | 2,001 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Botnet Ares | validation | 409 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| **DDoS-HOIC** | train | 15,153 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| **DDoS-HOIC** | validation | 2,863 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DoS GoldenEye | train | 316 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | validation | 47 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | train | 25,245 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | validation | 2,654 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | train | 119 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | validation | 22 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 20 | 20 | 20 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 90.0% |
| Infiltration - Dropbox Download | train | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 8 | 24 | 24 | 24 | 40 | 40 | 0.3% |
| Infiltration - NMAP Portscan | validation | 84 | 20 | 20 | 24 | 24 | 24 | 36.68 | 40 | 0.0% |
| SSH-BruteForce | train | 1,319 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| SSH-BruteForce | validation | 262 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Web Attack | train | 60 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Web Attack | validation | 34 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |

### DDoS-HOIC: distribution of Fwd RST Flags (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 1 | 1 | 3 | 70.1% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 67.3% |
| Botnet Ares | train | 2,001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Botnet Ares | validation | 409 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DDoS-HOIC** | train | 15,153 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DDoS-HOIC** | validation | 2,863 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0.1% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 14.9% |
| DoS GoldenEye | validation | 47 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 6.4% |
| DoS Hulk | train | 25,245 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 99.7% |
| DoS Hulk | validation | 2,654 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 99.8% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 60.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0.94 | 1 | 85.7% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | train | 1,319 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

## DDoS-LOIC-HTTP

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 776
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Total Length of Fwd Packet | forward | 1.0000 | 1.0000 | 1.0000 |
| Total Length of Bwd Packet | backward | 1.0000 | 1.0000 | 1.0000 |
| Fwd Packet Length Max | forward | 1.0000 | 1.0000 | 1.0000 |
| Fwd Packet Length Mean | forward | 1.0000 | 1.0000 | 1.0000 |
| Fwd Packet Length Std | forward | 1.0000 | 1.0000 | 1.0000 |
| Bwd Packet Length Max | backward | 1.0000 | 1.0000 | 1.0000 |
| Bwd Packet Length Mean | backward | 1.0000 | 1.0000 | 1.0000 |
| Bwd Packet Length Std | backward | 1.0000 | 1.0000 | 1.0000 |

### Top features

- **single feature:** Total Length of Fwd Packet, Total Length of Bwd Packet, Fwd Packet Length Max, Fwd Packet Length Mean, Fwd Packet Length Std
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1

### DDoS-LOIC-HTTP: distribution of Total Length of Fwd Packet (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 77 | 445 | 1144 | 8261.52 | 156038 | 7.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 77 | 455 | 1144 | 6776.82 | 395509 | 7.1% |
| Botnet Ares | train | 2,001 | 285 | 326 | 326 | 326 | 326 | 365 | 488282 | 0.0% |
| Botnet Ares | validation | 409 | 285 | 326 | 326 | 326 | 326 | 326 | 235977 | 0.0% |
| DDoS-HOIC | train | 15,153 | 73 | 247 | 273 | 309 | 316 | 365 | 365 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 247 | 247 | 274 | 309 | 316 | 365 | 1240 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 4,051 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 776 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 62240 | 938181 | 3.64547e+06 | 3.9345e+06 | 4.33622e+06 | 5.28527e+06 | 5.42458e+06 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 2.6193e+06 | 2.74387e+06 | 3.74244e+06 | 4.07011e+06 | 4.54295e+06 | 5.22936e+06 | 5.23686e+06 | 0.0% |
| DoS GoldenEye | train | 316 | 259 | 266.15 | 350 | 404.5 | 500 | 3741.6 | 4527 | 0.0% |
| DoS GoldenEye | validation | 47 | 246 | 278.2 | 379.5 | 431 | 484.5 | 1329.34 | 1684 | 0.0% |
| DoS Hulk | train | 25,245 | 280 | 289 | 326 | 351 | 373 | 1077 | 2484 | 0.0% |
| DoS Hulk | validation | 2,654 | 283 | 289 | 325 | 351 | 372 | 1049.82 | 1676 | 0.0% |
| DoS Slowloris | train | 119 | 8 | 8 | 16 | 2530 | 2530 | 2530 | 2530 | 0.0% |
| DoS Slowloris | validation | 22 | 8 | 8 | 16 | 1273 | 2530 | 2530 | 2530 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 320 | 320 | 320 | 320 | 2694.5 | 6981.85 | 7378 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 320 | 320 | 320 | 592 | 4998.25 | 32056.8 | 37696 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 123 | 123 | 510 | 515 | 1719 | 650737 | 794112 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 981 | 1033.62 | 1858 | 1858 | 1858 | 3004.8 | 3078 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1200 | 1500 | 88.4% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 690.26 | 755 | 90.5% |
| SSH-BruteForce | train | 1,319 | 1912 | 1912 | 1912 | 1928 | 1944 | 2008 | 2008 | 0.0% |
| SSH-BruteForce | validation | 262 | 1912 | 1912 | 1912 | 1928 | 1928 | 1976 | 1976 | 0.0% |
| Web Attack | train | 60 | 504 | 506.95 | 685.5 | 54995 | 56083 | 56330 | 56330 | 0.0% |
| Web Attack | validation | 34 | 630 | 631.32 | 54995 | 54995 | 56083 | 56330 | 56330 | 0.0% |

### DDoS-LOIC-HTTP: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 163.75 | 706 | 1731 | 60996.5 | 3.73262e+07 | 11.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 170 | 835 | 1640 | 38807.1 | 1.04069e+06 | 11.6% |
| Botnet Ares | train | 2,001 | 129 | 129 | 129 | 129 | 129 | 129 | 140 | 0.0% |
| Botnet Ares | validation | 409 | 129 | 129 | 129 | 129 | 129 | 129 | 129 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 256 | 256 | 256 | 300.24 | 301 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 256 | 256 | 256 | 83632.5 | 102976 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 3383 | 4099 | 4790 | 240527 | 261081 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1607 | 1607.06 | 1608 | 1608 | 2702 | 9967.98 | 10362 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 3746 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1892.41 | 1953 | 91.7% |
| SSH-BruteForce | train | 1,319 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| SSH-BruteForce | validation | 262 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| Web Attack | train | 60 | 388 | 388 | 2157.5 | 72488 | 189906 | 192199 | 195331 | 0.0% |
| Web Attack | validation | 34 | 528 | 1677.72 | 72485.2 | 72495.5 | 189908 | 190019 | 190022 | 0.0% |

### DDoS-LOIC-HTTP: distribution of Fwd Packet Length Max (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 46 | 194 | 661 | 2460.3 | 35040 | 7.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 46 | 201 | 661 | 1945.23 | 35040 | 7.1% |
| Botnet Ares | train | 2,001 | 285 | 326 | 326 | 326 | 326 | 365 | 64240 | 0.0% |
| Botnet Ares | validation | 409 | 285 | 326 | 326 | 326 | 326 | 326 | 64240 | 0.0% |
| DDoS-HOIC | train | 15,153 | 73 | 247 | 273 | 309 | 316 | 365 | 365 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 247 | 247 | 274 | 309 | 316 | 365 | 365 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 4,051 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 776 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 259 | 266.15 | 349 | 400.5 | 478.25 | 661.35 | 691 | 0.0% |
| DoS GoldenEye | validation | 47 | 246 | 278.2 | 379.5 | 424 | 473.5 | 543.4 | 548 | 0.0% |
| DoS Hulk | train | 25,245 | 280 | 288 | 323 | 348 | 366 | 415 | 422 | 0.0% |
| DoS Hulk | validation | 2,654 | 283 | 289 | 322 | 348 | 365 | 415 | 422 | 0.0% |
| DoS Slowloris | train | 119 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| DoS Slowloris | validation | 22 | 8 | 8 | 8 | 119 | 230 | 230 | 230 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 160 | 160 | 160 | 160 | 479.5 | 988.2 | 1049 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 160 | 160 | 160 | 176 | 912 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 194 | 197 | 561.25 | 18936 | 23040 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 323 | 323.12 | 325 | 325 | 325 | 478.22 | 488 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 300 | 464 | 88.4% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 361.38 | 456 | 90.5% |
| SSH-BruteForce | train | 1,319 | 640 | 640 | 640 | 640 | 640 | 640 | 640 | 0.0% |
| SSH-BruteForce | validation | 262 | 640 | 640 | 640 | 640 | 640 | 640 | 640 | 0.0% |
| Web Attack | train | 60 | 504 | 506.95 | 631.25 | 646 | 680 | 694.82 | 696 | 0.0% |
| Web Attack | validation | 34 | 630 | 631.32 | 646 | 646 | 680 | 680 | 680 | 0.0% |

### DDoS-LOIC-HTTP: distribution of Fwd Packet Length Mean (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 32.2 | 52 | 110.692 | 415.201 | 5823.07 | 7.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 32.2 | 54.0179 | 114.8 | 329.636 | 5493.18 | 7.1% |
| Botnet Ares | train | 2,001 | 57 | 65.2 | 65.2 | 65.2 | 65.2 | 73 | 28628.6 | 0.0% |
| Botnet Ares | validation | 409 | 57 | 65.2 | 65.2 | 65.2 | 65.2 | 65.2 | 16855.5 | 0.0% |
| DDoS-HOIC | train | 15,153 | 14.6 | 49.4 | 54.6 | 61.8 | 63.2 | 73 | 73 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 41.6667 | 49.4 | 54.8 | 61.8 | 63.2 | 73 | 155 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 4,051 | 3.33333 | 4 | 4 | 4 | 4 | 4 | 5 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 776 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 37.3333 | 44.4333 | 61 | 72.2667 | 88.8333 | 291.4 | 348.231 | 0.0% |
| DoS GoldenEye | validation | 47 | 49.2 | 50.7947 | 64.75 | 73.1667 | 81.3333 | 160.933 | 168.4 | 0.0% |
| DoS Hulk | train | 25,245 | 35.8889 | 48.8333 | 61.6 | 68.6 | 73.8 | 150.469 | 248.4 | 0.0% |
| DoS Hulk | validation | 2,654 | 36.1111 | 48.5883 | 61.6667 | 68.6 | 73.8 | 148.714 | 194 | 0.0% |
| DoS Slowloris | train | 119 | 8 | 8 | 8 | 168.667 | 168.667 | 180.714 | 180.714 | 0.0% |
| DoS Slowloris | validation | 22 | 8 | 8 | 8 | 83.0625 | 168.667 | 180.714 | 180.714 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 61.1714 | 64.7489 | 80 | 80 | 129.047 | 275.984 | 276.875 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 80 | 80 | 80 | 107.333 | 242.363 | 578.626 | 589 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 20.5 | 20.5 | 44.1736 | 51 | 71.9351 | 1554.98 | 1829.75 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 35.7308 | 35.7308 | 35.7308 | 35.7308 | 50.5654 | 135.439 | 139.909 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 300 | 300 | 88.4% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 98.6086 | 107.857 | 90.5% |
| SSH-BruteForce | train | 1,319 | 70.8148 | 72 | 81 | 83.8261 | 84.5217 | 91.2727 | 99.6 | 0.0% |
| SSH-BruteForce | validation | 262 | 70.8148 | 73.9138 | 80.3333 | 83.1304 | 83.8261 | 90.2977 | 96.4 | 0.0% |
| Web Attack | train | 60 | 84 | 84.4917 | 114.25 | 273.447 | 354.806 | 354.806 | 354.806 | 0.0% |
| Web Attack | validation | 34 | 90.5714 | 95.3329 | 273.447 | 314.793 | 354.806 | 354.806 | 354.806 | 0.0% |

### DDoS-LOIC-HTTP: distribution of Fwd Packet Length Std (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 72.0014 | 196.152 | 824.043 | 9917.68 | 27.0% |
| BENIGN | validation | 6,178 | 0 | 0 | 0.397346 | 78.2567 | 197.772 | 719.333 | 9248.53 | 25.0% |
| Botnet Ares | train | 2,001 | 127.456 | 145.792 | 145.792 | 145.792 | 145.792 | 163.233 | 24738.9 | 0.0% |
| Botnet Ares | validation | 409 | 127.456 | 145.792 | 145.792 | 145.792 | 145.792 | 145.792 | 19733.2 | 0.0% |
| DDoS-HOIC | train | 15,153 | 32.6466 | 110.462 | 122.089 | 138.189 | 141.32 | 163.233 | 163.233 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 102.062 | 110.462 | 122.537 | 138.189 | 141.32 | 163.233 | 179.6 | 0.0% |
| **DDoS-LOIC-HTTP** | train | 4,051 | 8.16497 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 10 | 0.0% |
| **DDoS-LOIC-HTTP** | validation | 776 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 8.94427 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 105.736 | 110.35 | 146.063 | 169.015 | 203.978 | 291.965 | 304.984 | 0.0% |
| DoS GoldenEye | validation | 47 | 110.015 | 118.751 | 157.176 | 175.955 | 199.225 | 239.066 | 240.601 | 0.0% |
| DoS Hulk | train | 25,245 | 105.83 | 121.25 | 142.479 | 153.91 | 164.575 | 198.308 | 221.827 | 0.0% |
| DoS Hulk | validation | 2,654 | 108.333 | 120.65 | 142.526 | 153.841 | 164.127 | 195.404 | 223.965 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 97.9375 | 105.28 | 120.656 | 132.791 | 41.2% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 48.9688 | 105.28 | 109.091 | 110.104 | 50.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 17.5514 | 92.376 | 92.376 | 123.69 | 279.153 | 280.32 | 5.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 90.4086 | 90.7824 | 92.376 | 92.376 | 294.582 | 641.472 | 667.542 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 23.1111 | 23.1119 | 78.7043 | 80.3465 | 120.878 | 3838.75 | 4619.81 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 64.2639 | 64.2639 | 64.2639 | 64.2639 | 82.7844 | 166.524 | 170.687 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 84 | 187.534 | 90.3% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 155.087 | 183.129 | 90.5% |
| SSH-BruteForce | train | 1,319 | 128.436 | 128.748 | 134.08 | 135.847 | 135.953 | 139.679 | 141.89 | 0.0% |
| SSH-BruteForce | validation | 262 | 128.436 | 130.272 | 133.959 | 135.737 | 135.847 | 138.675 | 141.748 | 0.0% |
| Web Attack | train | 60 | 205.757 | 206.961 | 265.361 | 272.703 | 291.473 | 292.709 | 292.709 | 0.0% |
| Web Attack | validation | 34 | 239.629 | 245.427 | 272.703 | 272.703 | 291.539 | 292.709 | 292.709 | 0.0% |

## DDoS-LOIC-UDP

- Near-perfect in: logistic_regression, random_forest_balanced, random_forest_unweighted
- Validation rows: 20
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Total Fwd Packet | forward | 1.0000 | 1.0000 | 1.0000 |
| Total Length of Fwd Packet | forward | 1.0000 | 1.0000 | 1.0000 |
| Packet Length Mean | not direction-specific | 1.0000 | 1.0000 | 1.0000 |
| Average Packet Size | not direction-specific | 1.0000 | 1.0000 | 1.0000 |
| Fwd Bytes/Bulk Avg | forward | 1.0000 | 1.0000 | 1.0000 |
| Fwd Packet/Bulk Avg | forward | 1.0000 | 1.0000 | 1.0000 |
| Fwd Act Data Pkts | forward | 1.0000 | 1.0000 | 1.0000 |
| Packet Length Max | not direction-specific | 0.8384 | 1.0000 | 0.9121 |

### Top features

- **single feature:** Total Fwd Packet, Total Length of Fwd Packet, Packet Length Mean, Average Packet Size, Fwd Bytes/Bulk Avg
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1
- **logistic_regression coefficient:** Fwd Header Length, Fwd Act Data Pkts, Total Length of Fwd Packet, Total Fwd Packet, Fwd Packet/Bulk Avg

### DDoS-LOIC-UDP: distribution of Total Fwd Packet (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 1 | 3 | 8 | 11 | 46 | 12506 | 0.2% |
| BENIGN | validation | 6,178 | 0 | 1 | 3.25 | 8 | 10 | 38 | 459 | 0.1% |
| Botnet Ares | train | 2,001 | 5 | 5 | 5 | 5 | 5 | 5 | 21 | 0.0% |
| Botnet Ares | validation | 409 | 5 | 5 | 5 | 5 | 5 | 5 | 14 | 0.0% |
| DDoS-HOIC | train | 15,153 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 5 | 5 | 5 | 5 | 5 | 6 | 8 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 4 | 5 | 5 | 5 | 5 | 5 | 6 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 0.0% |
| **DDoS-LOIC-UDP** | train | 36 | 1945 | 29318.2 | 113921 | 122953 | 135507 | 165165 | 169518 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 20 | 81853 | 85745.9 | 116951 | 127191 | 141967 | 163418 | 163652 | 0.0% |
| DoS GoldenEye | train | 316 | 5 | 5 | 5 | 6 | 6 | 13 | 16 | 0.0% |
| DoS GoldenEye | validation | 47 | 5 | 5 | 6 | 6 | 6 | 8.16 | 10 | 0.0% |
| DoS Hulk | train | 25,245 | 5 | 5 | 5 | 5 | 6 | 7 | 11 | 0.0% |
| DoS Hulk | validation | 2,654 | 5 | 5 | 5 | 5 | 6 | 7 | 9 | 0.0% |
| DoS Slowloris | train | 119 | 1 | 1 | 2 | 14 | 15 | 15 | 16 | 0.0% |
| DoS Slowloris | validation | 22 | 1 | 1 | 2 | 8 | 15 | 15.79 | 16 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 2 | 2.19 | 4 | 4 | 16 | 36.62 | 37 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 3 | 3.19 | 4 | 5.5 | 13.5 | 56.4 | 64 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 6 | 6 | 10 | 11 | 24 | 371.11 | 434 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 15 | 15.42 | 37 | 52 | 52 | 52 | 52 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 1 | 1 | 1 | 1 | 1 | 8 | 20 | 0.0% |
| Infiltration - NMAP Portscan | validation | 84 | 1 | 1 | 1 | 1 | 1 | 7.17 | 8 | 0.0% |
| SSH-BruteForce | train | 1,319 | 20 | 21 | 23 | 23 | 24 | 27 | 27 | 0.0% |
| SSH-BruteForce | validation | 262 | 20 | 21.61 | 23 | 23 | 24 | 26 | 27 | 0.0% |
| Web Attack | train | 60 | 6 | 6 | 6 | 155 | 205 | 206 | 206 | 0.0% |
| Web Attack | validation | 34 | 6 | 6.33 | 155 | 155 | 206 | 206 | 206 | 0.0% |

### DDoS-LOIC-UDP: distribution of Total Length of Fwd Packet (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 77 | 445 | 1144 | 8261.52 | 156038 | 7.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 77 | 455 | 1144 | 6776.82 | 395509 | 7.1% |
| Botnet Ares | train | 2,001 | 285 | 326 | 326 | 326 | 326 | 365 | 488282 | 0.0% |
| Botnet Ares | validation | 409 | 285 | 326 | 326 | 326 | 326 | 326 | 235977 | 0.0% |
| DDoS-HOIC | train | 15,153 | 73 | 247 | 273 | 309 | 316 | 365 | 365 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 247 | 247 | 274 | 309 | 316 | 365 | 1240 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| **DDoS-LOIC-UDP** | train | 36 | 62240 | 938181 | 3.64547e+06 | 3.9345e+06 | 4.33622e+06 | 5.28527e+06 | 5.42458e+06 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 20 | 2.6193e+06 | 2.74387e+06 | 3.74244e+06 | 4.07011e+06 | 4.54295e+06 | 5.22936e+06 | 5.23686e+06 | 0.0% |
| DoS GoldenEye | train | 316 | 259 | 266.15 | 350 | 404.5 | 500 | 3741.6 | 4527 | 0.0% |
| DoS GoldenEye | validation | 47 | 246 | 278.2 | 379.5 | 431 | 484.5 | 1329.34 | 1684 | 0.0% |
| DoS Hulk | train | 25,245 | 280 | 289 | 326 | 351 | 373 | 1077 | 2484 | 0.0% |
| DoS Hulk | validation | 2,654 | 283 | 289 | 325 | 351 | 372 | 1049.82 | 1676 | 0.0% |
| DoS Slowloris | train | 119 | 8 | 8 | 16 | 2530 | 2530 | 2530 | 2530 | 0.0% |
| DoS Slowloris | validation | 22 | 8 | 8 | 16 | 1273 | 2530 | 2530 | 2530 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 320 | 320 | 320 | 320 | 2694.5 | 6981.85 | 7378 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 320 | 320 | 320 | 592 | 4998.25 | 32056.8 | 37696 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 123 | 123 | 510 | 515 | 1719 | 650737 | 794112 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 981 | 1033.62 | 1858 | 1858 | 1858 | 3004.8 | 3078 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1200 | 1500 | 88.4% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 690.26 | 755 | 90.5% |
| SSH-BruteForce | train | 1,319 | 1912 | 1912 | 1912 | 1928 | 1944 | 2008 | 2008 | 0.0% |
| SSH-BruteForce | validation | 262 | 1912 | 1912 | 1912 | 1928 | 1928 | 1976 | 1976 | 0.0% |
| Web Attack | train | 60 | 504 | 506.95 | 685.5 | 54995 | 56083 | 56330 | 56330 | 0.0% |
| Web Attack | validation | 34 | 630 | 631.32 | 54995 | 54995 | 56083 | 56330 | 56330 | 0.0% |

### DDoS-LOIC-UDP: distribution of Packet Length Mean (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 53.9006 | 107.712 | 170.562 | 762.81 | 3014.97 | 7.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 54.5 | 116 | 170.562 | 665.675 | 2309.32 | 6.9% |
| Botnet Ares | train | 2,001 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 49.4 | 14186.4 | 0.0% |
| Botnet Ares | validation | 409 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 3632.4 | 0.0% |
| DDoS-HOIC | train | 15,153 | 100.8 | 118.2 | 120.8 | 124.4 | 125.1 | 130 | 130 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 107.727 | 118.2 | 120.9 | 124.4 | 125.1 | 130 | 167.308 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 123 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 98.4 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 0.0% |
| **DDoS-LOIC-UDP** | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 76.7692 | 94.75 | 127.195 | 137.7 | 154.781 | 287.492 | 343.688 | 0.0% |
| DoS GoldenEye | validation | 47 | 103.5 | 103.96 | 122.3 | 138.6 | 147.4 | 189.271 | 189.714 | 0.0% |
| DoS Hulk | train | 25,245 | 84.2667 | 108.657 | 124.1 | 127.9 | 130.5 | 165.917 | 227.933 | 0.0% |
| DoS Hulk | validation | 2,654 | 90 | 108.682 | 124.1 | 127.9 | 130.4 | 164.667 | 191.308 | 0.0% |
| DoS Slowloris | train | 119 | 4 | 4 | 4 | 140 | 140.556 | 148.824 | 148.824 | 0.0% |
| DoS Slowloris | validation | 22 | 4 | 4 | 4 | 68.5789 | 140.556 | 148.824 | 148.824 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 33 | 38.3027 | 72 | 72 | 85.7143 | 137.992 | 138.438 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 72 | 72 | 72 | 79.1598 | 133.228 | 716.848 | 813.133 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 18.6429 | 18.6685 | 165.716 | 194.9 | 242.579 | 974.134 | 1009.75 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 43.3125 | 43.3462 | 43.8734 | 43.8734 | 104.288 | 310.681 | 320 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 300 | 389.6 | 88.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 219.497 | 221.111 | 90.5% |
| SSH-BruteForce | train | 1,319 | 90.3726 | 93.7347 | 99.5 | 100.196 | 102.067 | 106.205 | 112.415 | 0.0% |
| SSH-BruteForce | validation | 262 | 94.0612 | 95.3542 | 99.5 | 99.8478 | 101.711 | 104.892 | 106.814 | 0.0% |
| Web Attack | train | 60 | 81.5455 | 81.5991 | 259.043 | 490.319 | 792 | 798.223 | 803.315 | 0.0% |
| Web Attack | validation | 34 | 105.273 | 198.298 | 490.309 | 490.348 | 791.996 | 794.659 | 794.684 | 0.0% |

### DDoS-LOIC-UDP: distribution of Average Packet Size (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 53.9006 | 107.712 | 170.562 | 762.81 | 3014.97 | 7.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 54.5 | 116 | 170.562 | 665.675 | 2309.32 | 6.9% |
| Botnet Ares | train | 2,001 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 49.4 | 14186.4 | 0.0% |
| Botnet Ares | validation | 409 | 41.4 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 3632.4 | 0.0% |
| DDoS-HOIC | train | 15,153 | 100.8 | 118.2 | 120.8 | 124.4 | 125.1 | 130 | 130 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 107.727 | 118.2 | 120.9 | 124.4 | 125.1 | 130 | 167.308 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 89.4545 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 123 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 98.4 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 109.333 | 0.0% |
| **DDoS-LOIC-UDP** | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 76.7692 | 94.75 | 127.195 | 137.7 | 154.781 | 287.492 | 343.688 | 0.0% |
| DoS GoldenEye | validation | 47 | 103.5 | 103.96 | 122.3 | 138.6 | 147.4 | 189.271 | 189.714 | 0.0% |
| DoS Hulk | train | 25,245 | 84.2667 | 108.657 | 124.1 | 127.9 | 130.5 | 165.917 | 227.933 | 0.0% |
| DoS Hulk | validation | 2,654 | 90 | 108.682 | 124.1 | 127.9 | 130.4 | 164.667 | 191.308 | 0.0% |
| DoS Slowloris | train | 119 | 4 | 4 | 4 | 140 | 140.556 | 148.824 | 148.824 | 0.0% |
| DoS Slowloris | validation | 22 | 4 | 4 | 4 | 68.5789 | 140.556 | 148.824 | 148.824 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 33 | 38.3027 | 72 | 72 | 85.7143 | 137.992 | 138.438 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 72 | 72 | 72 | 79.1598 | 133.228 | 716.848 | 813.133 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 18.6429 | 18.6685 | 165.716 | 194.9 | 242.579 | 974.134 | 1009.75 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 43.3125 | 43.3462 | 43.8734 | 43.8734 | 104.288 | 310.681 | 320 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 300 | 389.6 | 88.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 219.497 | 221.111 | 90.5% |
| SSH-BruteForce | train | 1,319 | 90.3726 | 93.7347 | 99.5 | 100.196 | 102.067 | 106.205 | 112.415 | 0.0% |
| SSH-BruteForce | validation | 262 | 94.0612 | 95.3542 | 99.5 | 99.8478 | 101.711 | 104.892 | 106.814 | 0.0% |
| Web Attack | train | 60 | 81.5455 | 81.5991 | 259.043 | 490.319 | 792 | 798.223 | 803.315 | 0.0% |
| Web Attack | validation | 34 | 105.273 | 198.298 | 490.309 | 490.348 | 791.996 | 794.659 | 794.684 | 0.0% |

### DDoS-LOIC-UDP: distribution of Fwd Bytes/Bulk Avg (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 0 | 0 | 93998 | 99.1% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 0 | 0 | 0 | 40732 | 99.0% |
| Botnet Ares | train | 2,001 | 0 | 0 | 0 | 0 | 0 | 0 | 488282 | 99.4% |
| Botnet Ares | validation | 409 | 0 | 0 | 0 | 0 | 0 | 0 | 235977 | 99.8% |
| DDoS-HOIC | train | 15,153 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | validation | 2,863 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | validation | 776 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DDoS-LOIC-UDP** | train | 36 | 62240 | 685514 | 3.51123e+06 | 3.86174e+06 | 4.29887e+06 | 5.16679e+06 | 5.42458e+06 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 20 | 2.6193e+06 | 2.74387e+06 | 3.74244e+06 | 4.07011e+06 | 4.54295e+06 | 5.22936e+06 | 5.23686e+06 | 0.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 0 | 0 | 0 | 2511.25 | 2920 | 95.9% |
| DoS GoldenEye | validation | 47 | 0 | 0 | 0 | 0 | 0 | 909.36 | 1684 | 97.9% |
| DoS Hulk | train | 25,245 | 0 | 0 | 0 | 0 | 0 | 0 | 2080 | 99.5% |
| DoS Hulk | validation | 2,654 | 0 | 0 | 0 | 0 | 0 | 0 | 1676 | 99.7% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 1150 | 1150 | 1150 | 1150 | 45.4% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 575 | 1150 | 1150 | 1150 | 50.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 497.75 | 2207.78 | 2215 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 1812.25 | 27603.2 | 33440 | 60.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 0 | 0 | 0 | 22797.6 | 23554 | 85.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 1373.34 | 1461 | 85.7% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1200 | 1200 | 98.8% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | train | 1,319 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

### DDoS-LOIC-UDP: distribution of Fwd Header Length (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | -32344 | 8 | 72 | 168 | 232 | 892 | 30292 | 0.5% |
| BENIGN | validation | 6,178 | 0 | 8 | 80 | 172 | 212 | 772 | 9192 | 0.5% |
| Botnet Ares | train | 2,001 | 112 | 112 | 112 | 112 | 112 | 112 | 432 | 0.0% |
| Botnet Ares | validation | 409 | 112 | 112 | 112 | 112 | 112 | 112 | 292 | 0.0% |
| DDoS-HOIC | train | 15,153 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 112 | 112 | 112 | 112 | 112 | 132 | 172 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 92 | 112 | 112 | 112 | 112 | 112 | 132 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| **DDoS-LOIC-UDP** | train | 36 | -32712 | -30824.8 | -18614 | -496 | 16060 | 31521.6 | 31656 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 20 | -30112 | -29446.2 | -12400 | 1780 | 17022 | 32453 | 32488 | 0.0% |
| DoS GoldenEye | train | 316 | 168 | 168 | 168 | 200 | 200 | 430.8 | 528 | 0.0% |
| DoS GoldenEye | validation | 47 | 168 | 168 | 200 | 200 | 200 | 277.12 | 336 | 0.0% |
| DoS Hulk | train | 25,245 | 168 | 168 | 168 | 168 | 200 | 252 | 376 | 0.0% |
| DoS Hulk | validation | 2,654 | 168 | 168 | 168 | 168 | 200 | 240 | 320 | 0.0% |
| DoS Slowloris | train | 119 | 32 | 32 | 64 | 456 | 496 | 496 | 536 | 0.0% |
| DoS Slowloris | validation | 22 | 32 | 32 | 64 | 260 | 496 | 527.6 | 536 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 40 | 43.8 | 80 | 80 | 320 | 744.4 | 752 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 60 | 63.8 | 80 | 110 | 270 | 1128 | 1280 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 120 | 120 | 212 | 232 | 492 | 7434.2 | 8692 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 312 | 319.68 | 740 | 1040 | 1040 | 1040 | 1040 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 24 | 24 | 24 | 24 | 320 | 800 | 0.3% |
| Infiltration - NMAP Portscan | validation | 84 | 24 | 24 | 24 | 24 | 24 | 203.8 | 320 | 0.0% |
| SSH-BruteForce | train | 1,319 | 648 | 680 | 744 | 744 | 776 | 872 | 884 | 0.0% |
| SSH-BruteForce | validation | 262 | 648 | 704.2 | 744 | 744 | 776 | 840 | 872 | 0.0% |
| Web Attack | train | 60 | 132 | 132 | 132 | 3112 | 4112 | 4132 | 4132 | 0.0% |
| Web Attack | validation | 34 | 132 | 138.6 | 3112 | 3112 | 4132 | 4132 | 4132 | 0.0% |

### DDoS-LOIC-UDP: distribution of Fwd Act Data Pkts (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 1 | 4 | 5 | 19 | 135 | 17.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 1 | 4 | 5 | 17 | 193 | 15.9% |
| Botnet Ares | train | 2,001 | 1 | 1 | 1 | 1 | 1 | 1 | 17 | 0.0% |
| Botnet Ares | validation | 409 | 1 | 1 | 1 | 1 | 1 | 1 | 10 | 0.0% |
| DDoS-HOIC | train | 15,153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| **DDoS-LOIC-UDP** | train | 36 | 1944 | 29317.2 | 113920 | 122952 | 135506 | 165164 | 169517 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 20 | 81852 | 85744.9 | 116950 | 127190 | 141966 | 163417 | 163651 | 0.0% |
| DoS GoldenEye | train | 316 | 1 | 1 | 1 | 1 | 1 | 8 | 10 | 0.0% |
| DoS GoldenEye | validation | 47 | 1 | 1 | 1 | 1 | 1 | 3.08 | 4 | 0.0% |
| DoS Hulk | train | 25,245 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 0.0% |
| DoS Hulk | validation | 2,654 | 1 | 1 | 1 | 1 | 1 | 3 | 4 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 1 | 11 | 11 | 11 | 11 | 10.1% |
| DoS Slowloris | validation | 22 | 0 | 0 | 1 | 6 | 11 | 11 | 11 | 22.7% |
| Infiltration - Communication Victim Attacker | train | 20 | 2 | 2 | 2 | 2 | 15 | 32.62 | 33 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 2 | 2 | 2 | 3.5 | 12.25 | 38.2 | 42 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 2 | 2 | 4 | 4 | 8.5 | 192.31 | 221 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 7 | 7.3 | 18.5 | 25 | 25 | 25 | 25 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 3 | 5 | 88.9% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 3 | 3 | 90.5% |
| SSH-BruteForce | train | 1,319 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| SSH-BruteForce | validation | 262 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| Web Attack | train | 60 | 1 | 1 | 1 | 101 | 101 | 101 | 101 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |

### DDoS-LOIC-UDP: distribution of Fwd Packet/Bulk Avg (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 0 | 0 | 57 | 99.1% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 99.0% |
| Botnet Ares | train | 2,001 | 0 | 0 | 0 | 0 | 0 | 0 | 17 | 99.4% |
| Botnet Ares | validation | 409 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 99.8% |
| DDoS-HOIC | train | 15,153 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | validation | 2,863 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | validation | 776 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DDoS-LOIC-UDP** | train | 36 | 1945 | 21422.2 | 109726 | 120680 | 134340 | 161462 | 169518 | 0.0% |
| **DDoS-LOIC-UDP** | validation | 20 | 81853 | 85745.9 | 116951 | 127191 | 141967 | 163418 | 163652 | 0.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 0 | 0 | 0 | 5 | 5 | 95.9% |
| DoS GoldenEye | validation | 47 | 0 | 0 | 0 | 0 | 0 | 2.16 | 4 | 97.9% |
| DoS Hulk | train | 25,245 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 99.5% |
| DoS Hulk | validation | 2,654 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 99.7% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 5 | 5 | 5 | 5 | 45.4% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 2.5 | 5 | 5 | 5 | 50.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 5 | 8 | 8 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 4 | 19.96 | 23 | 60.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 0 | 0 | 0 | 28.06 | 33 | 85.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 5.64 | 6 | 85.7% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 4 | 4 | 98.8% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | train | 1,319 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

## DoS GoldenEye

- Near-perfect in: logistic_regression, random_forest_balanced, random_forest_unweighted
- Validation rows: 47
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Bwd Packet Length Max | backward | 1.0000 | 1.0000 | 1.0000 |
| Packet Length Max | not direction-specific | 1.0000 | 1.0000 | 1.0000 |
| Total Length of Bwd Packet | backward | 0.7012 | 1.0000 | 0.8243 |
| Bwd Packet Length Std | backward | 1.0000 | 0.5957 | 0.7467 |
| Bwd Packet Length Mean | backward | 0.6488 | 0.7872 | 0.7113 |
| Bwd Segment Size Avg | backward | 0.6488 | 0.7872 | 0.7113 |
| Active Min | not direction-specific | 0.1388 | 0.7660 | 0.2350 |
| Idle Min | not direction-specific | 0.1360 | 0.8085 | 0.2328 |

### Top features

- **single feature:** Bwd Packet Length Max, Packet Length Max, Total Length of Bwd Packet, Bwd Packet Length Std, Bwd Packet Length Mean
- **random_forest_balanced permutation:** Fwd Seg Size Min
- **random_forest_unweighted permutation:** no feature lowered F1
- **logistic_regression coefficient:** Fwd Seg Size Min, FIN Flag Count, Fwd RST Flags, Down/Up Ratio, CWR Flag Count

### DoS GoldenEye: distribution of Bwd Packet Length Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 116 | 488 | 1173 | 1884 | 14592 | 11.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 122 | 706 | 1173 | 1884 | 1884 | 11.6% |
| Botnet Ares | train | 2,001 | 112 | 112 | 112 | 112 | 112 | 112 | 123 | 0.0% |
| Botnet Ares | validation | 409 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| **DoS GoldenEye** | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 128 | 128 | 128 | 267 | 267 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 128 | 128 | 128 | 1213 | 1460 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 1460 | 1460 | 1460 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 256 | 256 | 256 | 256 | 858.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1878.34 | 1880 | 91.7% |
| SSH-BruteForce | train | 1,319 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 262 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 60 | 388 | 388 | 1068 | 1870 | 1935 | 4012 | 4012 | 0.0% |
| Web Attack | validation | 34 | 528 | 706.2 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### DoS GoldenEye: distribution of Packet Length Max (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 119 | 637 | 1173 | 2469 | 35040 | 7.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 126 | 788 | 1173 | 1945.23 | 35040 | 6.9% |
| Botnet Ares | train | 2,001 | 285 | 326 | 326 | 326 | 326 | 365 | 64240 | 0.0% |
| Botnet Ares | validation | 409 | 285 | 326 | 326 | 326 | 326 | 326 | 64240 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DoS GoldenEye** | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| **DoS GoldenEye** | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| DoS Slowloris | validation | 22 | 8 | 8 | 8 | 119 | 230 | 230 | 230 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 160 | 160 | 160 | 160 | 479.5 | 988.2 | 1049 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 160 | 160 | 160 | 176 | 912 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 1460 | 1460 | 1460 | 18939.8 | 23040 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 325 | 325 | 325 | 325 | 892.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 88.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1878.34 | 1880 | 90.5% |
| SSH-BruteForce | train | 1,319 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 262 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 60 | 509 | 509.59 | 1068 | 1870 | 1935 | 4012 | 4012 | 0.0% |
| Web Attack | validation | 34 | 630 | 774.54 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### DoS GoldenEye: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 163.75 | 706 | 1731 | 60996.5 | 3.73262e+07 | 11.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 170 | 835 | 1640 | 38807.1 | 1.04069e+06 | 11.6% |
| Botnet Ares | train | 2,001 | 129 | 129 | 129 | 129 | 129 | 129 | 140 | 0.0% |
| Botnet Ares | validation | 409 | 129 | 129 | 129 | 129 | 129 | 129 | 129 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| **DoS GoldenEye** | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 256 | 256 | 256 | 300.24 | 301 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 256 | 256 | 256 | 83632.5 | 102976 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 3383 | 4099 | 4790 | 240527 | 261081 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1607 | 1607.06 | 1608 | 1608 | 2702 | 9967.98 | 10362 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 3746 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1892.41 | 1953 | 91.7% |
| SSH-BruteForce | train | 1,319 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| SSH-BruteForce | validation | 262 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| Web Attack | train | 60 | 388 | 388 | 2157.5 | 72488 | 189906 | 192199 | 195331 | 0.0% |
| Web Attack | validation | 34 | 528 | 1677.72 | 72485.2 | 72495.5 | 189908 | 190019 | 190022 | 0.0% |

### DoS GoldenEye: distribution of Bwd Packet Length Std (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 218.24 | 430.099 | 697.086 | 5936.52 | 32.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 218.24 | 430.099 | 696.628 | 763.684 | 30.5% |
| Botnet Ares | train | 2,001 | 23.4613 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 53.6144 | 0.0% |
| Botnet Ares | validation | 409 | 15.8156 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 48.7463 | 0.0% |
| DDoS-HOIC | train | 15,153 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 418.145 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 431.114 | 482 | 482 | 482 | 482 | 482 | 482 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 431.114 | 482 | 482 | 482 | 482 | 482 | 482 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 316 | 296.055 | 296.055 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| **DoS GoldenEye** | validation | 47 | 331 | 331 | 382.206 | 486 | 486 | 561.184 | 561.184 | 0.0% |
| DoS Hulk | train | 25,245 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Hulk | validation | 2,654 | 353.397 | 418.145 | 418.145 | 418.145 | 418.145 | 467.5 | 467.5 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 42.5437 | 73.9008 | 73.9008 | 73.9008 | 73.9008 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 51.2899 | 73.9008 | 73.9008 | 557.923 | 671.146 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 23.7543 | 24.287 | 458.481 | 570.149 | 606.418 | 694.418 | 710.95 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 57.223 | 57.228 | 57.3071 | 57.3071 | 285.073 | 633.572 | 641.287 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 837.631 | 1025.88 | 92.8% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 850.456 | 940 | 91.7% |
| SSH-BruteForce | train | 1,319 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 268.771 | 0.0% |
| SSH-BruteForce | validation | 262 | 249.496 | 253.954 | 253.954 | 253.954 | 263.575 | 263.575 | 263.575 | 0.0% |
| Web Attack | train | 60 | 173.519 | 173.519 | 365.334 | 372.699 | 590.238 | 1881.05 | 2006 | 0.0% |
| Web Attack | validation | 34 | 236.129 | 278.73 | 365.299 | 372.635 | 372.724 | 1325.18 | 1794.22 | 0.0% |

### DoS GoldenEye: distribution of Bwd Packet Length Mean (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 52 | 143.727 | 225.857 | 1054.7 | 4358.02 | 11.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 52.5333 | 150.273 | 225.857 | 970.392 | 1404.6 | 11.6% |
| Botnet Ares | train | 2,001 | 5.6087 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 28 | 0.0% |
| Botnet Ares | validation | 409 | 2.52941 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 25.8 | 0.0% |
| DDoS-HOIC | train | 15,153 | 187 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 187 | 187 | 187 | 187 | 187 | 187 | 187 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 192.8 | 241 | 241 | 241 | 241 | 241 | 241 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 192.8 | 241 | 241 | 241 | 241 | 241 | 241 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 316 | 132.4 | 132.4 | 194.4 | 243 | 243 | 324 | 324 | 0.0% |
| **DoS GoldenEye** | validation | 47 | 165.5 | 165.5 | 194.4 | 243 | 243 | 324 | 324 | 0.0% |
| DoS Hulk | train | 25,245 | 133.571 | 187 | 187 | 187 | 187 | 233.75 | 233.75 | 0.0% |
| DoS Hulk | validation | 2,654 | 133.571 | 187 | 187 | 187 | 187 | 233.75 | 233.75 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 7.64471 | 64 | 64 | 64 | 64 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 22.7879 | 64 | 64 | 780.097 | 944.734 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 15.3333 | 15.3333 | 225.321 | 368.752 | 434.337 | 1135.6 | 1243.1 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 57.3929 | 57.5226 | 59.5556 | 59.5556 | 165.332 | 503.278 | 518.1 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 375.706 | 749.2 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 404.098 | 470 | 91.7% |
| SSH-BruteForce | train | 1,319 | 111.042 | 115.87 | 115.87 | 115.87 | 126.905 | 126.905 | 133.25 | 0.0% |
| SSH-BruteForce | validation | 262 | 111.042 | 115.87 | 115.87 | 115.87 | 126.905 | 126.905 | 126.905 | 0.0% |
| Web Attack | train | 60 | 77.6 | 77.6 | 473.875 | 690.367 | 1808.51 | 1809.67 | 1809.73 | 0.0% |
| Web Attack | validation | 34 | 105.6 | 298.54 | 690.345 | 690.471 | 1808.65 | 1809.7 | 1809.73 | 0.0% |

### DoS GoldenEye: distribution of Fwd Seg Size Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 20 | 20 | 20 | 28 | 44 | 1.1% |
| BENIGN | validation | 6,178 | 0 | 8 | 20 | 20 | 20 | 32 | 44 | 0.8% |
| Botnet Ares | train | 2,001 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Botnet Ares | validation | 409 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | train | 15,153 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| **DoS GoldenEye** | train | 316 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DoS GoldenEye** | validation | 47 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | train | 25,245 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | validation | 2,654 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | train | 119 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | validation | 22 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 20 | 20 | 20 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 90.0% |
| Infiltration - Dropbox Download | train | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 8 | 24 | 24 | 24 | 40 | 40 | 0.3% |
| Infiltration - NMAP Portscan | validation | 84 | 20 | 20 | 24 | 24 | 24 | 36.68 | 40 | 0.0% |
| SSH-BruteForce | train | 1,319 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| SSH-BruteForce | validation | 262 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Web Attack | train | 60 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Web Attack | validation | 34 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |

### DoS GoldenEye: distribution of FIN Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 2 | 2 | 11 | 58.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 0 | 2 | 2 | 10 | 59.9% |
| Botnet Ares | train | 2,001 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| Botnet Ares | validation | 409 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-HOIC | train | 15,153 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 316 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 20.9% |
| **DoS GoldenEye** | validation | 47 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 17.0% |
| DoS Hulk | train | 25,245 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Hulk | validation | 2,654 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0.81 | 1 | 95.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 0 | 2 | 2 | 3 | 3 | 35.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 4 | 8 | 89.9% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 90.5% |
| SSH-BruteForce | train | 1,319 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| SSH-BruteForce | validation | 262 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 0.0% |
| Web Attack | train | 60 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| Web Attack | validation | 34 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |

### DoS GoldenEye: distribution of Fwd RST Flags (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 1 | 1 | 3 | 70.1% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 67.3% |
| Botnet Ares | train | 2,001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Botnet Ares | validation | 409 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | train | 15,153 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | validation | 2,863 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0.1% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 316 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 14.9% |
| **DoS GoldenEye** | validation | 47 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 6.4% |
| DoS Hulk | train | 25,245 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 99.7% |
| DoS Hulk | validation | 2,654 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 99.8% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 60.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0.94 | 1 | 85.7% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | train | 1,319 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

### DoS GoldenEye: distribution of Down/Up Ratio (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0.8 | 1 | 1 | 2 | 17.5116 | 1.4% |
| BENIGN | validation | 6,178 | 0 | 0 | 0.8125 | 0.9375 | 1 | 1.73813 | 7.96429 | 1.3% |
| Botnet Ares | train | 2,001 | 0.888889 | 1 | 1 | 1 | 1 | 1 | 1.16667 | 0.0% |
| Botnet Ares | validation | 409 | 1 | 1 | 1 | 1 | 1 | 1 | 3.64286 | 0.0% |
| DDoS-HOIC | train | 15,153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 0.625 | 0.833333 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 316 | 0.230769 | 0.271667 | 0.666667 | 0.666667 | 0.666667 | 0.833333 | 0.833333 | 0.0% |
| **DoS GoldenEye** | validation | 47 | 0.4 | 0.446 | 0.666667 | 0.666667 | 0.666667 | 0.833333 | 0.833333 | 0.0% |
| DoS Hulk | train | 25,245 | 0.363636 | 0.625 | 0.833333 | 1 | 1 | 1 | 1.16667 | 0.0% |
| DoS Hulk | validation | 2,654 | 0.555556 | 0.625 | 0.833333 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | train | 119 | 0.1875 | 0.2 | 0.2 | 0.214286 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | validation | 22 | 0.1875 | 0.190125 | 0.2 | 0.607143 | 1 | 1 | 1 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 1 | 1 | 1 | 1 | 1.08938 | 1.87333 | 2 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0.8 | 0.819 | 1 | 1 | 1.01389 | 1.63286 | 1.70312 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 0.5 | 0.5 | 0.816761 | 0.904545 | 1 | 1.80026 | 1.89231 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 0.519231 | 0.519231 | 0.519231 | 0.519231 | 0.723776 | 0.931879 | 0.933333 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 1 | 1 | 1 | 4 | 6 | 7.3% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0.498 | 1 | 1 | 1 | 3.17 | 4 | 1.2% |
| SSH-BruteForce | train | 1,319 | 0.740741 | 0.777778 | 0.913043 | 1 | 1 | 1.09524 | 1.15 | 0.0% |
| SSH-BruteForce | validation | 262 | 0.777778 | 0.807692 | 0.913043 | 1 | 1 | 1.06487 | 1.15 | 0.0% |
| Web Attack | train | 60 | 0.509709 | 0.509709 | 0.512195 | 0.674326 | 0.677419 | 0.901667 | 1 | 0.0% |
| Web Attack | validation | 34 | 0.509709 | 0.509709 | 0.509709 | 0.677419 | 0.677419 | 0.794048 | 0.833333 | 0.0% |

### DoS GoldenEye: distribution of CWR Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 1 | 2 | 6 | 61.1% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 0 | 1 | 2 | 6 | 58.2% |
| Botnet Ares | train | 2,001 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 409 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | train | 15,153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | train | 316 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS GoldenEye** | validation | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | train | 25,245 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | validation | 2,654 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 90.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 20.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0.94 | 1 | 85.7% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 88.1% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 90.5% |
| SSH-BruteForce | train | 1,319 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 60 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

## DoS Hulk

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 2,654
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| FWD Init Win Bytes | forward | 0.8806 | 1.0000 | 0.9365 |
| Bwd Header Length | backward | 0.8364 | 0.9959 | 0.9092 |
| Fwd Seg Size Min | forward | 0.6792 | 0.9977 | 0.8082 |
| Total Length of Bwd Packet | backward | 0.4811 | 1.0000 | 0.6496 |
| Bwd Packet Length Max | backward | 0.4811 | 1.0000 | 0.6496 |
| Packet Length Max | not direction-specific | 0.4811 | 1.0000 | 0.6496 |
| Bwd Packet Length Std | backward | 0.4716 | 0.9695 | 0.6346 |
| Bwd Packet Length Mean | backward | 0.4631 | 0.9695 | 0.6268 |

### Top features

- **single feature:** FWD Init Win Bytes, Bwd Header Length, Fwd Seg Size Min, Total Length of Bwd Packet, Bwd Packet Length Max
- **random_forest_balanced permutation:** Fwd Seg Size Min
- **random_forest_unweighted permutation:** Fwd Seg Size Min, Bwd Header Length, Fwd Header Length, FWD Init Win Bytes, CWR Flag Count

### DoS Hulk: distribution of FWD Init Win Bytes (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 256 | 8192 | 8192 | 63825 | 65535 | 20.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 257 | 8192 | 8192 | 65535 | 65535 | 19.0% |
| Botnet Ares | train | 2,001 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Botnet Ares | validation | 409 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-HOIC | train | 15,153 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS GoldenEye | validation | 47 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| **DoS Hulk** | train | 25,245 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| **DoS Hulk** | validation | 2,654 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | train | 119 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | validation | 22 | 211 | 211 | 211 | 13547 | 26883 | 26883 | 26883 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 255 | 8192 | 8192 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 2053 | 2053 | 90.0% |
| Infiltration - Dropbox Download | train | 20 | 257 | 257.19 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 254 | 254 | 254.5 | 255 | 257 | 7715.96 | 8192 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 1024 | 1024 | 1024 | 32768 | 65535 | 2.2% |
| Infiltration - NMAP Portscan | validation | 84 | 128 | 446.72 | 1024 | 1024 | 1024 | 8192 | 8192 | 0.0% |
| SSH-BruteForce | train | 1,319 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| SSH-BruteForce | validation | 262 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Web Attack | train | 60 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Web Attack | validation | 34 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |

### DoS Hulk: distribution of Bwd Header Length (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | -25584 | 0 | 40 | 152 | 212 | 1500.52 | 27660 | 1.3% |
| BENIGN | validation | 6,178 | 0 | 0 | 52 | 152 | 212 | 1225.8 | 15252 | 1.3% |
| Botnet Ares | train | 2,001 | 112 | 112 | 112 | 112 | 112 | 112 | 472 | 0.0% |
| Botnet Ares | validation | 409 | 112 | 112 | 112 | 112 | 112 | 112 | 1032 | 0.0% |
| DDoS-HOIC | train | 15,153 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 92 | 92 | 92 | 92 | 92 | 92 | 112 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 92 | 92 | 92 | 92 | 92 | 92 | 112 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 104 | 104 | 136 | 136 | 136 | 156 | 176 | 0.0% |
| DoS GoldenEye | validation | 47 | 104 | 104 | 136 | 136 | 136 | 156 | 156 | 0.0% |
| **DoS Hulk** | train | 25,245 | 136 | 136 | 168 | 168 | 168 | 168 | 220 | 0.0% |
| **DoS Hulk** | validation | 2,654 | 136 | 136 | 168 | 168 | 168 | 168 | 220 | 0.0% |
| DoS Slowloris | train | 119 | 32 | 32 | 64 | 100 | 100 | 136 | 136 | 0.0% |
| DoS Slowloris | validation | 22 | 32 | 32 | 64 | 82 | 100 | 100 | 100 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 80 | 80 | 80 | 80 | 320 | 808.2 | 812 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 80 | 80 | 80 | 110 | 240 | 1864.6 | 2180 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 60 | 60 | 192 | 212 | 479 | 10377.6 | 12232 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 292 | 298.48 | 470 | 540 | 540 | 558.8 | 560 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 20 | 20 | 20 | 240 | 368 | 7.6% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 16.6 | 20 | 20 | 20 | 201.24 | 344 | 1.2% |
| SSH-BruteForce | train | 1,319 | 648 | 680 | 680 | 744 | 744 | 744 | 776 | 0.0% |
| SSH-BruteForce | validation | 262 | 680 | 680 | 680 | 744 | 744 | 744 | 776 | 0.0% |
| Web Attack | train | 60 | 92 | 92 | 112 | 2112 | 2112 | 2153 | 2212 | 0.0% |
| Web Attack | validation | 34 | 112 | 112 | 2112 | 2112 | 2112 | 2112 | 2112 | 0.0% |

### DoS Hulk: distribution of Fwd Seg Size Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 20 | 20 | 20 | 28 | 44 | 1.1% |
| BENIGN | validation | 6,178 | 0 | 8 | 20 | 20 | 20 | 32 | 44 | 0.8% |
| Botnet Ares | train | 2,001 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Botnet Ares | validation | 409 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | train | 15,153 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DoS GoldenEye | train | 316 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | validation | 47 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DoS Hulk** | train | 25,245 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **DoS Hulk** | validation | 2,654 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | train | 119 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | validation | 22 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 20 | 20 | 20 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 90.0% |
| Infiltration - Dropbox Download | train | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 8 | 24 | 24 | 24 | 40 | 40 | 0.3% |
| Infiltration - NMAP Portscan | validation | 84 | 20 | 20 | 24 | 24 | 24 | 36.68 | 40 | 0.0% |
| SSH-BruteForce | train | 1,319 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| SSH-BruteForce | validation | 262 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Web Attack | train | 60 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Web Attack | validation | 34 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |

### DoS Hulk: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 163.75 | 706 | 1731 | 60996.5 | 3.73262e+07 | 11.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 170 | 835 | 1640 | 38807.1 | 1.04069e+06 | 11.6% |
| Botnet Ares | train | 2,001 | 129 | 129 | 129 | 129 | 129 | 129 | 140 | 0.0% |
| Botnet Ares | validation | 409 | 129 | 129 | 129 | 129 | 129 | 129 | 129 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| **DoS Hulk** | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DoS Hulk** | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 256 | 256 | 256 | 300.24 | 301 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 256 | 256 | 256 | 83632.5 | 102976 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 3383 | 4099 | 4790 | 240527 | 261081 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1607 | 1607.06 | 1608 | 1608 | 2702 | 9967.98 | 10362 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 3746 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1892.41 | 1953 | 91.7% |
| SSH-BruteForce | train | 1,319 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| SSH-BruteForce | validation | 262 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| Web Attack | train | 60 | 388 | 388 | 2157.5 | 72488 | 189906 | 192199 | 195331 | 0.0% |
| Web Attack | validation | 34 | 528 | 1677.72 | 72485.2 | 72495.5 | 189908 | 190019 | 190022 | 0.0% |

### DoS Hulk: distribution of Bwd Packet Length Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 116 | 488 | 1173 | 1884 | 14592 | 11.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 122 | 706 | 1173 | 1884 | 1884 | 11.6% |
| Botnet Ares | train | 2,001 | 112 | 112 | 112 | 112 | 112 | 112 | 123 | 0.0% |
| Botnet Ares | validation | 409 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| **DoS Hulk** | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| **DoS Hulk** | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 128 | 128 | 128 | 267 | 267 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 128 | 128 | 128 | 1213 | 1460 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 1460 | 1460 | 1460 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 256 | 256 | 256 | 256 | 858.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1878.34 | 1880 | 91.7% |
| SSH-BruteForce | train | 1,319 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| SSH-BruteForce | validation | 262 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 60 | 388 | 388 | 1068 | 1870 | 1935 | 4012 | 4012 | 0.0% |
| Web Attack | validation | 34 | 528 | 706.2 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### DoS Hulk: distribution of Fwd Header Length (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | -32344 | 8 | 72 | 168 | 232 | 892 | 30292 | 0.5% |
| BENIGN | validation | 6,178 | 0 | 8 | 80 | 172 | 212 | 772 | 9192 | 0.5% |
| Botnet Ares | train | 2,001 | 112 | 112 | 112 | 112 | 112 | 112 | 432 | 0.0% |
| Botnet Ares | validation | 409 | 112 | 112 | 112 | 112 | 112 | 112 | 292 | 0.0% |
| DDoS-HOIC | train | 15,153 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 112 | 112 | 112 | 112 | 112 | 132 | 172 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 92 | 112 | 112 | 112 | 112 | 112 | 132 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | -32712 | -30824.8 | -18614 | -496 | 16060 | 31521.6 | 31656 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | -30112 | -29446.2 | -12400 | 1780 | 17022 | 32453 | 32488 | 0.0% |
| DoS GoldenEye | train | 316 | 168 | 168 | 168 | 200 | 200 | 430.8 | 528 | 0.0% |
| DoS GoldenEye | validation | 47 | 168 | 168 | 200 | 200 | 200 | 277.12 | 336 | 0.0% |
| **DoS Hulk** | train | 25,245 | 168 | 168 | 168 | 168 | 200 | 252 | 376 | 0.0% |
| **DoS Hulk** | validation | 2,654 | 168 | 168 | 168 | 168 | 200 | 240 | 320 | 0.0% |
| DoS Slowloris | train | 119 | 32 | 32 | 64 | 456 | 496 | 496 | 536 | 0.0% |
| DoS Slowloris | validation | 22 | 32 | 32 | 64 | 260 | 496 | 527.6 | 536 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 40 | 43.8 | 80 | 80 | 320 | 744.4 | 752 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 60 | 63.8 | 80 | 110 | 270 | 1128 | 1280 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 120 | 120 | 212 | 232 | 492 | 7434.2 | 8692 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 312 | 319.68 | 740 | 1040 | 1040 | 1040 | 1040 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 24 | 24 | 24 | 24 | 320 | 800 | 0.3% |
| Infiltration - NMAP Portscan | validation | 84 | 24 | 24 | 24 | 24 | 24 | 203.8 | 320 | 0.0% |
| SSH-BruteForce | train | 1,319 | 648 | 680 | 744 | 744 | 776 | 872 | 884 | 0.0% |
| SSH-BruteForce | validation | 262 | 648 | 704.2 | 744 | 744 | 776 | 840 | 872 | 0.0% |
| Web Attack | train | 60 | 132 | 132 | 132 | 3112 | 4112 | 4132 | 4132 | 0.0% |
| Web Attack | validation | 34 | 132 | 138.6 | 3112 | 3112 | 4132 | 4132 | 4132 | 0.0% |

### DoS Hulk: distribution of CWR Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 1 | 2 | 6 | 61.1% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 0 | 1 | 2 | 6 | 58.2% |
| Botnet Ares | train | 2,001 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 409 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | train | 15,153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | validation | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS Hulk** | train | 25,245 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS Hulk** | validation | 2,654 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 90.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 20.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0.94 | 1 | 85.7% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 88.1% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 90.5% |
| SSH-BruteForce | train | 1,319 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 60 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |

## DoS Slowloris

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 22
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Fwd Packet Length Mean | forward | 1.0000 | 0.7727 | 0.8718 |
| Bwd IAT Min | backward | 1.0000 | 0.7727 | 0.8718 |
| Fwd Segment Size Avg | forward | 1.0000 | 0.7727 | 0.8718 |
| Bwd IAT Max | backward | 1.0000 | 0.6364 | 0.7778 |
| Fwd Packet Length Min | forward | 1.0000 | 0.5000 | 0.6667 |
| Packet Length Max | not direction-specific | 1.0000 | 0.5000 | 0.6667 |
| Fwd Bytes/Bulk Avg | forward | 1.0000 | 0.5000 | 0.6667 |
| Fwd Bulk Rate Avg | forward | 1.0000 | 0.5000 | 0.6667 |

### Top features

- **single feature:** Fwd Packet Length Mean, Bwd IAT Min, Fwd Segment Size Avg, Bwd IAT Max, Fwd Packet Length Min
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1

### DoS Slowloris: distribution of Fwd Packet Length Mean (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 32.2 | 52 | 110.692 | 415.201 | 5823.07 | 7.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 32.2 | 54.0179 | 114.8 | 329.636 | 5493.18 | 7.1% |
| Botnet Ares | train | 2,001 | 57 | 65.2 | 65.2 | 65.2 | 65.2 | 73 | 28628.6 | 0.0% |
| Botnet Ares | validation | 409 | 57 | 65.2 | 65.2 | 65.2 | 65.2 | 65.2 | 16855.5 | 0.0% |
| DDoS-HOIC | train | 15,153 | 14.6 | 49.4 | 54.6 | 61.8 | 63.2 | 73 | 73 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 41.6667 | 49.4 | 54.8 | 61.8 | 63.2 | 73 | 155 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 3.33333 | 4 | 4 | 4 | 4 | 4 | 5 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 37.3333 | 44.4333 | 61 | 72.2667 | 88.8333 | 291.4 | 348.231 | 0.0% |
| DoS GoldenEye | validation | 47 | 49.2 | 50.7947 | 64.75 | 73.1667 | 81.3333 | 160.933 | 168.4 | 0.0% |
| DoS Hulk | train | 25,245 | 35.8889 | 48.8333 | 61.6 | 68.6 | 73.8 | 150.469 | 248.4 | 0.0% |
| DoS Hulk | validation | 2,654 | 36.1111 | 48.5883 | 61.6667 | 68.6 | 73.8 | 148.714 | 194 | 0.0% |
| **DoS Slowloris** | train | 119 | 8 | 8 | 8 | 168.667 | 168.667 | 180.714 | 180.714 | 0.0% |
| **DoS Slowloris** | validation | 22 | 8 | 8 | 8 | 83.0625 | 168.667 | 180.714 | 180.714 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 61.1714 | 64.7489 | 80 | 80 | 129.047 | 275.984 | 276.875 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 80 | 80 | 80 | 107.333 | 242.363 | 578.626 | 589 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 20.5 | 20.5 | 44.1736 | 51 | 71.9351 | 1554.98 | 1829.75 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 35.7308 | 35.7308 | 35.7308 | 35.7308 | 50.5654 | 135.439 | 139.909 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 300 | 300 | 88.4% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 98.6086 | 107.857 | 90.5% |
| SSH-BruteForce | train | 1,319 | 70.8148 | 72 | 81 | 83.8261 | 84.5217 | 91.2727 | 99.6 | 0.0% |
| SSH-BruteForce | validation | 262 | 70.8148 | 73.9138 | 80.3333 | 83.1304 | 83.8261 | 90.2977 | 96.4 | 0.0% |
| Web Attack | train | 60 | 84 | 84.4917 | 114.25 | 273.447 | 354.806 | 354.806 | 354.806 | 0.0% |
| Web Attack | validation | 34 | 90.5714 | 95.3329 | 273.447 | 314.793 | 354.806 | 354.806 | 354.806 | 0.0% |

### DoS Slowloris: distribution of Bwd IAT Min (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 1 | 53 | 94948.5 | 5.38985e+07 | 1.19776e+08 | 24.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 1 | 135 | 106853 | 5.04366e+07 | 1.18776e+08 | 23.2% |
| Botnet Ares | train | 2,001 | 0 | 0 | 1 | 16 | 34 | 103 | 375 | 6.5% |
| Botnet Ares | validation | 409 | 0 | 0 | 1 | 15 | 33 | 79 | 628 | 4.4% |
| DDoS-HOIC | train | 15,153 | 12 | 18 | 23 | 26 | 28 | 72 | 1262 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 11 | 17 | 22 | 25 | 29 | 272.14 | 1541 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 13 | 16 | 22 | 25 | 32 | 84.5 | 903 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 14 | 16 | 22 | 26 | 33 | 161.5 | 683 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 216 | 251 | 343.5 | 528.5 | 1363.5 | 4.88326e+06 | 5.20199e+06 | 0.0% |
| DoS GoldenEye | validation | 47 | 251 | 251.46 | 310.5 | 506 | 2466 | 451396 | 832100 | 0.0% |
| DoS Hulk | train | 25,245 | 13 | 16 | 24 | 27 | 43 | 28229.3 | 62610 | 0.0% |
| DoS Hulk | validation | 2,654 | 13 | 16 | 24 | 27 | 42 | 28105.4 | 61695 | 0.0% |
| **DoS Slowloris** | train | 119 | 0 | 0 | 3.09966e+07 | 3.09983e+07 | 9.99994e+07 | 1.16031e+08 | 1.18088e+08 | 10.1% |
| **DoS Slowloris** | validation | 22 | 0 | 0 | 3.09964e+07 | 3.09984e+07 | 8.27548e+07 | 1.04305e+08 | 1.05168e+08 | 22.7% |
| Infiltration - Communication Victim Attacker | train | 20 | 266 | 269.23 | 325 | 51077 | 53392 | 55855.5 | 56172 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0.19 | 324.75 | 50463.5 | 51809 | 57498.7 | 58291 | 5.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 0 | 1.5 | 14 | 28.67 | 30 | 40.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 1.2 | 60.5 | 102 | 171 | 184.34 | 185 | 14.3% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 3.01099e+06 | 6.09981e+06 | 80.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 3.00703e+06 | 3.01176e+06 | 86.9% |
| SSH-BruteForce | train | 1,319 | 3 | 6 | 8 | 11 | 13 | 30.82 | 103 | 0.0% |
| SSH-BruteForce | validation | 262 | 4 | 6 | 8 | 10 | 13 | 27.78 | 32 | 0.0% |
| Web Attack | train | 60 | 3 | 9.49 | 30 | 37.5 | 487.25 | 3193.39 | 3535 | 0.0% |
| Web Attack | validation | 34 | 25 | 25 | 27 | 33 | 39.75 | 482.8 | 496 | 0.0% |

### DoS Slowloris: distribution of Fwd Segment Size Avg (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 32.2 | 52 | 110.692 | 415.201 | 5823.07 | 7.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 32.2 | 54.0179 | 114.8 | 329.636 | 5493.18 | 7.1% |
| Botnet Ares | train | 2,001 | 57 | 65.2 | 65.2 | 65.2 | 65.2 | 73 | 28628.6 | 0.0% |
| Botnet Ares | validation | 409 | 57 | 65.2 | 65.2 | 65.2 | 65.2 | 65.2 | 16855.5 | 0.0% |
| DDoS-HOIC | train | 15,153 | 14.6 | 49.4 | 54.6 | 61.8 | 63.2 | 73 | 73 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 41.6667 | 49.4 | 54.8 | 61.8 | 63.2 | 73 | 155 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 3.33333 | 4 | 4 | 4 | 4 | 4 | 5 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 37.3333 | 44.4333 | 61 | 72.2667 | 88.8333 | 291.4 | 348.231 | 0.0% |
| DoS GoldenEye | validation | 47 | 49.2 | 50.7947 | 64.75 | 73.1667 | 81.3333 | 160.933 | 168.4 | 0.0% |
| DoS Hulk | train | 25,245 | 35.8889 | 48.8333 | 61.6 | 68.6 | 73.8 | 150.469 | 248.4 | 0.0% |
| DoS Hulk | validation | 2,654 | 36.1111 | 48.5883 | 61.6667 | 68.6 | 73.8 | 148.714 | 194 | 0.0% |
| **DoS Slowloris** | train | 119 | 8 | 8 | 8 | 168.667 | 168.667 | 180.714 | 180.714 | 0.0% |
| **DoS Slowloris** | validation | 22 | 8 | 8 | 8 | 83.0625 | 168.667 | 180.714 | 180.714 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 61.1714 | 64.7489 | 80 | 80 | 129.047 | 275.984 | 276.875 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 80 | 80 | 80 | 107.333 | 242.363 | 578.626 | 589 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 20.5 | 20.5 | 44.1736 | 51 | 71.9351 | 1554.98 | 1829.75 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 35.7308 | 35.7308 | 35.7308 | 35.7308 | 50.5654 | 135.439 | 139.909 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 300 | 300 | 88.4% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 98.6086 | 107.857 | 90.5% |
| SSH-BruteForce | train | 1,319 | 70.8148 | 72 | 81 | 83.8261 | 84.5217 | 91.2727 | 99.6 | 0.0% |
| SSH-BruteForce | validation | 262 | 70.8148 | 73.9138 | 80.3333 | 83.1304 | 83.8261 | 90.2977 | 96.4 | 0.0% |
| Web Attack | train | 60 | 84 | 84.4917 | 114.25 | 273.447 | 354.806 | 354.806 | 354.806 | 0.0% |
| Web Attack | validation | 34 | 90.5714 | 95.3329 | 273.447 | 314.793 | 354.806 | 354.806 | 354.806 | 0.0% |

### DoS Slowloris: distribution of Bwd IAT Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 476 | 953117 | 1.00316e+07 | 8.8136e+07 | 1.19776e+08 | 13.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 12395 | 953146 | 1.00246e+07 | 8.78981e+07 | 1.18776e+08 | 12.9% |
| Botnet Ares | train | 2,001 | 5846 | 8060 | 9231 | 9832 | 10390 | 28526 | 114887 | 0.0% |
| Botnet Ares | validation | 409 | 6865 | 8369.28 | 9592 | 10181 | 10639 | 21287.7 | 117760 | 0.0% |
| DDoS-HOIC | train | 15,153 | 845 | 1308.52 | 3063 | 11306 | 20964 | 74681.8 | 177424 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 963 | 1355.34 | 17164.5 | 53695 | 110003 | 586068 | 2.62555e+06 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 27020 | 541229 | 1.0723e+06 | 1.32344e+06 | 1.52103e+06 | 1.89085e+06 | 1.95121e+06 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 608135 | 733316 | 1.13409e+06 | 1.2924e+06 | 1.48053e+06 | 1.77469e+06 | 1.86446e+06 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 2.024e+06 | 5.00022e+06 | 5.00364e+06 | 6.40454e+06 | 6.94886e+06 | 1.03068e+08 | 1.11421e+08 | 0.0% |
| DoS GoldenEye | validation | 47 | 5.00087e+06 | 5.00105e+06 | 5.00483e+06 | 6.73878e+06 | 6.92061e+06 | 1.03938e+08 | 1.03944e+08 | 0.0% |
| DoS Hulk | train | 25,245 | 1298 | 21586.9 | 50515 | 66891 | 94855 | 542278 | 4.03071e+06 | 0.0% |
| DoS Hulk | validation | 2,654 | 13019 | 26725.4 | 52603.2 | 68931 | 95669 | 515418 | 1.15387e+06 | 0.0% |
| **DoS Slowloris** | train | 119 | 0 | 0 | 7.5222e+07 | 7.62375e+07 | 9.99994e+07 | 1.16031e+08 | 1.18088e+08 | 10.1% |
| **DoS Slowloris** | validation | 22 | 0 | 0 | 7.51138e+07 | 7.60322e+07 | 9.42692e+07 | 1.04305e+08 | 1.05168e+08 | 22.7% |
| Infiltration - Communication Victim Attacker | train | 20 | 2.75147e+07 | 3.37045e+07 | 6.00989e+07 | 6.01017e+07 | 6.06321e+07 | 6.28619e+07 | 6.28835e+07 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 23725 | 2.98663e+06 | 5.69893e+07 | 6.01016e+07 | 6.01041e+07 | 6.24108e+07 | 6.24458e+07 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 73996 | 74414 | 144840 | 3.41722e+07 | 5.44234e+07 | 5.89148e+07 | 5.89617e+07 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 5.95235e+06 | 5.95616e+06 | 6.07015e+06 | 6.34202e+06 | 3.24267e+07 | 5.8847e+07 | 5.88763e+07 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1.59997e+07 | 1.60003e+07 | 80.1% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1.27705e+07 | 1.6e+07 | 86.9% |
| SSH-BruteForce | train | 1,319 | 57463 | 78422.7 | 119114 | 137052 | 161682 | 240804 | 293257 | 0.0% |
| SSH-BruteForce | validation | 262 | 57347 | 79244.7 | 117545 | 133154 | 155364 | 241100 | 255087 | 0.0% |
| Web Attack | train | 60 | 1.00961e+06 | 1.01283e+06 | 1.02613e+06 | 1.17186e+06 | 5.00319e+06 | 5.00519e+06 | 5.0052e+06 | 0.0% |
| Web Attack | validation | 34 | 1.01837e+06 | 1.01842e+06 | 1.02736e+06 | 1.16739e+06 | 1.23341e+06 | 5.00379e+06 | 5.0052e+06 | 0.0% |

### DoS Slowloris: distribution of Fwd Packet Length Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 0 | 0 | 55 | 624 | 80.3% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 0 | 0 | 55 | 201 | 81.7% |
| Botnet Ares | train | 2,001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Botnet Ares | validation | 409 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | train | 15,153 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-HOIC | validation | 2,863 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-HTTP | validation | 776 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | validation | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | train | 25,245 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Hulk | validation | 2,654 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| **DoS Slowloris** | train | 119 | 0 | 0 | 0 | 0 | 8 | 8 | 8 | 58.8% |
| **DoS Slowloris** | validation | 22 | 0 | 0 | 0 | 4 | 8 | 8 | 8 | 50.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 0.5 | 129.98 | 160 | 75.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 85.0% |
| Infiltration - Dropbox Download | train | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Dropbox Download | validation | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 300 | 300 | 98.1% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | train | 1,319 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| SSH-BruteForce | validation | 262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | train | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Web Attack | validation | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

## Infiltration - NMAP Portscan

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 84
- Share matching a training row without Dst Port: 77.4%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Fwd Seg Size Min | forward | 0.5552 | 0.8929 | 0.6846 |
| Total TCP Flow Time | not direction-specific | 0.5416 | 0.8452 | 0.6602 |
| FWD Init Win Bytes | forward | 0.3159 | 0.8810 | 0.4650 |
| Flow Duration | not direction-specific | 0.2396 | 0.8452 | 0.3734 |
| Flow IAT Mean | not direction-specific | 0.2324 | 0.6786 | 0.3463 |
| Fwd Header Length | forward | 0.1976 | 0.8810 | 0.3228 |
| Dst Port | not direction-specific | 0.1758 | 0.5595 | 0.2675 |
| SYN Flag Count | not direction-specific | 0.1272 | 0.8690 | 0.2220 |

### Top features

- **single feature:** Fwd Seg Size Min, Total TCP Flow Time, FWD Init Win Bytes, Flow Duration, Flow IAT Mean
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1

### Infiltration - NMAP Portscan: distribution of Fwd Seg Size Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 20 | 20 | 20 | 28 | 44 | 1.1% |
| BENIGN | validation | 6,178 | 0 | 8 | 20 | 20 | 20 | 32 | 44 | 0.8% |
| Botnet Ares | train | 2,001 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Botnet Ares | validation | 409 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | train | 15,153 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DoS GoldenEye | train | 316 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | validation | 47 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | train | 25,245 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | validation | 2,654 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | train | 119 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | validation | 22 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 20 | 20 | 20 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 90.0% |
| Infiltration - Dropbox Download | train | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 722 | 0 | 8 | 24 | 24 | 24 | 40 | 40 | 0.3% |
| **Infiltration - NMAP Portscan** | validation | 84 | 20 | 20 | 24 | 24 | 24 | 36.68 | 40 | 0.0% |
| SSH-BruteForce | train | 1,319 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| SSH-BruteForce | validation | 262 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Web Attack | train | 60 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Web Attack | validation | 34 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |

### Infiltration - NMAP Portscan: distribution of Total TCP Flow Time (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 47814.8 | 2.35098e+06 | 9.01125e+07 | 4.67937e+09 | 2.275e+10 | 20.0% |
| BENIGN | validation | 6,178 | 0 | 0 | 102110 | 2.38098e+06 | 9.01092e+07 | 2.31669e+10 | 2.77929e+10 | 18.6% |
| Botnet Ares | train | 2,001 | 7959 | 9789 | 11003 | 11663 | 12253 | 33899 | 135374 | 0.0% |
| Botnet Ares | validation | 409 | 9735 | 10151.2 | 11444 | 12046 | 12510 | 23854.3 | 119733 | 0.0% |
| DDoS-HOIC | train | 15,153 | 1720 | 2571.52 | 4544 | 14876 | 28553 | 82069.8 | 268559 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 2131 | 2760.34 | 20529 | 64307 | 141920 | 971950 | 3.58166e+06 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 606555 | 1.77368e+06 | 1.1947e+07 | 2.28873e+07 | 3.33579e+07 | 8.74048e+07 | 2.21081e+09 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1.17879e+06 | 1.73322e+06 | 1.215e+07 | 2.23031e+07 | 3.19109e+07 | 5.54856e+07 | 9.15983e+07 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 5.04199e+06 | 5.0469e+06 | 7.00244e+06 | 1.18285e+07 | 2.218e+07 | 1.16428e+08 | 1.43289e+09 | 0.0% |
| DoS GoldenEye | validation | 47 | 6.52661e+06 | 6.53059e+06 | 7.01562e+06 | 2.80676e+07 | 5.35714e+07 | 1.39233e+09 | 1.39876e+09 | 0.0% |
| DoS Hulk | train | 25,245 | 2695 | 36088 | 106603 | 138334 | 181906 | 1.22913e+06 | 1.55158e+07 | 0.0% |
| DoS Hulk | validation | 2,654 | 27681 | 49327.5 | 111428 | 142014 | 183338 | 1.22291e+06 | 7.28795e+06 | 0.0% |
| DoS Slowloris | train | 119 | 890 | 5.72458e+07 | 1.07247e+08 | 1.08158e+08 | 7.11041e+08 | 1.74683e+09 | 1.82987e+09 | 0.0% |
| DoS Slowloris | validation | 22 | 1.06648e+08 | 1.06709e+08 | 1.08051e+08 | 1.00264e+09 | 1.9842e+09 | 2.14996e+09 | 2.16321e+09 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 6.78755e+07 | 7.75691e+07 | 2.45478e+09 | 5.88534e+09 | 8.47223e+09 | 1.31902e+10 | 1.36478e+10 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 2.16783e+08 | 2.47245e+08 | 1.41785e+09 | 1.4069e+10 | 1.46404e+10 | 1.51555e+10 | 1.51705e+10 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 163972 | 165308 | 245434 | 6.64329e+07 | 1.1783e+08 | 8.42405e+08 | 9.79234e+08 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1.17918e+08 | 1.24355e+08 | 8.47968e+08 | 1.59126e+09 | 1.77468e+09 | 1.94942e+09 | 1.95672e+09 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 722 | 0 | 0 | 230.25 | 273 | 4154.5 | 3.09988e+07 | 3.10033e+07 | 2.2% |
| **Infiltration - NMAP Portscan** | validation | 84 | 1 | 1 | 219 | 242 | 285 | 2.28128e+07 | 3.09962e+07 | 0.0% |
| SSH-BruteForce | train | 1,319 | 125953 | 258589 | 352184 | 374874 | 386398 | 427597 | 451330 | 0.0% |
| SSH-BruteForce | validation | 262 | 199858 | 242705 | 345912 | 372984 | 385114 | 429053 | 447404 | 0.0% |
| Web Attack | train | 60 | 5.00476e+06 | 5.00531e+06 | 5.01689e+06 | 5.63542e+07 | 5.66089e+07 | 5.82085e+07 | 5.85986e+07 | 0.0% |
| Web Attack | validation | 34 | 5.00773e+06 | 5.00859e+06 | 5.65884e+07 | 5.67859e+07 | 5.72013e+07 | 6.20599e+07 | 6.30326e+07 | 0.0% |

### Infiltration - NMAP Portscan: distribution of FWD Init Win Bytes (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 256 | 8192 | 8192 | 63825 | 65535 | 20.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 257 | 8192 | 8192 | 65535 | 65535 | 19.0% |
| Botnet Ares | train | 2,001 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Botnet Ares | validation | 409 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-HOIC | train | 15,153 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 65535 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS GoldenEye | validation | 47 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | train | 25,245 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Hulk | validation | 2,654 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | train | 119 | 211 | 211 | 211 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| DoS Slowloris | validation | 22 | 211 | 211 | 211 | 13547 | 26883 | 26883 | 26883 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 255 | 8192 | 8192 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 2053 | 2053 | 90.0% |
| Infiltration - Dropbox Download | train | 20 | 257 | 257.19 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 254 | 254 | 254.5 | 255 | 257 | 7715.96 | 8192 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 722 | 0 | 0 | 1024 | 1024 | 1024 | 32768 | 65535 | 2.2% |
| **Infiltration - NMAP Portscan** | validation | 84 | 128 | 446.72 | 1024 | 1024 | 1024 | 8192 | 8192 | 0.0% |
| SSH-BruteForce | train | 1,319 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| SSH-BruteForce | validation | 262 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 26883 | 0.0% |
| Web Attack | train | 60 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |
| Web Attack | validation | 34 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 0.0% |

### Infiltration - NMAP Portscan: distribution of Flow Duration (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 3 | 808.87 | 91224.2 | 1.82661e+06 | 6.00084e+07 | 1.18986e+08 | 1.2e+08 | 0.0% |
| BENIGN | validation | 6,178 | 18 | 873.31 | 100388 | 1.96857e+06 | 4.24427e+07 | 1.18867e+08 | 1.2e+08 | 0.0% |
| Botnet Ares | train | 2,001 | 7959 | 9789 | 11003 | 11663 | 12253 | 33899 | 135374 | 0.0% |
| Botnet Ares | validation | 409 | 9735 | 10151.2 | 11444 | 12046 | 12510 | 23854.3 | 119733 | 0.0% |
| DDoS-HOIC | train | 15,153 | 1720 | 2571.52 | 4544 | 14876 | 28553 | 82069.8 | 268559 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 2131 | 2760.34 | 20529 | 64307 | 141920 | 971950 | 3.58166e+06 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 606555 | 1.77368e+06 | 1.19366e+07 | 2.28157e+07 | 3.33214e+07 | 8.66769e+07 | 9.90522e+07 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1.17879e+06 | 1.73322e+06 | 1.215e+07 | 2.23031e+07 | 3.19109e+07 | 5.54856e+07 | 9.15983e+07 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 1.19353e+08 | 1.19406e+08 | 1.19679e+08 | 1.19759e+08 | 1.19903e+08 | 1.2e+08 | 1.2e+08 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 1.19602e+08 | 1.19611e+08 | 1.19715e+08 | 1.19825e+08 | 1.19968e+08 | 1.2e+08 | 1.2e+08 | 0.0% |
| DoS GoldenEye | train | 316 | 5.04199e+06 | 5.0469e+06 | 7.00235e+06 | 1.18001e+07 | 2.11261e+07 | 1.13712e+08 | 1.1643e+08 | 0.0% |
| DoS GoldenEye | validation | 47 | 6.52661e+06 | 6.53059e+06 | 7.01562e+06 | 2.80139e+07 | 4.48907e+07 | 1.08944e+08 | 1.08948e+08 | 0.0% |
| DoS Hulk | train | 25,245 | 2695 | 36088 | 106603 | 138334 | 181906 | 1.22913e+06 | 1.55158e+07 | 0.0% |
| DoS Hulk | validation | 2,654 | 27681 | 49327.5 | 111428 | 142014 | 183338 | 1.22291e+06 | 7.28795e+06 | 0.0% |
| DoS Slowloris | train | 119 | 1 | 2 | 9.99995e+07 | 1.06751e+08 | 1.07854e+08 | 1.16031e+08 | 1.18088e+08 | 0.0% |
| DoS Slowloris | validation | 22 | 2 | 2 | 1.00007e+08 | 1.05908e+08 | 1.07945e+08 | 1.08925e+08 | 1.09067e+08 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 6.02056e+07 | 6.02057e+07 | 6.02079e+07 | 6.02112e+07 | 6.33979e+07 | 1.12131e+08 | 1.18894e+08 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 29362 | 3.59931e+06 | 6.02071e+07 | 6.02094e+07 | 8.48787e+07 | 1.18505e+08 | 1.19385e+08 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 163972 | 165308 | 245434 | 5.28139e+07 | 1.01663e+08 | 1.17838e+08 | 1.17841e+08 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 9.54539e+07 | 9.66603e+07 | 1.15651e+08 | 1.16716e+08 | 1.17356e+08 | 1.18079e+08 | 1.18089e+08 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 722 | 1 | 1 | 234 | 276 | 71625.8 | 3.09988e+07 | 3.10033e+07 | 0.0% |
| **Infiltration - NMAP Portscan** | validation | 84 | 1 | 1 | 219 | 242 | 285 | 2.28128e+07 | 3.09962e+07 | 0.0% |
| SSH-BruteForce | train | 1,319 | 125953 | 258589 | 352184 | 374874 | 386398 | 427597 | 451330 | 0.0% |
| SSH-BruteForce | validation | 262 | 199858 | 242705 | 345912 | 372984 | 385114 | 429053 | 447404 | 0.0% |
| Web Attack | train | 60 | 5.00476e+06 | 5.00531e+06 | 5.01689e+06 | 5.63542e+07 | 5.66089e+07 | 5.82085e+07 | 5.85986e+07 | 0.0% |
| Web Attack | validation | 34 | 5.00773e+06 | 5.00859e+06 | 5.65884e+07 | 5.67859e+07 | 5.72013e+07 | 6.20599e+07 | 6.30326e+07 | 0.0% |

### Infiltration - NMAP Portscan: distribution of Flow IAT Mean (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 3 | 105.444 | 24338.1 | 132762 | 1.94701e+06 | 1.20184e+07 | 1.19935e+08 | 0.0% |
| BENIGN | validation | 6,178 | 18 | 107.308 | 26000.7 | 141264 | 1.62869e+06 | 1.20184e+07 | 1.18776e+08 | 0.0% |
| Botnet Ares | train | 2,001 | 642.593 | 1068.22 | 1221 | 1295.22 | 1359.11 | 3043.44 | 9378.11 | 0.0% |
| Botnet Ares | validation | 409 | 227.625 | 1124.63 | 1270.56 | 1338.22 | 1389.78 | 2650.48 | 13303.7 | 0.0% |
| DDoS-HOIC | train | 15,153 | 191.111 | 285.724 | 504.889 | 1652.89 | 3172.56 | 9118.87 | 29839.9 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 236.778 | 306.704 | 2281 | 7145.22 | 15768.8 | 105315 | 358166 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 75819.4 | 223367 | 1.49143e+06 | 2.85197e+06 | 4.16518e+06 | 1.08346e+07 | 1.23815e+07 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 147349 | 216652 | 1.51875e+06 | 2.78789e+06 | 3.98886e+06 | 6.9357e+06 | 1.14498e+07 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 707.757 | 727.407 | 883.969 | 974.59 | 1051.75 | 40645 | 61727.7 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 732.344 | 733.18 | 845.607 | 942.066 | 1023.73 | 1410.19 | 1466.06 | 0.0% |
| DoS GoldenEye | train | 316 | 630248 | 630862 | 855121 | 1.44113e+06 | 2.33387e+06 | 1.13712e+07 | 1.1643e+07 | 0.0% |
| DoS GoldenEye | validation | 47 | 725179 | 725621 | 993860 | 3.11265e+06 | 4.87336e+06 | 1.08944e+07 | 1.08948e+07 | 0.0% |
| DoS Hulk | train | 25,245 | 299.444 | 4009.77 | 11726.5 | 15056 | 19559.8 | 118791 | 1.19353e+06 | 0.0% |
| DoS Hulk | validation | 2,654 | 3075.67 | 5472.25 | 12233.8 | 15508.6 | 19890.2 | 117827 | 560612 | 0.0% |
| DoS Slowloris | train | 119 | 1 | 2 | 6.30833e+06 | 6.6499e+06 | 3.33331e+07 | 3.8677e+07 | 3.93628e+07 | 0.0% |
| DoS Slowloris | validation | 22 | 2 | 2 | 6.12479e+06 | 6.37091e+06 | 2.669e+07 | 3.47685e+07 | 3.5056e+07 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 929801 | 1.0126e+06 | 2.05107e+06 | 8.6011e+06 | 8.60857e+06 | 1.16644e+07 | 1.20418e+07 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 2258.62 | 133708 | 2.39749e+06 | 6.94901e+06 | 8.60125e+06 | 9.76232e+06 | 1.00342e+07 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 8630.11 | 8700.42 | 12535.5 | 391448 | 2.62476e+06 | 8.3119e+06 | 8.66807e+06 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1.47841e+06 | 1.4786e+06 | 1.48271e+06 | 1.49636e+06 | 1.92105e+06 | 4.09837e+06 | 4.21137e+06 | 0.0% |
| **Infiltration - NMAP Portscan** | train | 722 | 1 | 1 | 233.25 | 275.5 | 14634.1 | 5.25911e+06 | 7.04488e+06 | 0.0% |
| **Infiltration - NMAP Portscan** | validation | 84 | 1 | 1 | 219 | 242 | 285 | 3.39428e+06 | 5.28418e+06 | 0.0% |
| SSH-BruteForce | train | 1,319 | 2998.88 | 5864.07 | 7784.64 | 8299.24 | 8684.35 | 9590.15 | 10474.9 | 0.0% |
| SSH-BruteForce | validation | 262 | 4542.23 | 5508.58 | 7705.04 | 8211.37 | 8619.09 | 9534.5 | 9942.31 | 0.0% |
| Web Attack | train | 60 | 178329 | 180523 | 184243 | 218066 | 501073 | 754550 | 758632 | 0.0% |
| Web Attack | validation | 34 | 182714 | 182720 | 186053 | 217415 | 219201 | 485924 | 501032 | 0.0% |

## SSH-BruteForce

- Near-perfect in: logistic_regression, random_forest_balanced, random_forest_unweighted
- Validation rows: 262
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Total Length of Bwd Packet | backward | 1.0000 | 1.0000 | 1.0000 |
| Fwd Packet Length Max | forward | 0.9291 | 1.0000 | 0.9632 |
| PSH Flag Count | not direction-specific | 0.9291 | 1.0000 | 0.9632 |
| Bwd Packet Length Max | backward | 0.9258 | 1.0000 | 0.9615 |
| Packet Length Max | not direction-specific | 0.9258 | 1.0000 | 0.9615 |
| Fwd PSH Flags | forward | 0.8675 | 1.0000 | 0.9291 |
| Bwd Init Win Bytes | backward | 0.8136 | 1.0000 | 0.8972 |
| Bwd PSH Flags | backward | 0.7237 | 1.0000 | 0.8397 |

### Top features

- **single feature:** Total Length of Bwd Packet, Fwd Packet Length Max, PSH Flag Count, Bwd Packet Length Max, Packet Length Max
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1
- **logistic_regression coefficient:** Fwd PSH Flags, Fwd Seg Size Min, Bwd Packet Length Max, PSH Flag Count, Fwd Header Length

### SSH-BruteForce: distribution of Total Length of Bwd Packet (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 163.75 | 706 | 1731 | 60996.5 | 3.73262e+07 | 11.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 170 | 835 | 1640 | 38807.1 | 1.04069e+06 | 11.6% |
| Botnet Ares | train | 2,001 | 129 | 129 | 129 | 129 | 129 | 129 | 140 | 0.0% |
| Botnet Ares | validation | 409 | 129 | 129 | 129 | 129 | 129 | 129 | 129 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 256 | 256 | 256 | 300.24 | 301 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 256 | 256 | 256 | 83632.5 | 102976 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 3383 | 4099 | 4790 | 240527 | 261081 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 1607 | 1607.06 | 1608 | 1608 | 2702 | 9967.98 | 10362 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 3746 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1892.41 | 1953 | 91.7% |
| **SSH-BruteForce** | train | 1,319 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| **SSH-BruteForce** | validation | 262 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 2665 | 0.0% |
| Web Attack | train | 60 | 388 | 388 | 2157.5 | 72488 | 189906 | 192199 | 195331 | 0.0% |
| Web Attack | validation | 34 | 528 | 1677.72 | 72485.2 | 72495.5 | 189908 | 190019 | 190022 | 0.0% |

### SSH-BruteForce: distribution of Fwd Packet Length Max (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 46 | 194 | 661 | 2460.3 | 35040 | 7.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 46 | 201 | 661 | 1945.23 | 35040 | 7.1% |
| Botnet Ares | train | 2,001 | 285 | 326 | 326 | 326 | 326 | 365 | 64240 | 0.0% |
| Botnet Ares | validation | 409 | 285 | 326 | 326 | 326 | 326 | 326 | 64240 | 0.0% |
| DDoS-HOIC | train | 15,153 | 73 | 247 | 273 | 309 | 316 | 365 | 365 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 247 | 247 | 274 | 309 | 316 | 365 | 365 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 259 | 266.15 | 349 | 400.5 | 478.25 | 661.35 | 691 | 0.0% |
| DoS GoldenEye | validation | 47 | 246 | 278.2 | 379.5 | 424 | 473.5 | 543.4 | 548 | 0.0% |
| DoS Hulk | train | 25,245 | 280 | 288 | 323 | 348 | 366 | 415 | 422 | 0.0% |
| DoS Hulk | validation | 2,654 | 283 | 289 | 322 | 348 | 365 | 415 | 422 | 0.0% |
| DoS Slowloris | train | 119 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| DoS Slowloris | validation | 22 | 8 | 8 | 8 | 119 | 230 | 230 | 230 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 160 | 160 | 160 | 160 | 479.5 | 988.2 | 1049 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 160 | 160 | 160 | 176 | 912 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 194 | 197 | 561.25 | 18936 | 23040 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 323 | 323.12 | 325 | 325 | 325 | 478.22 | 488 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 300 | 464 | 88.4% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 361.38 | 456 | 90.5% |
| **SSH-BruteForce** | train | 1,319 | 640 | 640 | 640 | 640 | 640 | 640 | 640 | 0.0% |
| **SSH-BruteForce** | validation | 262 | 640 | 640 | 640 | 640 | 640 | 640 | 640 | 0.0% |
| Web Attack | train | 60 | 504 | 506.95 | 631.25 | 646 | 680 | 694.82 | 696 | 0.0% |
| Web Attack | validation | 34 | 630 | 631.32 | 646 | 646 | 680 | 680 | 680 | 0.0% |

### SSH-BruteForce: distribution of PSH Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 5 | 10 | 31 | 806 | 27.4% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 6 | 10 | 26 | 107 | 25.5% |
| Botnet Ares | train | 2,001 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 0.0% |
| Botnet Ares | validation | 409 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 0.0% |
| DDoS-HOIC | train | 15,153 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 2 | 2 | 2 | 2 | 2 | 2 | 5 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 2 | 2 | 2 | 2 | 2 | 9 | 11 | 0.0% |
| DoS GoldenEye | validation | 47 | 2 | 2 | 2 | 2 | 2 | 4.08 | 5 | 0.0% |
| DoS Hulk | train | 25,245 | 2 | 2 | 2 | 2 | 2 | 4 | 7 | 0.0% |
| DoS Hulk | validation | 2,654 | 2 | 2 | 2 | 2 | 2 | 4 | 5 | 0.0% |
| DoS Slowloris | train | 119 | 1 | 1 | 2 | 11 | 11 | 11 | 11 | 0.0% |
| DoS Slowloris | validation | 22 | 1 | 1 | 2 | 6.5 | 11 | 11 | 11 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 4 | 4 | 4 | 4 | 16 | 38.81 | 39 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 4 | 4 | 4 | 5.5 | 12 | 37.34 | 40 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 4 | 4 | 8 | 8 | 18.75 | 479.98 | 567 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 14 | 14.42 | 36.5 | 52 | 52 | 52 | 52 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 6 | 8 | 88.6% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 5.17 | 6 | 90.5% |
| **SSH-BruteForce** | train | 1,319 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 0.0% |
| **SSH-BruteForce** | validation | 262 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 0.0% |
| Web Attack | train | 60 | 2 | 2 | 2 | 202 | 202 | 202 | 202 | 0.0% |
| Web Attack | validation | 34 | 2 | 2 | 202 | 202 | 202 | 202 | 202 | 0.0% |

### SSH-BruteForce: distribution of Bwd Packet Length Max (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 116 | 488 | 1173 | 1884 | 14592 | 11.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 122 | 706 | 1173 | 1884 | 1884 | 11.6% |
| Botnet Ares | train | 2,001 | 112 | 112 | 112 | 112 | 112 | 112 | 123 | 0.0% |
| Botnet Ares | validation | 409 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 128 | 128 | 128 | 267 | 267 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 128 | 128 | 128 | 1213 | 1460 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 1460 | 1460 | 1460 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 256 | 256 | 256 | 256 | 858.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 92.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1878.34 | 1880 | 91.7% |
| **SSH-BruteForce** | train | 1,319 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| **SSH-BruteForce** | validation | 262 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 60 | 388 | 388 | 1068 | 1870 | 1935 | 4012 | 4012 | 0.0% |
| Web Attack | validation | 34 | 528 | 706.2 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### SSH-BruteForce: distribution of Packet Length Max (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 119 | 637 | 1173 | 2469 | 35040 | 7.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 126 | 788 | 1173 | 1945.23 | 35040 | 6.9% |
| Botnet Ares | train | 2,001 | 285 | 326 | 326 | 326 | 326 | 365 | 64240 | 0.0% |
| Botnet Ares | validation | 409 | 285 | 326 | 326 | 326 | 326 | 326 | 64240 | 0.0% |
| DDoS-HOIC | train | 15,153 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 964 | 964 | 964 | 964 | 964 | 964 | 964 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | train | 316 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS GoldenEye | validation | 47 | 662 | 662 | 662 | 972 | 972 | 972 | 972 | 0.0% |
| DoS Hulk | train | 25,245 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Hulk | validation | 2,654 | 935 | 935 | 935 | 935 | 935 | 935 | 935 | 0.0% |
| DoS Slowloris | train | 119 | 8 | 8 | 8 | 230 | 230 | 238 | 238 | 0.0% |
| DoS Slowloris | validation | 22 | 8 | 8 | 8 | 119 | 230 | 230 | 230 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 160 | 160 | 160 | 160 | 479.5 | 988.2 | 1049 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 160 | 160 | 160 | 176 | 912 | 1460 | 1460 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 46 | 46 | 1460 | 1460 | 1460 | 18939.8 | 23040 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 325 | 325 | 325 | 325 | 892.5 | 1460 | 1460 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 1873 | 1880 | 88.2% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 1878.34 | 1880 | 90.5% |
| **SSH-BruteForce** | train | 1,319 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| **SSH-BruteForce** | validation | 262 | 976 | 976 | 976 | 976 | 976 | 976 | 976 | 0.0% |
| Web Attack | train | 60 | 509 | 509.59 | 1068 | 1870 | 1935 | 4012 | 4012 | 0.0% |
| Web Attack | validation | 34 | 630 | 774.54 | 1068 | 1069.5 | 1935 | 3326.92 | 4012 | 0.0% |

### SSH-BruteForce: distribution of Fwd PSH Flags (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 3 | 5 | 13 | 135 | 27.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 3 | 5 | 12 | 49 | 25.7% |
| Botnet Ares | train | 2,001 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 409 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | train | 15,153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 1 | 1 | 1 | 1 | 1 | 8 | 10 | 0.0% |
| DoS GoldenEye | validation | 47 | 1 | 1 | 1 | 1 | 1 | 3.08 | 4 | 0.0% |
| DoS Hulk | train | 25,245 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 0.0% |
| DoS Hulk | validation | 2,654 | 1 | 1 | 1 | 1 | 1 | 3 | 4 | 0.0% |
| DoS Slowloris | train | 119 | 1 | 1 | 2 | 11 | 11 | 11 | 11 | 0.0% |
| DoS Slowloris | validation | 22 | 1 | 1 | 2 | 6.5 | 11 | 11 | 11 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 2 | 2 | 2 | 2 | 16 | 32.62 | 33 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 2 | 2 | 2 | 3.5 | 10 | 22.43 | 23 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 3 | 3 | 4 | 4 | 8.5 | 185.17 | 215 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 7 | 7.36 | 19.5 | 26 | 26 | 26 | 26 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 4 | 8 | 88.8% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 3 | 3 | 90.5% |
| **SSH-BruteForce** | train | 1,319 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| **SSH-BruteForce** | validation | 262 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| Web Attack | train | 60 | 1 | 1 | 1 | 101 | 101 | 101 | 101 | 0.0% |
| Web Attack | validation | 34 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |

### SSH-BruteForce: distribution of Fwd Seg Size Min (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 20 | 20 | 20 | 28 | 44 | 1.1% |
| BENIGN | validation | 6,178 | 0 | 8 | 20 | 20 | 20 | 32 | 44 | 0.8% |
| Botnet Ares | train | 2,001 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Botnet Ares | validation | 409 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | train | 15,153 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 0.0% |
| DoS GoldenEye | train | 316 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS GoldenEye | validation | 47 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | train | 25,245 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Hulk | validation | 2,654 | 20 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | train | 119 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| DoS Slowloris | validation | 22 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 0 | 0 | 20 | 20 | 20 | 70.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 0 | 0 | 0 | 20 | 20 | 90.0% |
| Infiltration - Dropbox Download | train | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 8 | 24 | 24 | 24 | 40 | 40 | 0.3% |
| Infiltration - NMAP Portscan | validation | 84 | 20 | 20 | 24 | 24 | 24 | 36.68 | 40 | 0.0% |
| **SSH-BruteForce** | train | 1,319 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| **SSH-BruteForce** | validation | 262 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 0.0% |
| Web Attack | train | 60 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |
| Web Attack | validation | 34 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 0.0% |

### SSH-BruteForce: distribution of Fwd Header Length (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | -32344 | 8 | 72 | 168 | 232 | 892 | 30292 | 0.5% |
| BENIGN | validation | 6,178 | 0 | 8 | 80 | 172 | 212 | 772 | 9192 | 0.5% |
| Botnet Ares | train | 2,001 | 112 | 112 | 112 | 112 | 112 | 112 | 432 | 0.0% |
| Botnet Ares | validation | 409 | 112 | 112 | 112 | 112 | 112 | 112 | 292 | 0.0% |
| DDoS-HOIC | train | 15,153 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 112 | 112 | 112 | 112 | 112 | 132 | 172 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 92 | 112 | 112 | 112 | 112 | 112 | 132 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 112 | 112 | 112 | 112 | 112 | 112 | 112 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | -32712 | -30824.8 | -18614 | -496 | 16060 | 31521.6 | 31656 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | -30112 | -29446.2 | -12400 | 1780 | 17022 | 32453 | 32488 | 0.0% |
| DoS GoldenEye | train | 316 | 168 | 168 | 168 | 200 | 200 | 430.8 | 528 | 0.0% |
| DoS GoldenEye | validation | 47 | 168 | 168 | 200 | 200 | 200 | 277.12 | 336 | 0.0% |
| DoS Hulk | train | 25,245 | 168 | 168 | 168 | 168 | 200 | 252 | 376 | 0.0% |
| DoS Hulk | validation | 2,654 | 168 | 168 | 168 | 168 | 200 | 240 | 320 | 0.0% |
| DoS Slowloris | train | 119 | 32 | 32 | 64 | 456 | 496 | 496 | 536 | 0.0% |
| DoS Slowloris | validation | 22 | 32 | 32 | 64 | 260 | 496 | 527.6 | 536 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 40 | 43.8 | 80 | 80 | 320 | 744.4 | 752 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 60 | 63.8 | 80 | 110 | 270 | 1128 | 1280 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 120 | 120 | 212 | 232 | 492 | 7434.2 | 8692 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 312 | 319.68 | 740 | 1040 | 1040 | 1040 | 1040 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 24 | 24 | 24 | 24 | 320 | 800 | 0.3% |
| Infiltration - NMAP Portscan | validation | 84 | 24 | 24 | 24 | 24 | 24 | 203.8 | 320 | 0.0% |
| **SSH-BruteForce** | train | 1,319 | 648 | 680 | 744 | 744 | 776 | 872 | 884 | 0.0% |
| **SSH-BruteForce** | validation | 262 | 648 | 704.2 | 744 | 744 | 776 | 840 | 872 | 0.0% |
| Web Attack | train | 60 | 132 | 132 | 132 | 3112 | 4112 | 4132 | 4132 | 0.0% |
| Web Attack | validation | 34 | 132 | 138.6 | 3112 | 3112 | 4132 | 4132 | 4132 | 0.0% |

## Web Attack

- Near-perfect in: random_forest_balanced, random_forest_unweighted
- Validation rows: 34
- Share matching a training row without Dst Port: 0.0%

### One feature alone (depth-3 tree)

| Feature | Direction | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Total Bwd packets | backward | 1.0000 | 0.9412 | 0.9697 |
| Fwd PSH Flags | forward | 1.0000 | 0.9412 | 0.9697 |
| Bwd PSH Flags | backward | 1.0000 | 0.9412 | 0.9697 |
| PSH Flag Count | not direction-specific | 1.0000 | 0.9412 | 0.9697 |
| Fwd Act Data Pkts | forward | 1.0000 | 0.9412 | 0.9697 |
| Packet Length Std | not direction-specific | 1.0000 | 0.8824 | 0.9375 |
| Packet Length Variance | not direction-specific | 1.0000 | 0.8824 | 0.9375 |
| Total Length of Bwd Packet | backward | 1.0000 | 0.5000 | 0.6667 |

### Top features

- **single feature:** Total Bwd packets, Fwd PSH Flags, Bwd PSH Flags, PSH Flag Count, Fwd Act Data Pkts
- **random_forest_balanced permutation:** no feature lowered F1
- **random_forest_unweighted permutation:** no feature lowered F1

### Web Attack: distribution of Total Bwd packets (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 2 | 7 | 10 | 76 | 25646 | 1.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 2 | 7 | 10 | 60 | 762 | 1.2% |
| Botnet Ares | train | 2,001 | 5 | 5 | 5 | 5 | 5 | 5 | 23 | 0.0% |
| Botnet Ares | validation | 409 | 5 | 5 | 5 | 5 | 5 | 5 | 51 | 0.0% |
| DDoS-HOIC | train | 15,153 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 4 | 4 | 4 | 4 | 4 | 4 | 5 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 4 | 4 | 4 | 4 | 4 | 4 | 5 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 3 | 3 | 4 | 4 | 4 | 5 | 5 | 0.0% |
| DoS GoldenEye | validation | 47 | 3 | 3 | 4 | 4 | 4 | 5 | 5 | 0.0% |
| DoS Hulk | train | 25,245 | 4 | 4 | 5 | 5 | 5 | 5 | 7 | 0.0% |
| DoS Hulk | validation | 2,654 | 4 | 4 | 5 | 5 | 5 | 5 | 7 | 0.0% |
| DoS Slowloris | train | 119 | 1 | 1 | 2 | 3 | 3 | 4 | 4 | 0.0% |
| DoS Slowloris | validation | 22 | 1 | 1 | 2 | 2.5 | 3 | 3 | 3 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 4 | 4 | 4 | 4 | 16 | 39.81 | 40 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 4 | 4 | 4 | 5.5 | 12 | 93.23 | 109 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 3 | 3 | 9 | 10 | 23.5 | 518.28 | 611 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 14 | 14.36 | 23.5 | 27 | 27 | 27.94 | 28 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 1 | 1 | 1 | 6.79 | 10 | 7.3% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0.83 | 1 | 1 | 1 | 8.34 | 10 | 1.2% |
| SSH-BruteForce | train | 1,319 | 20 | 21 | 21 | 23 | 23 | 23 | 24 | 0.0% |
| SSH-BruteForce | validation | 262 | 21 | 21 | 21 | 23 | 23 | 23 | 24 | 0.0% |
| **Web Attack** | train | 60 | 4 | 4 | 5 | 105 | 105 | 107.05 | 110 | 0.0% |
| **Web Attack** | validation | 34 | 5 | 5 | 105 | 105 | 105 | 105 | 105 | 0.0% |

### Web Attack: distribution of Fwd PSH Flags (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 3 | 5 | 13 | 135 | 27.7% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 3 | 5 | 12 | 49 | 25.7% |
| Botnet Ares | train | 2,001 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| Botnet Ares | validation | 409 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | train | 15,153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 1 | 1 | 1 | 1 | 1 | 8 | 10 | 0.0% |
| DoS GoldenEye | validation | 47 | 1 | 1 | 1 | 1 | 1 | 3.08 | 4 | 0.0% |
| DoS Hulk | train | 25,245 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 0.0% |
| DoS Hulk | validation | 2,654 | 1 | 1 | 1 | 1 | 1 | 3 | 4 | 0.0% |
| DoS Slowloris | train | 119 | 1 | 1 | 2 | 11 | 11 | 11 | 11 | 0.0% |
| DoS Slowloris | validation | 22 | 1 | 1 | 2 | 6.5 | 11 | 11 | 11 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 2 | 2 | 2 | 2 | 16 | 32.62 | 33 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 2 | 2 | 2 | 3.5 | 10 | 22.43 | 23 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 3 | 3 | 4 | 4 | 8.5 | 185.17 | 215 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 7 | 7.36 | 19.5 | 26 | 26 | 26 | 26 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 4 | 8 | 88.8% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 3 | 3 | 90.5% |
| SSH-BruteForce | train | 1,319 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| SSH-BruteForce | validation | 262 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| **Web Attack** | train | 60 | 1 | 1 | 1 | 101 | 101 | 101 | 101 | 0.0% |
| **Web Attack** | validation | 34 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |

### Web Attack: distribution of Bwd PSH Flags (backward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 2 | 5 | 19 | 794 | 31.3% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 3 | 5 | 16 | 65 | 29.5% |
| Botnet Ares | train | 2,001 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| Botnet Ares | validation | 409 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-HOIC | train | 15,153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS GoldenEye | validation | 47 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | train | 25,245 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Hulk | validation | 2,654 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS Slowloris | validation | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 0 | 0 | 2 | 2 | 2 | 6.81 | 7 | 20.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 0 | 0 | 2 | 2 | 2 | 17.72 | 20 | 10.0% |
| Infiltration - Dropbox Download | train | 20 | 1 | 1 | 4 | 4 | 9.5 | 294.81 | 352 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 7 | 7.06 | 17 | 26 | 26 | 26 | 26 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 92.8% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 2.17 | 3 | 91.7% |
| SSH-BruteForce | train | 1,319 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 0.0% |
| SSH-BruteForce | validation | 262 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 0.0% |
| **Web Attack** | train | 60 | 1 | 1 | 1 | 101 | 101 | 101 | 101 | 0.0% |
| **Web Attack** | validation | 34 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |

### Web Attack: distribution of PSH Flag Count (not direction-specific)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 0 | 5 | 10 | 31 | 806 | 27.4% |
| BENIGN | validation | 6,178 | 0 | 0 | 0 | 6 | 10 | 26 | 107 | 25.5% |
| Botnet Ares | train | 2,001 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 0.0% |
| Botnet Ares | validation | 409 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 0.0% |
| DDoS-HOIC | train | 15,153 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 2 | 2 | 2 | 2 | 2 | 2 | 5 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DDoS-LOIC-UDP | validation | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| DoS GoldenEye | train | 316 | 2 | 2 | 2 | 2 | 2 | 9 | 11 | 0.0% |
| DoS GoldenEye | validation | 47 | 2 | 2 | 2 | 2 | 2 | 4.08 | 5 | 0.0% |
| DoS Hulk | train | 25,245 | 2 | 2 | 2 | 2 | 2 | 4 | 7 | 0.0% |
| DoS Hulk | validation | 2,654 | 2 | 2 | 2 | 2 | 2 | 4 | 5 | 0.0% |
| DoS Slowloris | train | 119 | 1 | 1 | 2 | 11 | 11 | 11 | 11 | 0.0% |
| DoS Slowloris | validation | 22 | 1 | 1 | 2 | 6.5 | 11 | 11 | 11 | 0.0% |
| Infiltration - Communication Victim Attacker | train | 20 | 4 | 4 | 4 | 4 | 16 | 38.81 | 39 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 4 | 4 | 4 | 5.5 | 12 | 37.34 | 40 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 4 | 4 | 8 | 8 | 18.75 | 479.98 | 567 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 14 | 14.42 | 36.5 | 52 | 52 | 52 | 52 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 6 | 8 | 88.6% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 5.17 | 6 | 90.5% |
| SSH-BruteForce | train | 1,319 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 0.0% |
| SSH-BruteForce | validation | 262 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 0.0% |
| **Web Attack** | train | 60 | 2 | 2 | 2 | 202 | 202 | 202 | 202 | 0.0% |
| **Web Attack** | validation | 34 | 2 | 2 | 202 | 202 | 202 | 202 | 202 | 0.0% |

### Web Attack: distribution of Fwd Act Data Pkts (forward)

| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 | Max | Zero |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | train | 29,188 | 0 | 0 | 1 | 4 | 5 | 19 | 135 | 17.2% |
| BENIGN | validation | 6,178 | 0 | 0 | 1 | 4 | 5 | 17 | 193 | 15.9% |
| Botnet Ares | train | 2,001 | 1 | 1 | 1 | 1 | 1 | 1 | 17 | 0.0% |
| Botnet Ares | validation | 409 | 1 | 1 | 1 | 1 | 1 | 1 | 10 | 0.0% |
| DDoS-HOIC | train | 15,153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-HOIC | validation | 2,863 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 0.0% |
| DDoS-LOIC-HTTP | train | 4,051 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-HTTP | validation | 776 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.0% |
| DDoS-LOIC-UDP | train | 36 | 1944 | 29317.2 | 113920 | 122952 | 135506 | 165164 | 169517 | 0.0% |
| DDoS-LOIC-UDP | validation | 20 | 81852 | 85744.9 | 116950 | 127190 | 141966 | 163417 | 163651 | 0.0% |
| DoS GoldenEye | train | 316 | 1 | 1 | 1 | 1 | 1 | 8 | 10 | 0.0% |
| DoS GoldenEye | validation | 47 | 1 | 1 | 1 | 1 | 1 | 3.08 | 4 | 0.0% |
| DoS Hulk | train | 25,245 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 0.0% |
| DoS Hulk | validation | 2,654 | 1 | 1 | 1 | 1 | 1 | 3 | 4 | 0.0% |
| DoS Slowloris | train | 119 | 0 | 0 | 1 | 11 | 11 | 11 | 11 | 10.1% |
| DoS Slowloris | validation | 22 | 0 | 0 | 1 | 6 | 11 | 11 | 11 | 22.7% |
| Infiltration - Communication Victim Attacker | train | 20 | 2 | 2 | 2 | 2 | 15 | 32.62 | 33 | 0.0% |
| Infiltration - Communication Victim Attacker | validation | 20 | 2 | 2 | 2 | 3.5 | 12.25 | 38.2 | 42 | 0.0% |
| Infiltration - Dropbox Download | train | 20 | 2 | 2 | 4 | 4 | 8.5 | 192.31 | 221 | 0.0% |
| Infiltration - Dropbox Download | validation | 7 | 7 | 7.3 | 18.5 | 25 | 25 | 25 | 25 | 0.0% |
| Infiltration - NMAP Portscan | train | 722 | 0 | 0 | 0 | 0 | 0 | 3 | 5 | 88.9% |
| Infiltration - NMAP Portscan | validation | 84 | 0 | 0 | 0 | 0 | 0 | 3 | 3 | 90.5% |
| SSH-BruteForce | train | 1,319 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| SSH-BruteForce | validation | 262 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 0.0% |
| **Web Attack** | train | 60 | 1 | 1 | 1 | 101 | 101 | 101 | 101 | 0.0% |
| **Web Attack** | validation | 34 | 1 | 1 | 101 | 101 | 101 | 101 | 101 | 0.0% |

