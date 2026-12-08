# Identifier-shortcut checks, precision–recall by threshold, top features

Train and validation only, except test columns read from `results/test_evaluation/metrics.json` (the test set was not opened again). Precision and false-positive rate are weighted; recall counts rows.

## 1. Identifier columns

- Raw columns that are not model inputs: id, Flow ID, Src IP, Src Port, Dst IP, Timestamp, Label, Attempted Category.
- Identifier-like feature names: original none, host none.
- Port features: Dst Port (no source port).
- The host features are counts and ratios computed per source IP; the IP value itself is not a feature.

## 2. Forests trained on suspect columns only (validation)

50 trees, class-balanced. Compare with the full original-feature forest (macro-F1 0.977).

| Columns | Macro-F1 | Attack recall | Benign FPR | BENIGN | Botnet Ares | DDoS-HOIC | DDoS-LOIC-HTTP | DDoS-LOIC-UDP | DoS GoldenEye | DoS Hulk | DoS Slowloris | Inf. Communication Victim Attacker | Inf. Dropbox Download | Inf. NMAP Portscan | SSH-BruteForce | Web Attack |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dst Port only | 0.280 | 99.9% | 40.09% | 0.75 | 0.99 | 0.00 | 0.07 | 0.00 | 0.00 | 0.00 | 0.00 | 0.91 | 0.00 | 0.09 | 0.83 | 0.00 |
| Protocol + Dst Port | 0.356 | 100.0% | 40.24% | 0.75 | 0.99 | 0.00 | 0.07 | 1.00 | 0.00 | 0.00 | 0.00 | 0.91 | 0.00 | 0.08 | 0.83 | 0.00 |
| Init window sizes only | 0.471 | 99.9% | 19.89% | 0.89 | 0.83 | 1.00 | 1.00 | 0.00 | 0.06 | 0.60 | 0.37 | 0.05 | 0.00 | 0.32 | 1.00 | 0.01 |
| Dst Port + init window sizes | 0.683 | 100.0% | 0.58% | 1.00 | 1.00 | 1.00 | 1.00 | 0.93 | 0.06 | 0.60 | 0.89 | 0.98 | 0.00 | 0.42 | 1.00 | 0.01 |

## 3. Precision and recall by threshold

Frozen thresholds were chosen on validation; test is the single evaluation.

| Model | Threshold | Val precision | Val recall | Val FPR | Test precision | Test recall | Test FPR |
|---|---|---:|---:|---:|---:|---:|---:|
| original LR | argmax | 40.25% | 99.96% | 8.554% | 42.19% | 99.89% | 7.916% |
| original LR | 0.1% (frozen) | 98.11% | 89.79% | 0.100% | 96.54% | 89.53% | 0.186% |
| original LR | 1% (frozen) | 85.21% | 99.90% | 1.000% | 84.20% | 99.75% | 1.082% |
| original RF bal | argmax | 99.93% | 99.52% | 0.004% | 99.97% | 99.10% | 0.002% |
| original RF bal | 0.1% (frozen) | 98.31% | 100.00% | 0.099% | 96.60% | 99.95% | 0.203% |
| original RF bal | 1% (frozen) | 87.89% | 100.00% | 0.794% | 90.70% | 100.00% | 0.593% |
| original RF unw | argmax | 99.96% | 99.52% | 0.002% | 99.97% | 99.04% | 0.002% |
| original RF unw | 0.1% (frozen) | 98.69% | 100.00% | 0.077% | 96.03% | 100.00% | 0.239% |
| original RF unw | 1% (frozen) | 89.27% | 100.00% | 0.693% | 91.20% | 100.00% | 0.558% |
| host LR | argmax | 79.37% | 99.98% | 1.498% | 79.01% | 99.92% | 1.535% |
| host LR | 0.1% (frozen) | 98.30% | 99.92% | 0.100% | 96.75% | 98.94% | 0.192% |
| host LR | 1% (frozen) | 85.22% | 99.98% | 1.000% | 84.27% | 99.91% | 1.078% |
| host RF bal | argmax | 99.98% | 99.76% | 0.001% | 100.00% | 99.50% | 0.000% |
| host RF bal | 0.1% (frozen) | 98.68% | 100.00% | 0.077% | 99.45% | 99.92% | 0.032% |
| host RF bal | 1% (frozen) | 86.62% | 100.00% | 0.890% | 92.77% | 100.00% | 0.451% |
| host RF unw | argmax | 100.00% | 99.96% | 0.000% | 100.00% | 99.82% | 0.000% |
| host RF unw | 0.1% (frozen) | 99.29% | 100.00% | 0.041% | 98.42% | 100.00% | 0.093% |
| host RF unw | 1% (frozen) | 85.81% | 100.00% | 0.953% | 90.59% | 100.00% | 0.601% |
| combined RF bal | 0.1% (frozen) | 98.36% | 100.00% | 0.096% | 97.55% | 99.95% | 0.145% |
| combined RF bal | 1% (frozen) | 85.38% | 100.00% | 0.987% | 91.87% | 100.00% | 0.512% |
| combined RF unw | 0.1% (frozen) | 98.47% | 100.00% | 0.090% | 97.09% | 100.00% | 0.173% |
| combined RF unw | 1% (frozen) | 86.75% | 100.00% | 0.881% | 92.52% | 100.00% | 0.467% |

### Score-cutoff sweep, validation (attack if 1 − P(BENIGN) > cutoff)

| Model | > 0.05 | > 0.1 | > 0.3 | > 0.5 | > 0.7 | > 0.9 | > 0.99 |
|---|---|---|---|---|---|---|---|
| original LR | P 20.9% / R 99.98% | P 26.9% / R 99.97% | P 31.7% / R 99.97% | P 38.8% / R 99.96% | P 54.8% / R 99.95% | P 69.1% / R 99.92% | P 89.1% / R 99.60% |
| original RF bal | P 90.5% / R 100.00% | P 98.6% / R 100.00% | P 99.7% / R 100.00% | P 99.9% / R 99.65% | P 100.0% / R 97.62% | P 100.0% / R 96.71% | P 100.0% / R 94.83% |
| original RF unw | P 95.5% / R 100.00% | P 99.3% / R 100.00% | P 99.9% / R 100.00% | P 99.9% / R 99.76% | P 100.0% / R 98.43% | P 100.0% / R 96.76% | P 100.0% / R 94.87% |
| host LR | P 57.3% / R 99.98% | P 62.7% / R 99.98% | P 73.2% / R 99.98% | P 79.3% / R 99.98% | P 84.8% / R 99.98% | P 90.8% / R 99.97% | P 96.4% / R 99.97% |
| host RF bal | P 87.4% / R 100.00% | P 89.8% / R 100.00% | P 97.5% / R 100.00% | P 100.0% / R 99.90% | P 100.0% / R 97.50% | P 100.0% / R 96.67% | P 100.0% / R 92.18% |
| host RF unw | P 88.5% / R 100.00% | P 89.5% / R 100.00% | P 99.9% / R 100.00% | P 100.0% / R 100.00% | P 100.0% / R 99.77% | P 100.0% / R 96.85% | P 100.0% / R 89.53% |

## 4. Top 5 features

Permutation: drop in macro-F1 when one feature is shuffled, on a validation sample of up to 5,000 rows per class, mean of 3 shuffles. Impurity: the forest's own split importance (biased toward features with many distinct values).

| Model | Permutation top 5 (macro-F1 drop) | Impurity top 5 |
|---|---|---|
| original LR | Fwd Seg Size Min (0.198), Dst Port (0.161), Fwd IAT Std (0.138), FWD Init Win Bytes (0.133), Bwd IAT Total (0.125) | n/a |
| original RF bal | Dst Port (0.093), FWD Init Win Bytes (0.066), Fwd Seg Size Min (0.058), Down/Up Ratio (0.051), Total TCP Flow Time (0.046) | Dst Port (0.060), FWD Init Win Bytes (0.046), Fwd Seg Size Min (0.043), Bwd Packet Length Max (0.033), Total Length of Bwd Packet (0.030) |
| original RF unw | Dst Port (0.044), FWD Init Win Bytes (0.029), PSH Flag Count (0.019), Fwd PSH Flags (0.018), Flow Bytes/s (0.013) | Fwd Seg Size Min (0.093), FWD Init Win Bytes (0.080), Fwd Header Length (0.056), Dst Port (0.053), Flow Bytes/s (0.041) |
| host LR | Fwd Seg Size Min (0.139), src_unique_dst_port_60s (0.129), FWD Init Win Bytes (0.108), src_pcr_60s (0.104), Fwd IAT Mean (0.096) | n/a |
| host RF bal | src_unique_dst_port_60s (0.072), Dst Port (0.070), FWD Init Win Bytes (0.035), dst_unique_src_60s (0.021), Fwd PSH Flags (0.019) | Dst Port (0.062), FWD Init Win Bytes (0.049), pair_flows_60s (0.049), src_pcr_60s (0.046), src_flows_60s (0.046) |
| host RF unw | Fwd Act Data Pkts (0.022), Fwd Seg Size Min (0.020), Total TCP Flow Time (0.015), FWD Init Win Bytes (0.013), Dst Port (0.012) | pair_flows_60s (0.135), src_flows_60s (0.094), FWD Init Win Bytes (0.083), Fwd Seg Size Min (0.060), pair_fwd_bytes_std_60s (0.035) |
