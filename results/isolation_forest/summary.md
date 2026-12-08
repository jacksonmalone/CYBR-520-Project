# Isolation forest against left-out supervised models (validation data only)

Isolation forest: 100 trees, max_samples=auto, transform=none, fit on 1,459,359 benign training rows. No attack row was used, so every class is unknown to it. **Supervised** columns: each model retrained without that class (08_leave_one_attack_out.py), scored by 1 − P(BENIGN). All models are scored on the same rows (every row of the class in train and validation) with thresholds set to the same weighted benign false-positive rate on validation, so the thresholds are not final. Recall counts rows. The test set was never opened.

Isolation forest, validation: weighted PR-AUC (benign vs all attacks) 0.063; benign false-positive rate 0.100% at the 0.1% threshold and 1.000% at the 1% threshold.

## Recall of each class at a 0.1% benign false-positive rate

| Class | Rows | Isolation forest | Supervised, left out: LR | RF bal | RF unw |
|---|---:|---:|---:|---:|---:|
| Botnet Ares | 120,469 | **0.0%** | 0.0% | 99.0% | 99.2% |
| DDoS-HOIC | 900,734 | **0.0%** | 0.0% | 100.0% | 100.0% |
| DDoS-LOIC-HTTP | 241,305 | **0.0%** | 0.0% | 48.4% | 0.8% |
| DDoS-LOIC-UDP | 2,028 | **0.0%** | 97.7% | 100.0% | 100.0% |
| DoS GoldenEye | 18,138 | **0.0%** | 30.6% | 100.0% | 100.0% |
| DoS Hulk | 1,394,911 | **0.0%** | 0.1% | 100.0% | 100.0% |
| DoS Slowloris | 7,031 | **0.0%** | 3.6% | 100.0% | 100.0% |
| Infiltration - Communication Victim Attacker | 175 | **1.1%** | 0.0% | 19.4% | 4.0% |
| Infiltration - Dropbox Download | 68 | **10.3%** | 1.5% | 0.0% | 4.4% |
| Infiltration - NMAP Portscan | 40,277 | **0.0%** | 0.4% | 0.9% | 6.8% |
| SSH-BruteForce | 79,034 | **0.0%** | 0.0% | 0.0% | 1.1% |
| Web Attack | 236 | **0.0%** | 1.7% | 8.5% | 10.2% |

## Recall of each class at a 1% benign false-positive rate

| Class | Rows | Isolation forest | Supervised, left out: LR | RF bal | RF unw |
|---|---:|---:|---:|---:|---:|
| Botnet Ares | 120,469 | **0.4%** | 0.0% | 100.0% | 100.0% |
| DDoS-HOIC | 900,734 | **0.0%** | 0.0% | 100.0% | 100.0% |
| DDoS-LOIC-HTTP | 241,305 | **0.0%** | 0.0% | 100.0% | 100.0% |
| DDoS-LOIC-UDP | 2,028 | **0.0%** | 97.7% | 100.0% | 100.0% |
| DoS GoldenEye | 18,138 | **0.1%** | 71.5% | 100.0% | 100.0% |
| DoS Hulk | 1,394,911 | **0.0%** | 99.6% | 100.0% | 100.0% |
| DoS Slowloris | 7,031 | **85.1%** | 6.1% | 100.0% | 100.0% |
| Infiltration - Communication Victim Attacker | 175 | **6.9%** | 0.0% | 28.0% | 83.4% |
| Infiltration - Dropbox Download | 68 | **14.7%** | 1.5% | 7.4% | 7.4% |
| Infiltration - NMAP Portscan | 40,277 | **0.0%** | 0.7% | 8.5% | 16.6% |
| SSH-BruteForce | 79,034 | **0.0%** | 1.3% | 100.0% | 100.0% |
| Web Attack | 236 | **39.4%** | 49.6% | 10.6% | 95.8% |
