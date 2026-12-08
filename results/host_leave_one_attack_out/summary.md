# Leave-one-attack-out experiment (validation data only)

Each fold retrains the models without one attack class and scores every row of that class (train and validation; none was used in training). A left-out row can only be flagged as *some* attack. **Baseline**: the primary models, trained on the class, on its validation rows. **Argmax**: predicted class is not BENIGN. **At FPR 0.1%**: score 1 − P(BENIGN) above the threshold giving a 0.1% weighted benign false-positive rate on validation (chosen on validation, so not final). Recall counts rows. The test set was never opened.

## Left-out class: share flagged as an attack

| Left-out class | Rows (all / val) | Model | Baseline, val: as class | Baseline, val: any attack | Left out, all rows: argmax | Left out, all rows: at FPR 0.1% | Left out, all rows: at FPR 1% | Most common predictions |
|---|---:|---|---:|---:|---:|---:|---:|---|
| Botnet Ares | 120,469 / 20,424 | LR | 99.7% | 99.7% | 0.1% | 0.0% | 0.0% | BENIGN 99.9%, Infiltration - NMAP Portscan 0.1% |
| Botnet Ares | 120,469 / 20,424 | RF bal | 100.0% | 100.0% | 0.0% | 0.0% | 100.0% | BENIGN 100.0% |
| Botnet Ares | 120,469 / 20,424 | RF unw | 100.0% | 100.0% | 0.0% | 47.4% | 100.0% | BENIGN 100.0% |
| DDoS-HOIC | 900,734 / 143,128 | LR | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% | BENIGN 100.0%, DDoS-LOIC-HTTP 0.0% |
| DDoS-HOIC | 900,734 / 143,128 | RF bal | 99.4% | 99.4% | 63.5% | 99.9% | 100.0% | DoS Hulk 63.5%, BENIGN 36.5% |
| DDoS-HOIC | 900,734 / 143,128 | RF unw | 99.9% | 99.9% | 99.2% | 100.0% | 100.0% | DoS Hulk 99.2%, BENIGN 0.8% |
| DDoS-LOIC-HTTP | 241,305 / 38,775 | LR | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% | BENIGN 100.0% |
| DDoS-LOIC-HTTP | 241,305 / 38,775 | RF bal | 100.0% | 100.0% | 0.0% | 0.0% | 100.0% | BENIGN 100.0% |
| DDoS-LOIC-HTTP | 241,305 / 38,775 | RF unw | 100.0% | 100.0% | 0.0% | 0.0% | 100.0% | BENIGN 100.0% |
| DDoS-LOIC-UDP | 2,028 / 259 | LR | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | DoS Hulk 100.0% |
| DDoS-LOIC-UDP | 2,028 / 259 | RF bal | 100.0% | 100.0% | 0.0% | 0.0% | 100.0% | BENIGN 100.0% |
| DDoS-LOIC-UDP | 2,028 / 259 | RF unw | 100.0% | 100.0% | 0.0% | 15.7% | 100.0% | BENIGN 100.0% |
| DoS GoldenEye | 18,138 / 2,346 | LR | 100.0% | 100.0% | 7.1% | 0.5% | 2.2% | BENIGN 92.9%, DoS Slowloris 6.9% |
| DoS GoldenEye | 18,138 / 2,346 | RF bal | 100.0% | 100.0% | 1.4% | 93.4% | 100.0% | BENIGN 98.6%, DoS Hulk 1.4% |
| DoS GoldenEye | 18,138 / 2,346 | RF unw | 100.0% | 100.0% | 0.9% | 100.0% | 100.0% | BENIGN 99.1%, DoS Hulk 0.9% |
| DoS Hulk | 1,394,911 / 132,699 | LR | 100.0% | 100.0% | 100.0% | 0.0% | 100.0% | DDoS-HOIC 99.5%, DoS GoldenEye 0.4% |
| DoS Hulk | 1,394,911 / 132,699 | RF bal | 100.0% | 100.0% | 0.1% | 100.0% | 100.0% | BENIGN 99.9%, DoS GoldenEye 0.0% |
| DoS Hulk | 1,394,911 / 132,699 | RF unw | 100.0% | 100.0% | 79.5% | 100.0% | 100.0% | DDoS-HOIC 79.0%, BENIGN 20.5% |
| DoS Slowloris | 7,031 / 1,088 | LR | 99.4% | 99.4% | 4.4% | 3.5% | 4.1% | BENIGN 95.6%, DoS GoldenEye 3.7% |
| DoS Slowloris | 7,031 / 1,088 | RF bal | 100.0% | 100.0% | 0.0% | 50.7% | 100.0% | BENIGN 100.0% |
| DoS Slowloris | 7,031 / 1,088 | RF unw | 100.0% | 100.0% | 3.9% | 61.0% | 100.0% | BENIGN 96.1%, DoS GoldenEye 3.9% |
| Infiltration - Communication Victim Attacker | 175 / 31 | LR | 93.5% | 93.5% | 1.1% | 0.6% | 1.1% | BENIGN 98.9%, Infiltration - NMAP Portscan 1.1% |
| Infiltration - Communication Victim Attacker | 175 / 31 | RF bal | 87.1% | 87.1% | 0.0% | 0.0% | 76.6% | BENIGN 100.0% |
| Infiltration - Communication Victim Attacker | 175 / 31 | RF unw | 80.6% | 80.6% | 0.0% | 0.0% | 86.9% | BENIGN 100.0% |
| Infiltration - Dropbox Download | 68 / 7 | LR | 100.0% | 100.0% | 33.8% | 27.9% | 36.8% | BENIGN 66.2%, Web Attack 29.4% |
| Infiltration - Dropbox Download | 68 / 7 | RF bal | 14.3% | 14.3% | 0.0% | 0.0% | 19.1% | BENIGN 100.0% |
| Infiltration - Dropbox Download | 68 / 7 | RF unw | 71.4% | 71.4% | 0.0% | 0.0% | 22.1% | BENIGN 100.0% |
| Infiltration - NMAP Portscan | 40,277 / 4,193 | LR | 100.0% | 100.0% | 71.6% | 70.6% | 71.5% | Infiltration - Dropbox Download 60.3%, BENIGN 28.4% |
| Infiltration - NMAP Portscan | 40,277 / 4,193 | RF bal | 100.0% | 100.0% | 0.0% | 0.0% | 60.2% | BENIGN 100.0% |
| Infiltration - NMAP Portscan | 40,277 / 4,193 | RF unw | 100.0% | 100.0% | 0.0% | 0.1% | 73.8% | BENIGN 100.0% |
| SSH-BruteForce | 79,034 / 13,096 | LR | 100.0% | 100.0% | 99.9% | 0.0% | 99.9% | Web Attack 99.9%, BENIGN 0.1% |
| SSH-BruteForce | 79,034 / 13,096 | RF bal | 100.0% | 100.0% | 0.0% | 93.4% | 100.0% | BENIGN 100.0% |
| SSH-BruteForce | 79,034 / 13,096 | RF unw | 100.0% | 100.0% | 0.0% | 99.7% | 100.0% | BENIGN 100.0% |
| Web Attack | 236 / 34 | LR | 100.0% | 100.0% | 5.5% | 1.3% | 5.5% | BENIGN 94.5%, Infiltration - Dropbox Download 2.1% |
| Web Attack | 236 / 34 | RF bal | 100.0% | 100.0% | 0.0% | 0.0% | 97.5% | BENIGN 100.0% |
| Web Attack | 236 / 34 | RF unw | 100.0% | 100.0% | 0.0% | 0.0% | 97.5% | BENIGN 100.0% |

## Other traffic in each fold (validation rows)

Benign false-positive rate (weighted) and recall of the remaining attack classes as any attack, against the primary models on the same rows.

| Left-out class | Model | Benign FPR: baseline | Benign FPR: fold | Other attacks, any-attack recall: baseline | Other attacks: fold |
|---|---|---:|---:|---:|---:|
| Botnet Ares | LR | 1.498% | 1.467% | 100.0% | 100.0% |
| Botnet Ares | RF bal | 0.001% | 0.000% | 99.7% | 99.7% |
| Botnet Ares | RF unw | 0.000% | 0.000% | 100.0% | 99.9% |
| DDoS-HOIC | LR | 1.498% | 1.533% | 100.0% | 100.0% |
| DDoS-HOIC | RF bal | 0.001% | 0.001% | 100.0% | 100.0% |
| DDoS-HOIC | RF unw | 0.000% | 0.001% | 100.0% | 100.0% |
| DDoS-LOIC-HTTP | LR | 1.498% | 1.407% | 100.0% | 100.0% |
| DDoS-LOIC-HTTP | RF bal | 0.001% | 0.000% | 99.7% | 99.7% |
| DDoS-LOIC-HTTP | RF unw | 0.000% | 0.001% | 100.0% | 100.0% |
| DDoS-LOIC-UDP | LR | 1.498% | 1.524% | 100.0% | 100.0% |
| DDoS-LOIC-UDP | RF bal | 0.001% | 0.000% | 99.8% | 99.6% |
| DDoS-LOIC-UDP | RF unw | 0.000% | 0.001% | 100.0% | 100.0% |
| DoS GoldenEye | LR | 1.498% | 1.416% | 100.0% | 100.0% |
| DoS GoldenEye | RF bal | 0.001% | 0.000% | 99.8% | 99.7% |
| DoS GoldenEye | RF unw | 0.000% | 0.000% | 100.0% | 100.0% |
| DoS Hulk | LR | 1.498% | 2.211% | 100.0% | 100.0% |
| DoS Hulk | RF bal | 0.001% | 0.000% | 99.6% | 99.8% |
| DoS Hulk | RF unw | 0.000% | 0.001% | 99.9% | 99.9% |
| DoS Slowloris | LR | 1.498% | 1.364% | 100.0% | 100.0% |
| DoS Slowloris | RF bal | 0.001% | 0.001% | 99.8% | 99.7% |
| DoS Slowloris | RF unw | 0.000% | 0.000% | 100.0% | 99.9% |
| Infiltration - Communication Victim Attacker | LR | 1.498% | 1.427% | 100.0% | 100.0% |
| Infiltration - Communication Victim Attacker | RF bal | 0.001% | 0.001% | 99.8% | 99.8% |
| Infiltration - Communication Victim Attacker | RF unw | 0.000% | 0.001% | 100.0% | 99.8% |
| Infiltration - Dropbox Download | LR | 1.498% | 0.497% | 100.0% | 100.0% |
| Infiltration - Dropbox Download | RF bal | 0.001% | 0.000% | 99.8% | 99.7% |
| Infiltration - Dropbox Download | RF unw | 0.000% | 0.000% | 100.0% | 100.0% |
| Infiltration - NMAP Portscan | LR | 1.498% | 1.126% | 100.0% | 100.0% |
| Infiltration - NMAP Portscan | RF bal | 0.001% | 0.000% | 99.8% | 99.5% |
| Infiltration - NMAP Portscan | RF unw | 0.000% | 0.000% | 100.0% | 99.8% |
| SSH-BruteForce | LR | 1.498% | 1.550% | 100.0% | 100.0% |
| SSH-BruteForce | RF bal | 0.001% | 0.000% | 99.7% | 99.9% |
| SSH-BruteForce | RF unw | 0.000% | 0.001% | 100.0% | 100.0% |
| Web Attack | LR | 1.498% | 1.413% | 100.0% | 100.0% |
| Web Attack | RF bal | 0.001% | 0.000% | 99.8% | 99.7% |
| Web Attack | RF unw | 0.000% | 0.000% | 100.0% | 99.9% |

## Benign false-positive rate without hosts that also attack (validation rows)

Fold models. **All**: every benign row. **Untagged**: without benign flows whose source IP sends attack flows that day (110 rows). Thresholds come from all benign rows.

| Left-out class | Model | Argmax: all | Argmax: untagged | FPR 0.1%: all | FPR 0.1%: untagged | FPR 1%: all | FPR 1%: untagged |
|---|---|---:|---:|---:|---:|---:|---:|
| Botnet Ares | LR | 1.467% | 1.465% | 0.100% | 0.098% | 1.000% | 0.999% |
| Botnet Ares | RF bal | 0.000% | 0.000% | 0.037% | 0.037% | 0.954% | 0.951% |
| Botnet Ares | RF unw | 0.000% | 0.000% | 0.081% | 0.081% | 0.921% | 0.919% |
| DDoS-HOIC | LR | 1.533% | 1.532% | 0.100% | 0.099% | 1.000% | 0.999% |
| DDoS-HOIC | RF bal | 0.001% | 0.001% | 0.066% | 0.066% | 0.885% | 0.883% |
| DDoS-HOIC | RF unw | 0.001% | 0.001% | 0.054% | 0.054% | 0.951% | 0.947% |
| DDoS-LOIC-HTTP | LR | 1.407% | 1.406% | 0.100% | 0.099% | 1.000% | 0.999% |
| DDoS-LOIC-HTTP | RF bal | 0.000% | 0.000% | 0.097% | 0.097% | 0.964% | 0.960% |
| DDoS-LOIC-HTTP | RF unw | 0.001% | 0.001% | 0.035% | 0.035% | 0.949% | 0.946% |
| DDoS-LOIC-UDP | LR | 1.524% | 1.523% | 0.100% | 0.099% | 1.000% | 0.999% |
| DDoS-LOIC-UDP | RF bal | 0.000% | 0.000% | 0.079% | 0.079% | 0.968% | 0.965% |
| DDoS-LOIC-UDP | RF unw | 0.001% | 0.001% | 0.096% | 0.096% | 0.944% | 0.942% |
| DoS GoldenEye | LR | 1.416% | 1.414% | 0.100% | 0.099% | 1.000% | 0.999% |
| DoS GoldenEye | RF bal | 0.000% | 0.000% | 0.075% | 0.075% | 0.952% | 0.948% |
| DoS GoldenEye | RF unw | 0.000% | 0.000% | 0.084% | 0.084% | 0.919% | 0.917% |
| DoS Hulk | LR | 2.211% | 2.209% | 0.000% | 0.000% | 1.000% | 0.999% |
| DoS Hulk | RF bal | 0.000% | 0.000% | 0.062% | 0.062% | 0.957% | 0.953% |
| DoS Hulk | RF unw | 0.001% | 0.001% | 0.051% | 0.051% | 0.933% | 0.930% |
| DoS Slowloris | LR | 1.364% | 1.362% | 0.100% | 0.099% | 1.000% | 0.999% |
| DoS Slowloris | RF bal | 0.001% | 0.001% | 0.017% | 0.017% | 0.981% | 0.979% |
| DoS Slowloris | RF unw | 0.000% | 0.000% | 0.078% | 0.078% | 0.957% | 0.953% |
| Infiltration - Communication Victim Attacker | LR | 1.427% | 1.426% | 0.100% | 0.100% | 1.000% | 0.999% |
| Infiltration - Communication Victim Attacker | RF bal | 0.001% | 0.001% | 0.068% | 0.068% | 0.970% | 0.968% |
| Infiltration - Communication Victim Attacker | RF unw | 0.001% | 0.001% | 0.050% | 0.050% | 0.937% | 0.934% |
| Infiltration - Dropbox Download | LR | 0.497% | 0.496% | 0.100% | 0.099% | 1.000% | 0.998% |
| Infiltration - Dropbox Download | RF bal | 0.000% | 0.000% | 0.054% | 0.053% | 0.885% | 0.882% |
| Infiltration - Dropbox Download | RF unw | 0.000% | 0.000% | 0.066% | 0.066% | 0.903% | 0.900% |
| Infiltration - NMAP Portscan | LR | 1.126% | 1.125% | 0.100% | 0.099% | 1.000% | 0.999% |
| Infiltration - NMAP Portscan | RF bal | 0.000% | 0.000% | 0.052% | 0.051% | 0.918% | 0.915% |
| Infiltration - NMAP Portscan | RF unw | 0.000% | 0.000% | 0.047% | 0.047% | 0.833% | 0.831% |
| SSH-BruteForce | LR | 1.550% | 1.549% | 0.100% | 0.099% | 1.000% | 0.999% |
| SSH-BruteForce | RF bal | 0.000% | 0.000% | 0.061% | 0.061% | 0.970% | 0.966% |
| SSH-BruteForce | RF unw | 0.001% | 0.001% | 0.096% | 0.096% | 0.950% | 0.946% |
| Web Attack | LR | 1.413% | 1.411% | 0.100% | 0.099% | 1.000% | 0.999% |
| Web Attack | RF bal | 0.000% | 0.000% | 0.069% | 0.069% | 0.946% | 0.942% |
| Web Attack | RF unw | 0.000% | 0.000% | 0.066% | 0.066% | 0.928% | 0.925% |
