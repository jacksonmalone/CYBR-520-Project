# Combined detector: original-feature and host-feature forests (validation data only)

Both forests of each type were trained without the left-out class. **Combined** flags a flow if either forest's score 1 − P(BENIGN) exceeds its threshold; both thresholds sit at the same per-forest benign false-positive rate *q*, the largest for which the combined rate on validation stays within the target. Recall counts every row of the left-out class. Thresholds are chosen on validation, so the rates are not final. The test set was never opened.

## Recall at a 0.1% combined benign false-positive rate

| Left-out class | Rows | Forest | Original alone | Host alone | **Combined** | Per-forest *q* | Combined FPR (untagged) |
|---|---:|---|---:|---:|---:|---:|---:|
| Botnet Ares | 120,469 | RF bal | 99.0% | 0.0% | **97.9%** | 0.075% | 0.097% (0.097%) |
| Botnet Ares | 120,469 | RF unw | 99.2% | 47.4% | **99.2%** | 0.081% | 0.096% (0.096%) |
| DDoS-HOIC | 900,734 | RF bal | 100.0% | 99.9% | **100.0%** | 0.066% | 0.061% (0.060%) |
| DDoS-HOIC | 900,734 | RF unw | 100.0% | 100.0% | **100.0%** | 0.054% | 0.080% (0.080%) |
| DDoS-LOIC-HTTP | 241,305 | RF bal | 48.4% | 0.0% | **48.5%** | 0.097% | 0.093% (0.093%) |
| DDoS-LOIC-HTTP | 241,305 | RF unw | 0.8% | 0.0% | **0.8%** | 0.100% | 0.091% (0.090%) |
| DDoS-LOIC-UDP | 2,028 | RF bal | 100.0% | 0.0% | **100.0%** | 0.079% | 0.096% (0.096%) |
| DDoS-LOIC-UDP | 2,028 | RF unw | 100.0% | 15.7% | **100.0%** | 0.096% | 0.094% (0.094%) |
| DoS GoldenEye | 18,138 | RF bal | 100.0% | 93.4% | **100.0%** | 0.055% | 0.096% (0.096%) |
| DoS GoldenEye | 18,138 | RF unw | 100.0% | 100.0% | **100.0%** | 0.084% | 0.082% (0.082%) |
| DoS Hulk | 1,394,911 | RF bal | 100.0% | 100.0% | **100.0%** | 0.062% | 0.078% (0.078%) |
| DoS Hulk | 1,394,911 | RF unw | 100.0% | 100.0% | **100.0%** | 0.057% | 0.098% (0.097%) |
| DoS Slowloris | 7,031 | RF bal | 100.0% | 50.7% | **100.0%** | 0.100% | 0.096% (0.095%) |
| DoS Slowloris | 7,031 | RF unw | 100.0% | 61.0% | **100.0%** | 0.076% | 0.089% (0.089%) |
| Infiltration - Communication Victim Attacker | 175 | RF bal | 19.4% | 0.0% | **2.9%** | 0.068% | 0.092% (0.092%) |
| Infiltration - Communication Victim Attacker | 175 | RF unw | 4.0% | 0.0% | **2.9%** | 0.058% | 0.096% (0.097%) |
| Infiltration - Dropbox Download | 68 | RF bal | 0.0% | 0.0% | **0.0%** | 0.056% | 0.096% (0.096%) |
| Infiltration - Dropbox Download | 68 | RF unw | 4.4% | 0.0% | **4.4%** | 0.066% | 0.090% (0.090%) |
| Infiltration - NMAP Portscan | 40,277 | RF bal | 0.9% | 0.0% | **1.0%** | 0.100% | 0.063% (0.063%) |
| Infiltration - NMAP Portscan | 40,277 | RF unw | 6.8% | 0.1% | **6.8%** | 0.100% | 0.080% (0.080%) |
| SSH-BruteForce | 79,034 | RF bal | 0.0% | 93.4% | **82.5%** | 0.061% | 0.055% (0.055%) |
| SSH-BruteForce | 79,034 | RF unw | 1.1% | 99.7% | **99.7%** | 0.096% | 0.094% (0.094%) |
| Web Attack | 236 | RF bal | 8.5% | 0.0% | **8.5%** | 0.069% | 0.067% (0.067%) |
| Web Attack | 236 | RF unw | 10.2% | 0.0% | **10.2%** | 0.066% | 0.096% (0.096%) |

## Recall at a 1% combined benign false-positive rate

| Left-out class | Rows | Forest | Original alone | Host alone | **Combined** | Per-forest *q* | Combined FPR (untagged) |
|---|---:|---|---:|---:|---:|---:|---:|
| Botnet Ares | 120,469 | RF bal | 100.0% | 100.0% | **100.0%** | 0.772% | 0.981% (0.979%) |
| Botnet Ares | 120,469 | RF unw | 100.0% | 100.0% | **100.0%** | 0.710% | 0.905% (0.903%) |
| DDoS-HOIC | 900,734 | RF bal | 100.0% | 100.0% | **100.0%** | 0.572% | 0.980% (0.979%) |
| DDoS-HOIC | 900,734 | RF unw | 100.0% | 100.0% | **100.0%** | 0.763% | 0.990% (0.987%) |
| DDoS-LOIC-HTTP | 241,305 | RF bal | 100.0% | 100.0% | **100.0%** | 0.785% | 0.993% (0.992%) |
| DDoS-LOIC-HTTP | 241,305 | RF unw | 100.0% | 100.0% | **100.0%** | 0.692% | 0.887% (0.886%) |
| DDoS-LOIC-UDP | 2,028 | RF bal | 100.0% | 100.0% | **100.0%** | 0.780% | 0.976% (0.974%) |
| DDoS-LOIC-UDP | 2,028 | RF unw | 100.0% | 100.0% | **100.0%** | 0.766% | 0.996% (0.993%) |
| DoS GoldenEye | 18,138 | RF bal | 100.0% | 100.0% | **100.0%** | 0.744% | 0.955% (0.953%) |
| DoS GoldenEye | 18,138 | RF unw | 100.0% | 100.0% | **100.0%** | 0.851% | 0.946% (0.943%) |
| DoS Hulk | 1,394,911 | RF bal | 100.0% | 100.0% | **100.0%** | 0.760% | 0.987% (0.984%) |
| DoS Hulk | 1,394,911 | RF unw | 100.0% | 100.0% | **100.0%** | 0.761% | 0.954% (0.952%) |
| DoS Slowloris | 7,031 | RF bal | 100.0% | 100.0% | **100.0%** | 0.764% | 0.936% (0.934%) |
| DoS Slowloris | 7,031 | RF unw | 100.0% | 100.0% | **100.0%** | 0.713% | 0.906% (0.905%) |
| Infiltration - Communication Victim Attacker | 175 | RF bal | 28.0% | 76.6% | **28.6%** | 0.760% | 0.987% (0.985%) |
| Infiltration - Communication Victim Attacker | 175 | RF unw | 83.4% | 86.9% | **36.6%** | 0.755% | 0.904% (0.902%) |
| Infiltration - Dropbox Download | 68 | RF bal | 7.4% | 19.1% | **14.7%** | 0.734% | 0.969% (0.967%) |
| Infiltration - Dropbox Download | 68 | RF unw | 7.4% | 22.1% | **17.6%** | 0.763% | 0.994% (0.991%) |
| Infiltration - NMAP Portscan | 40,277 | RF bal | 8.5% | 60.2% | **22.3%** | 0.918% | 0.990% (0.988%) |
| Infiltration - NMAP Portscan | 40,277 | RF unw | 16.6% | 73.8% | **33.5%** | 0.810% | 0.852% (0.851%) |
| SSH-BruteForce | 79,034 | RF bal | 100.0% | 100.0% | **100.0%** | 0.792% | 0.997% (0.994%) |
| SSH-BruteForce | 79,034 | RF unw | 100.0% | 100.0% | **100.0%** | 0.822% | 0.956% (0.953%) |
| Web Attack | 236 | RF bal | 10.6% | 97.5% | **51.3%** | 0.849% | 0.994% (0.990%) |
| Web Attack | 236 | RF unw | 95.8% | 97.5% | **95.8%** | 0.814% | 0.994% (0.990%) |
