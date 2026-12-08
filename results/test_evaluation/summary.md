# Test-set evaluation (single run)

666,456 test rows. Models, thresholds and the detector choice were frozen on validation before the host-feature test split was built (`freeze.json`); nothing was tuned on the test set. False-positive rates are weighted; *untagged* leaves out benign flows from source IPs that also send attacks that day (308,865 of 309,012 benign rows remain). Recall counts rows. The test set holds the same attack classes as training, so it measures known-attack detection over later time.

## Chosen detectors

| Target | Detector | Forest | Val recall | Test recall | Val FPR | Test FPR (untagged) |
|---|---|---|---:|---:|---:|---:|
| 0.1% | Combined | RF bal | 100.00% | 99.95% | 0.096% | 0.145% (0.145%) |
| 0.1% | Combined | RF unw | 100.00% | 100.00% | 0.090% | 0.173% (0.174%) |
| 1% | Host-feature forest | RF bal | 100.00% | 100.00% | 0.890% | 0.451% (0.451%) |
| 1% | Host-feature forest | RF unw | 100.00% | 100.00% | 0.953% | 0.601% (0.600%) |

## Argmax (predicted class)

| Features | Model | Macro-F1 val → test | Recall val → test | Precision val → test | FPR val → test (untagged) | PR-AUC val → test |
|---|---|---:|---:|---:|---:|---:|
| original | LR | 0.686 → 0.652 | 99.96% → 99.89% | 40.25% → 42.19% | 8.554% → 7.916% (7.913%) | 0.9714 → 0.9226 |
| original | RF bal | 0.977 → 0.924 | 99.52% → 99.10% | 99.93% → 99.97% | 0.004% → 0.002% (0.002%) | 0.9999 → 0.9998 |
| original | RF unw | 0.980 → 0.961 | 99.52% → 99.04% | 99.96% → 99.97% | 0.002% → 0.002% (0.002%) | 0.9999 → 1.0000 |
| host | LR | 0.716 → 0.664 | 99.98% → 99.92% | 79.37% → 79.01% | 1.498% → 1.535% (1.534%) | 0.9959 → 0.9680 |
| host | RF bal | 0.934 → 0.900 | 99.76% → 99.50% | 99.98% → 100.00% | 0.001% → 0.000% (0.000%) | 1.0000 → 1.0000 |
| host | RF unw | 0.979 → 0.953 | 99.96% → 99.82% | 100.00% → 100.00% | 0.000% → 0.000% (0.000%) | 1.0000 → 1.0000 |

## Frozen validation thresholds, single models

| Target | Features | Model | Recall val → test | FPR val → test (untagged) |
|---|---|---|---:|---:|
| 0.1% | original | LR | 89.79% → 89.53% | 0.100% → 0.186% (0.186%) |
| 0.1% | original | RF bal | 100.00% → 99.95% | 0.099% → 0.203% (0.203%) |
| 0.1% | original | RF unw | 100.00% → 100.00% | 0.077% → 0.239% (0.239%) |
| 0.1% | host | LR | 99.92% → 98.94% | 0.100% → 0.192% (0.192%) |
| 0.1% | host | RF bal | 100.00% → 99.92% | 0.077% → 0.032% (0.032%) |
| 0.1% | host | RF unw | 100.00% → 100.00% | 0.041% → 0.093% (0.093%) |
| 1% | original | LR | 99.90% → 99.75% | 1.000% → 1.082% (1.082%) |
| 1% | original | RF bal | 100.00% → 100.00% | 0.794% → 0.593% (0.592%) |
| 1% | original | RF unw | 100.00% → 100.00% | 0.693% → 0.558% (0.558%) |
| 1% | host | LR | 99.98% → 99.91% | 1.000% → 1.078% (1.078%) |
| 1% | host | RF bal | 100.00% → 100.00% | 0.890% → 0.451% (0.451%) |
| 1% | host | RF unw | 100.00% → 100.00% | 0.953% → 0.601% (0.600%) |
| 1% | combined | RF bal | 100.00% → 100.00% | 0.987% → 0.512% (0.512%) |
| 1% | combined | RF unw | 100.00% → 100.00% | 0.881% → 0.467% (0.467%) |

## Test recall by class at the chosen detectors

| Class | Test rows | Combined 0.1% RF bal | Combined 0.1% RF unw | Host 1% RF bal | Host 1% RF unw |
|---|---:|---:|---:|---:|---:|
| Botnet Ares | 20,319 | 100.0% | 100.0% | 100.0% | 100.0% |
| DDoS-HOIC | 147,439 | 100.0% | 100.0% | 100.0% | 100.0% |
| DDoS-LOIC-HTTP | 38,801 | 100.0% | 100.0% | 100.0% | 100.0% |
| DDoS-LOIC-UDP | 327 | 100.0% | 100.0% | 100.0% | 100.0% |
| DoS GoldenEye | 1,550 | 100.0% | 100.0% | 100.0% | 100.0% |
| DoS Hulk | 132,475 | 100.0% | 100.0% | 100.0% | 100.0% |
| DoS Slowloris | 1,067 | 84.2% | 100.0% | 100.0% | 100.0% |
| Infiltration - Communication Victim Attacker | 29 | 100.0% | 100.0% | 100.0% | 100.0% |
| Infiltration - Dropbox Download | 6 | 66.7% | 83.3% | 83.3% | 83.3% |
| Infiltration - NMAP Portscan | 2,300 | 100.0% | 100.0% | 100.0% | 100.0% |
| SSH-BruteForce | 13,097 | 100.0% | 100.0% | 100.0% | 100.0% |
| Web Attack | 34 | 100.0% | 100.0% | 100.0% | 100.0% |

## Test F1 by class at argmax

| Class | Test rows | original LR | original RF bal | original RF unw | host LR | host RF bal | host RF unw |
|---|---:|---:|---:|---:|---:|---:|---:|
| BENIGN | 309,012 | 0.959 | 1.000 | 1.000 | 0.992 | 1.000 | 1.000 |
| Botnet Ares | 20,319 | 0.969 | 1.000 | 1.000 | 0.959 | 1.000 | 1.000 |
| DDoS-HOIC | 147,439 | 1.000 | 0.991 | 0.991 | 0.999 | 0.995 | 0.999 |
| DDoS-LOIC-HTTP | 38,801 | 0.998 | 1.000 | 0.998 | 0.996 | 1.000 | 1.000 |
| DDoS-LOIC-UDP | 327 | 0.923 | 0.972 | 0.980 | 0.808 | 0.973 | 0.978 |
| DoS GoldenEye | 1,550 | 0.902 | 1.000 | 1.000 | 0.902 | 1.000 | 1.000 |
| DoS Hulk | 132,475 | 0.998 | 0.999 | 0.999 | 1.000 | 1.000 | 1.000 |
| DoS Slowloris | 1,067 | 0.651 | 0.814 | 0.809 | 0.718 | 0.748 | 0.814 |
| Infiltration - Communication Victim Attacker | 29 | 0.080 | 0.982 | 0.964 | 0.024 | 0.982 | 0.964 |
| Infiltration - Dropbox Download | 6 | 0.000 | 0.286 | 0.800 | 0.000 | 0.000 | 0.667 |
| Infiltration - NMAP Portscan | 2,300 | 0.023 | 0.974 | 0.977 | 0.262 | 1.000 | 1.000 |
| SSH-BruteForce | 13,097 | 0.968 | 1.000 | 1.000 | 0.965 | 1.000 | 1.000 |
| Web Attack | 34 | 0.006 | 1.000 | 0.970 | 0.011 | 1.000 | 0.970 |
