# Leave-one-attack-out experiment (validation data only)

Each fold retrains the models without one attack class and scores every row of that class (train and validation; none was used in training). A left-out row can only be flagged as *some* attack. **Baseline**: the primary models, trained on the class, on its validation rows. **Argmax**: predicted class is not BENIGN. **At FPR 0.1%**: score 1 − P(BENIGN) above the threshold giving a 0.1% weighted benign false-positive rate on validation (chosen on validation, so not final). Recall counts rows. The test set was never opened.

## Left-out class: share flagged as an attack

| Left-out class | Rows (all / val) | Model | Baseline, val: as class | Baseline, val: any attack | Left out, all rows: argmax | Left out, all rows: at FPR 0.1% | Left out, all rows: at FPR 1% | Most common predictions |
|---|---:|---|---:|---:|---:|---:|---:|---|
| Botnet Ares | 120,469 / 20,424 | LR | 99.7% | 99.7% | 99.5% | 0.0% | 0.0% | Infiltration - NMAP Portscan 99.5%, BENIGN 0.5% |
| Botnet Ares | 120,469 / 20,424 | RF bal | 100.0% | 100.0% | 0.0% | 99.0% | 100.0% | BENIGN 100.0% |
| Botnet Ares | 120,469 / 20,424 | RF unw | 100.0% | 100.0% | 0.0% | 99.2% | 100.0% | BENIGN 100.0% |
| DDoS-HOIC | 900,734 / 143,128 | LR | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% | BENIGN 100.0%, DDoS-LOIC-HTTP 0.0% |
| DDoS-HOIC | 900,734 / 143,128 | RF bal | 98.8% | 98.8% | 0.0% | 100.0% | 100.0% | BENIGN 100.0% |
| DDoS-HOIC | 900,734 / 143,128 | RF unw | 98.8% | 98.8% | 0.0% | 100.0% | 100.0% | BENIGN 100.0%, DoS Hulk 0.0% |
| DDoS-LOIC-HTTP | 241,305 / 38,775 | LR | 100.0% | 100.0% | 0.3% | 0.0% | 0.0% | BENIGN 99.7%, Infiltration - Dropbox Download 0.1% |
| DDoS-LOIC-HTTP | 241,305 / 38,775 | RF bal | 100.0% | 100.0% | 0.0% | 48.4% | 100.0% | BENIGN 100.0% |
| DDoS-LOIC-HTTP | 241,305 / 38,775 | RF unw | 100.0% | 100.0% | 0.0% | 0.8% | 100.0% | BENIGN 100.0% |
| DDoS-LOIC-UDP | 2,028 / 259 | LR | 100.0% | 100.0% | 97.7% | 97.7% | 97.7% | DoS Hulk 97.7%, BENIGN 2.3% |
| DDoS-LOIC-UDP | 2,028 / 259 | RF bal | 100.0% | 100.0% | 0.0% | 100.0% | 100.0% | BENIGN 100.0% |
| DDoS-LOIC-UDP | 2,028 / 259 | RF unw | 100.0% | 100.0% | 0.0% | 100.0% | 100.0% | BENIGN 100.0% |
| DoS GoldenEye | 18,138 / 2,346 | LR | 100.0% | 100.0% | 75.6% | 30.6% | 71.5% | DoS Hulk 59.3%, BENIGN 24.4% |
| DoS GoldenEye | 18,138 / 2,346 | RF bal | 100.0% | 100.0% | 0.3% | 100.0% | 100.0% | BENIGN 99.7%, DoS Hulk 0.3% |
| DoS GoldenEye | 18,138 / 2,346 | RF unw | 100.0% | 100.0% | 0.1% | 100.0% | 100.0% | BENIGN 99.9%, DoS Hulk 0.1% |
| DoS Hulk | 1,394,911 / 132,699 | LR | 100.0% | 100.0% | 99.6% | 0.1% | 99.6% | DoS GoldenEye 99.6%, BENIGN 0.4% |
| DoS Hulk | 1,394,911 / 132,699 | RF bal | 100.0% | 100.0% | 0.0% | 100.0% | 100.0% | BENIGN 100.0%, DoS GoldenEye 0.0% |
| DoS Hulk | 1,394,911 / 132,699 | RF unw | 100.0% | 100.0% | 0.6% | 100.0% | 100.0% | BENIGN 99.4%, DDoS-HOIC 0.6% |
| DoS Slowloris | 7,031 / 1,088 | LR | 99.4% | 99.4% | 7.1% | 3.6% | 6.1% | BENIGN 92.9%, DoS GoldenEye 4.0% |
| DoS Slowloris | 7,031 / 1,088 | RF bal | 100.0% | 100.0% | 0.0% | 100.0% | 100.0% | BENIGN 100.0% |
| DoS Slowloris | 7,031 / 1,088 | RF unw | 99.9% | 99.9% | 50.8% | 100.0% | 100.0% | DoS GoldenEye 50.8%, BENIGN 49.2% |
| Infiltration - Communication Victim Attacker | 175 / 31 | LR | 96.8% | 96.8% | 0.0% | 0.0% | 0.0% | BENIGN 100.0% |
| Infiltration - Communication Victim Attacker | 175 / 31 | RF bal | 87.1% | 87.1% | 0.0% | 19.4% | 28.0% | BENIGN 100.0% |
| Infiltration - Communication Victim Attacker | 175 / 31 | RF unw | 87.1% | 87.1% | 0.0% | 4.0% | 83.4% | BENIGN 100.0% |
| Infiltration - Dropbox Download | 68 / 7 | LR | 100.0% | 100.0% | 1.5% | 1.5% | 1.5% | BENIGN 98.5%, Web Attack 1.5% |
| Infiltration - Dropbox Download | 68 / 7 | RF bal | 71.4% | 71.4% | 0.0% | 0.0% | 7.4% | BENIGN 100.0% |
| Infiltration - Dropbox Download | 68 / 7 | RF unw | 71.4% | 71.4% | 0.0% | 4.4% | 7.4% | BENIGN 100.0% |
| Infiltration - NMAP Portscan | 40,277 / 4,193 | LR | 98.3% | 98.3% | 0.9% | 0.4% | 0.7% | BENIGN 99.1%, Botnet Ares 0.4% |
| Infiltration - NMAP Portscan | 40,277 / 4,193 | RF bal | 100.0% | 100.0% | 0.0% | 0.9% | 8.5% | BENIGN 100.0% |
| Infiltration - NMAP Portscan | 40,277 / 4,193 | RF unw | 100.0% | 100.0% | 0.0% | 6.8% | 16.6% | BENIGN 100.0% |
| SSH-BruteForce | 79,034 / 13,096 | LR | 100.0% | 100.0% | 100.0% | 0.0% | 1.3% | Infiltration - Dropbox Download 100.0% |
| SSH-BruteForce | 79,034 / 13,096 | RF bal | 100.0% | 100.0% | 0.0% | 0.0% | 100.0% | BENIGN 100.0% |
| SSH-BruteForce | 79,034 / 13,096 | RF unw | 100.0% | 100.0% | 0.0% | 1.1% | 100.0% | BENIGN 100.0% |
| Web Attack | 236 / 34 | LR | 100.0% | 100.0% | 53.4% | 1.7% | 49.6% | Infiltration - Dropbox Download 50.4%, BENIGN 46.6% |
| Web Attack | 236 / 34 | RF bal | 100.0% | 100.0% | 0.0% | 8.5% | 10.6% | BENIGN 100.0% |
| Web Attack | 236 / 34 | RF unw | 100.0% | 100.0% | 0.0% | 10.2% | 95.8% | BENIGN 100.0% |

## Other traffic in each fold (validation rows)

Benign false-positive rate (weighted) and recall of the remaining attack classes as any attack, against the primary models on the same rows.

| Left-out class | Model | Benign FPR: baseline | Benign FPR: fold | Other attacks, any-attack recall: baseline | Other attacks: fold |
|---|---|---:|---:|---:|---:|
| Botnet Ares | LR | 8.554% | 8.058% | 100.0% | 100.0% |
| Botnet Ares | RF bal | 0.004% | 0.004% | 99.5% | 99.6% |
| Botnet Ares | RF unw | 0.002% | 0.002% | 99.5% | 99.7% |
| DDoS-HOIC | LR | 8.554% | 8.592% | 99.9% | 99.9% |
| DDoS-HOIC | RF bal | 0.004% | 0.004% | 100.0% | 100.0% |
| DDoS-HOIC | RF unw | 0.002% | 0.001% | 100.0% | 100.0% |
| DDoS-LOIC-HTTP | LR | 8.554% | 8.537% | 100.0% | 100.0% |
| DDoS-LOIC-HTTP | RF bal | 0.004% | 0.006% | 99.5% | 99.5% |
| DDoS-LOIC-HTTP | RF unw | 0.002% | 0.002% | 99.5% | 98.7% |
| DDoS-LOIC-UDP | LR | 8.554% | 7.674% | 100.0% | 100.0% |
| DDoS-LOIC-UDP | RF bal | 0.004% | 0.006% | 99.5% | 98.3% |
| DDoS-LOIC-UDP | RF unw | 0.002% | 0.002% | 99.5% | 99.0% |
| DoS GoldenEye | LR | 8.554% | 8.717% | 100.0% | 100.0% |
| DoS GoldenEye | RF bal | 0.004% | 0.004% | 99.5% | 99.5% |
| DoS GoldenEye | RF unw | 0.002% | 0.001% | 99.5% | 98.8% |
| DoS Hulk | LR | 8.554% | 9.331% | 99.9% | 99.9% |
| DoS Hulk | RF bal | 0.004% | 0.005% | 99.2% | 97.3% |
| DoS Hulk | RF unw | 0.002% | 0.002% | 99.2% | 95.9% |
| DoS Slowloris | LR | 8.554% | 8.912% | 100.0% | 100.0% |
| DoS Slowloris | RF bal | 0.004% | 0.006% | 99.5% | 99.5% |
| DoS Slowloris | RF unw | 0.002% | 0.002% | 99.5% | 98.7% |
| Infiltration - Communication Victim Attacker | LR | 8.554% | 8.626% | 100.0% | 100.0% |
| Infiltration - Communication Victim Attacker | RF bal | 0.004% | 0.003% | 99.5% | 99.5% |
| Infiltration - Communication Victim Attacker | RF unw | 0.002% | 0.002% | 99.5% | 99.0% |
| Infiltration - Dropbox Download | LR | 8.554% | 3.316% | 100.0% | 100.0% |
| Infiltration - Dropbox Download | RF bal | 0.004% | 0.006% | 99.5% | 99.0% |
| Infiltration - Dropbox Download | RF unw | 0.002% | 0.002% | 99.5% | 98.2% |
| Infiltration - NMAP Portscan | LR | 8.554% | 4.885% | 100.0% | 100.0% |
| Infiltration - NMAP Portscan | RF bal | 0.004% | 0.000% | 99.5% | 98.5% |
| Infiltration - NMAP Portscan | RF unw | 0.002% | 0.000% | 99.5% | 99.5% |
| SSH-BruteForce | LR | 8.554% | 9.307% | 100.0% | 100.0% |
| SSH-BruteForce | RF bal | 0.004% | 0.004% | 99.5% | 99.5% |
| SSH-BruteForce | RF unw | 0.002% | 0.002% | 99.5% | 98.2% |
| Web Attack | LR | 8.554% | 9.009% | 100.0% | 100.0% |
| Web Attack | RF bal | 0.004% | 0.004% | 99.5% | 99.5% |
| Web Attack | RF unw | 0.002% | 0.002% | 99.5% | 99.3% |
