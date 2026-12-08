# Held-out-day experiment (validation data only)

Each fold trains on every other day's training rows and scores the held-out day. **Baseline**: the primary models (trained with that day's training portion) on the day's validation rows. **Held out, val rows**: the fold's models on the same validation rows. **Held out, all rows**: the fold's models on the day's training and validation rows. Recall counts rows; false-positive rate (FPR) is weighted. The test set was never opened.

## Attack classes: recall as the correct class

| Held-out day | Class | Seen in training? | Rows (val / all) | Model | Baseline | Held out, val rows | Held out, all rows | Held out, all rows: flagged as any attack |
|---|---|---|---:|---|---:|---:|---:|---:|
| Tuesday-20-02-2018 | DDoS-LOIC-HTTP | **no** | 38,775 / 241,305 | LR | 100.0% | n/a | n/a | 1.3% |
| Tuesday-20-02-2018 | DDoS-LOIC-UDP | yes | 78 / 636 | LR | 100.0% | 87.2% | 90.6% | 90.6% |
| Tuesday-20-02-2018 | DDoS-LOIC-HTTP | **no** | 38,775 / 241,305 | RF bal | 100.0% | n/a | n/a | 0.0% |
| Tuesday-20-02-2018 | DDoS-LOIC-UDP | yes | 78 / 636 | RF bal | 100.0% | 87.2% | 90.6% | 90.6% |
| Tuesday-20-02-2018 | DDoS-LOIC-HTTP | **no** | 38,775 / 241,305 | RF unw | 100.0% | n/a | n/a | 0.0% |
| Tuesday-20-02-2018 | DDoS-LOIC-UDP | yes | 78 / 636 | RF unw | 100.0% | 87.2% | 90.6% | 90.6% |
| Wednesday-21-02-2018 | DDoS-HOIC | **no** | 143,128 / 900,734 | LR | 100.0% | n/a | n/a | 0.1% |
| Wednesday-21-02-2018 | DDoS-LOIC-UDP | yes | 181 / 1,392 | LR | 100.0% | 100.0% | 100.0% | 100.0% |
| Wednesday-21-02-2018 | DDoS-HOIC | **no** | 143,128 / 900,734 | RF bal | 98.8% | n/a | n/a | 0.0% |
| Wednesday-21-02-2018 | DDoS-LOIC-UDP | yes | 181 / 1,392 | RF bal | 100.0% | 100.0% | 100.0% | 100.0% |
| Wednesday-21-02-2018 | DDoS-HOIC | **no** | 143,128 / 900,734 | RF unw | 98.8% | n/a | n/a | 2.2% |
| Wednesday-21-02-2018 | DDoS-LOIC-UDP | yes | 181 / 1,392 | RF unw | 100.0% | 100.0% | 100.0% | 100.0% |
| Thursday-22-02-2018 | Web Attack | yes | 16 / 105 | LR | 100.0% | 100.0% | 97.1% | 97.1% |
| Thursday-22-02-2018 | Web Attack | yes | 16 / 105 | RF bal | 100.0% | 100.0% | 95.2% | 95.2% |
| Thursday-22-02-2018 | Web Attack | yes | 16 / 105 | RF unw | 100.0% | 93.8% | 90.5% | 90.5% |
| Friday-23-02-2018 | Web Attack | yes | 18 / 131 | LR | 100.0% | 100.0% | 98.5% | 99.2% |
| Friday-23-02-2018 | Web Attack | yes | 18 / 131 | RF bal | 100.0% | 100.0% | 99.2% | 99.2% |
| Friday-23-02-2018 | Web Attack | yes | 18 / 131 | RF unw | 100.0% | 100.0% | 96.2% | 96.2% |
| Wednesday-28-02-2018 | Infiltration - Communication Victim Attacker | yes | 7 / 38 | LR | 100.0% | 100.0% | 86.8% | 100.0% |
| Wednesday-28-02-2018 | Infiltration - Dropbox Download | yes | 1 / 34 | LR | 100.0% | 100.0% | 76.5% | 76.5% |
| Wednesday-28-02-2018 | Infiltration - NMAP Portscan | yes | 2,878 / 24,860 | LR | 98.5% | 98.4% | 97.8% | 97.8% |
| Wednesday-28-02-2018 | Infiltration - Communication Victim Attacker | yes | 7 / 38 | RF bal | 100.0% | 0.0% | 0.0% | 0.0% |
| Wednesday-28-02-2018 | Infiltration - Dropbox Download | yes | 1 / 34 | RF bal | 0.0% | 0.0% | 2.9% | 2.9% |
| Wednesday-28-02-2018 | Infiltration - NMAP Portscan | yes | 2,878 / 24,860 | RF bal | 100.0% | 100.0% | 99.2% | 99.2% |
| Wednesday-28-02-2018 | Infiltration - Communication Victim Attacker | yes | 7 / 38 | RF unw | 100.0% | 0.0% | 0.0% | 0.0% |
| Wednesday-28-02-2018 | Infiltration - Dropbox Download | yes | 1 / 34 | RF unw | 0.0% | 0.0% | 0.0% | 0.0% |
| Wednesday-28-02-2018 | Infiltration - NMAP Portscan | yes | 2,878 / 24,860 | RF unw | 100.0% | 99.9% | 98.6% | 98.6% |
| Thursday-01-03-2018 | Infiltration - Communication Victim Attacker | yes | 24 / 137 | LR | 95.8% | 12.5% | 4.4% | 4.4% |
| Thursday-01-03-2018 | Infiltration - Dropbox Download | yes | 6 / 34 | LR | 100.0% | 66.7% | 55.9% | 55.9% |
| Thursday-01-03-2018 | Infiltration - NMAP Portscan | yes | 1,315 / 15,417 | LR | 98.0% | 98.1% | 97.9% | 97.9% |
| Thursday-01-03-2018 | Infiltration - Communication Victim Attacker | yes | 24 / 137 | RF bal | 83.3% | 0.0% | 0.0% | 0.0% |
| Thursday-01-03-2018 | Infiltration - Dropbox Download | yes | 6 / 34 | RF bal | 83.3% | 0.0% | 8.8% | 8.8% |
| Thursday-01-03-2018 | Infiltration - NMAP Portscan | yes | 1,315 / 15,417 | RF bal | 100.0% | 100.0% | 99.8% | 99.8% |
| Thursday-01-03-2018 | Infiltration - Communication Victim Attacker | yes | 24 / 137 | RF unw | 83.3% | 0.0% | 0.0% | 0.0% |
| Thursday-01-03-2018 | Infiltration - Dropbox Download | yes | 6 / 34 | RF unw | 83.3% | 0.0% | 0.0% | 0.0% |
| Thursday-01-03-2018 | Infiltration - NMAP Portscan | yes | 1,315 / 15,417 | RF unw | 100.0% | 100.0% | 99.8% | 99.8% |

## Benign traffic on the held-out day

| Held-out day | Model | Benign rows (val / all) | FPR baseline | FPR held out, val rows | FPR held out, all rows |
|---|---|---:|---:|---:|---:|
| Tuesday-20-02-2018 | LR | 29,386 / 168,131 | 8.8614% | 9.9707% | 9.3290% |
| Tuesday-20-02-2018 | RF bal | 29,386 / 168,131 | 0.0102% | 0.0102% | 0.0030% |
| Tuesday-20-02-2018 | RF unw | 29,386 / 168,131 | 0.0000% | 0.0034% | 0.0012% |
| Wednesday-21-02-2018 | LR | 29,916 / 171,137 | 9.0086% | 8.5540% | 8.3121% |
| Wednesday-21-02-2018 | RF bal | 29,916 / 171,137 | 0.0067% | 0.0067% | 0.0041% |
| Wednesday-21-02-2018 | RF unw | 29,916 / 171,137 | 0.0033% | 0.0067% | 0.0035% |
| Thursday-22-02-2018 | LR | 31,167 / 177,994 | 9.5646% | 10.2769% | 8.9379% |
| Thursday-22-02-2018 | RF bal | 31,167 / 177,994 | 0.0032% | 0.0032% | 0.0045% |
| Thursday-22-02-2018 | RF unw | 31,167 / 177,994 | 0.0032% | 0.0032% | 0.0039% |
| Friday-23-02-2018 | LR | 30,326 / 173,445 | 9.0450% | 9.7936% | 9.1787% |
| Friday-23-02-2018 | RF bal | 30,326 / 173,445 | 0.0033% | 0.0066% | 0.0052% |
| Friday-23-02-2018 | RF unw | 30,326 / 173,445 | 0.0033% | 0.0033% | 0.0029% |
| Wednesday-28-02-2018 | LR | 34,220 / 196,073 | 6.9462% | 8.0333% | 8.2408% |
| Wednesday-28-02-2018 | RF bal | 34,220 / 196,073 | 0.0000% | 0.0000% | 0.0041% |
| Wednesday-28-02-2018 | RF unw | 34,220 / 196,073 | 0.0000% | 0.0029% | 0.0026% |
| Thursday-01-03-2018 | LR | 34,644 / 198,420 | 7.5626% | 5.3573% | 5.0373% |
| Thursday-01-03-2018 | RF bal | 34,644 / 198,420 | 0.0058% | 0.0115% | 0.0030% |
| Thursday-01-03-2018 | RF unw | 34,644 / 198,420 | 0.0000% | 0.0000% | 0.0005% |

## Attack vs benign, classes seen in training only

| Held-out day | Model | Recall baseline | Recall held out (val) | Recall held out (all) | PR-AUC baseline | PR-AUC held out (all) |
|---|---|---:|---:|---:|---:|---:|
| Tuesday-20-02-2018 | LR | 100.0% | 87.2% | 90.6% | 0.6610 | 0.3353 |
| Tuesday-20-02-2018 | RF bal | 100.0% | 87.2% | 90.6% | 1.0000 | 0.9196 |
| Tuesday-20-02-2018 | RF unw | 100.0% | 87.2% | 90.6% | 1.0000 | 0.9639 |
| Wednesday-21-02-2018 | LR | 100.0% | 100.0% | 100.0% | 0.8190 | 0.8635 |
| Wednesday-21-02-2018 | RF bal | 100.0% | 100.0% | 100.0% | 1.0000 | 0.9856 |
| Wednesday-21-02-2018 | RF unw | 100.0% | 100.0% | 100.0% | 1.0000 | 0.9853 |
| Thursday-22-02-2018 | LR | 100.0% | 100.0% | 97.1% | 0.0397 | 0.0372 |
| Thursday-22-02-2018 | RF bal | 100.0% | 100.0% | 95.2% | 0.4149 | 0.4738 |
| Thursday-22-02-2018 | RF unw | 100.0% | 93.8% | 90.5% | 0.4004 | 0.6094 |
| Friday-23-02-2018 | LR | 100.0% | 100.0% | 99.2% | 0.0450 | 0.0380 |
| Friday-23-02-2018 | RF bal | 100.0% | 100.0% | 99.2% | 0.4737 | 0.9670 |
| Friday-23-02-2018 | RF unw | 100.0% | 100.0% | 96.2% | 0.4737 | 0.9396 |
| Wednesday-28-02-2018 | LR | 98.5% | 98.4% | 97.8% | 0.3720 | 0.4498 |
| Wednesday-28-02-2018 | RF bal | 100.0% | 99.7% | 98.9% | 0.9997 | 0.9989 |
| Wednesday-28-02-2018 | RF unw | 99.9% | 99.6% | 98.4% | 0.9997 | 0.9989 |
| Thursday-01-03-2018 | LR | 98.0% | 96.4% | 97.0% | 0.1391 | 0.3300 |
| Thursday-01-03-2018 | RF bal | 99.6% | 97.8% | 98.7% | 0.9994 | 0.9935 |
| Thursday-01-03-2018 | RF unw | 99.6% | 97.8% | 98.7% | 0.9995 | 0.9974 |

Training rows per class for each fold are in the fold's JSON file.
