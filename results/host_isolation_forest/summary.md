# Isolation forest against left-out supervised models (validation data only)

Isolation forest: 100 trees, max_samples=auto, transform=none, 13 features (compact), fit on 1,459,359 benign training rows. No attack row was used, so every class is unknown to it. **Supervised** columns: each model retrained without that class (08_leave_one_attack_out.py), scored by 1 − P(BENIGN). All models are scored on the same rows (every row of the class in train and validation) with thresholds set to the same weighted benign false-positive rate on validation, so the thresholds are not final. Recall counts rows. The test set was never opened.

Isolation forest, validation: weighted PR-AUC (benign vs all attacks) 0.621; benign false-positive rate 0.100% at the 0.1% threshold and 1.000% at the 1% threshold.

Without benign flows whose source IP sends attack flows that day (110 rows), the benign false-positive rate is 0.100% at the 0.1% threshold and 0.999% at the 1% threshold.

## Recall of each class at a 0.1% benign false-positive rate

| Class | Rows | Isolation forest | Supervised, left out: LR | RF bal | RF unw |
|---|---:|---:|---:|---:|---:|
| Botnet Ares | 120,469 | **0.1%** | 0.0% | 0.0% | 47.4% |
| DDoS-HOIC | 900,734 | **0.0%** | 0.0% | 99.9% | 100.0% |
| DDoS-LOIC-HTTP | 241,305 | **0.0%** | 0.0% | 0.0% | 0.0% |
| DDoS-LOIC-UDP | 2,028 | **8.7%** | 100.0% | 0.0% | 15.7% |
| DoS GoldenEye | 18,138 | **0.1%** | 0.5% | 93.4% | 100.0% |
| DoS Hulk | 1,394,911 | **0.0%** | 0.0% | 100.0% | 100.0% |
| DoS Slowloris | 7,031 | **15.6%** | 3.5% | 50.7% | 61.0% |
| Infiltration - Communication Victim Attacker | 175 | **0.0%** | 0.6% | 0.0% | 0.0% |
| Infiltration - Dropbox Download | 68 | **0.0%** | 27.9% | 0.0% | 0.0% |
| Infiltration - NMAP Portscan | 40,277 | **0.4%** | 70.6% | 0.0% | 0.1% |
| SSH-BruteForce | 79,034 | **0.0%** | 0.0% | 93.4% | 99.7% |
| Web Attack | 236 | **0.0%** | 1.3% | 0.0% | 0.0% |

## Recall of each class at a 1% benign false-positive rate

| Class | Rows | Isolation forest | Supervised, left out: LR | RF bal | RF unw |
|---|---:|---:|---:|---:|---:|
| Botnet Ares | 120,469 | **28.1%** | 0.0% | 100.0% | 100.0% |
| DDoS-HOIC | 900,734 | **0.1%** | 0.0% | 100.0% | 100.0% |
| DDoS-LOIC-HTTP | 241,305 | **0.0%** | 0.0% | 100.0% | 100.0% |
| DDoS-LOIC-UDP | 2,028 | **89.7%** | 100.0% | 100.0% | 100.0% |
| DoS GoldenEye | 18,138 | **59.8%** | 2.2% | 100.0% | 100.0% |
| DoS Hulk | 1,394,911 | **4.2%** | 100.0% | 100.0% | 100.0% |
| DoS Slowloris | 7,031 | **96.8%** | 4.1% | 100.0% | 100.0% |
| Infiltration - Communication Victim Attacker | 175 | **1.7%** | 1.1% | 76.6% | 86.9% |
| Infiltration - Dropbox Download | 68 | **8.8%** | 36.8% | 19.1% | 22.1% |
| Infiltration - NMAP Portscan | 40,277 | **29.2%** | 71.5% | 60.2% | 73.8% |
| SSH-BruteForce | 79,034 | **99.3%** | 99.9% | 100.0% | 100.0% |
| Web Attack | 236 | **47.0%** | 5.5% | 97.5% | 97.5% |
