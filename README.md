# CYBR 520 Project: Robustness of ML-Based Network Intrusion Detection

Corrected CSE-CIC-IDS2018 flow data.

## Running the pipeline

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python 01_convert.py CSECICIDS2018_improved.zip
python 02_prepare.py                                              # primary split
python 02_prepare.py --gap-seconds 0 --out-dir data/prepared_gap0 # sensitivity
python tests/test_prepare.py                                      # synthetic-data tests
python tests/test_train.py                                        # metric-code tests
```

## Experiments

Every script below except 12 opens only `train.parquet` and `val.parquet`.
`12_evaluate_test.py` (and `10_host_features.py --splits test`) open `test.parquet`, once, after the freeze. Scripts 03, 06, 08, 09, 10, 12 and 13 list their options with `--help`.

| Script | What it does | Output |
|---|---|---|
| `03_train.py` | Trains logistic regression and two Random Forests (class-balanced and unweighted) on 13 classes and scores them on validation. Includes automated leakage checks. | `results/primary/` |
| `03_train.py --ablation <name>` | The same, without the columns listed under `ablations_drop` in `features.json`: `no_dst_port`, `no_init_window` or `no_dst_port_or_init_window`. | `results/ablation_<name>/` |
| `04_compare_ablations.py` | Compares each ablation run with the primary run. | `results/ablation_comparison.md` |
| `05_score_gap0.py` | Sensitivity analysis: scores the primary models, unchanged, on the 0-second gap validation set. Stops unless `train.parquet` is byte-identical in both folders. | `results/sensitivity_gap0/` |
| `06_holdout_day.py` | Held-out-day experiment: holds out each day that shares an attack class with another day, retrains on the other days, and scores the held-out day. | `results/holdout_day/<day>.json` |
| `07_summarize_holdout.py` | Writes the held-out-day tables. | `results/holdout_day/summary.md` |
| `08_leave_one_attack_out.py` | Leave-one-attack-out experiment: retrains without each attack class in turn and measures how often that class is still flagged as an attack. `--summary-only` rewrites the tables without retraining. | `results/leave_one_attack_out/` |
| `09_isolation_forest.py` | Isolation forest trained on benign training rows only; recall per class at 0.1% and 1% benign false-positive rate, compared with the leave-one-attack-out forests. `--transform log` applies a signed log; `--feature-set compact` uses the 13 host-experiment features. | `results/isolation_forest[_log]/` |
| `10_host_features.py` | Builds the 8 per-host 60-second window features from all raw flows and adds them to the prepared rows (train and validation by default; `--splits test` only at the freeze). Tests: `tests/test_host_features.py`. | `data/prepared_host/` |
| `11_combine_detectors.py` | Combines the original-feature and host-feature forests of each leave-one-attack-out fold (flag if either forest flags), using scores saved by `08 --save-scores`. Tests: `tests/test_combine.py`. | `results/combined_detectors/` |
| `12_evaluate_test.py` | `--freeze` fixes the test-set detectors and their validation thresholds before the host test split exists; without options it runs the single test-set evaluation (refuses to run twice). The only script that opens `test.parquet`. | `results/test_evaluation/` |
| `13_feature_checks.py` | Identifier-shortcut checks (which raw columns are not inputs; forests trained on Dst Port and TCP initial window sizes only), precision and recall at every threshold, and the top features by permutation and impurity importance. Reads test numbers from `results/test_evaluation/metrics.json` without reopening the test set. | `results/feature_checks/` |
| `14_figures.py` | Report figures from saved results (no data or model is reloaded): leave-one-attack-out recall, detection curve, validation vs test false-positive rate, suspect-columns-only forests, test confusion matrix, feature importance. | `results/figures/` |
| `15_check_report_numbers.py` | Checks every number in the report's tables and text, and on the slides, against the saved results; prints OK or MISMATCH for each claim and exits 1 if any differ. The report and slides are not in the repo, so their paths are arguments. | prints only |

```bash
python 03_train.py --sample-frac 0.05                             # quick trial
python 03_train.py                                                # primary run
python 03_train.py --ablation no_dst_port                         # repeat per ablation
python 04_compare_ablations.py
python 05_score_gap0.py
python 06_holdout_day.py
python 07_summarize_holdout.py
python 08_leave_one_attack_out.py
python 09_isolation_forest.py
python 09_isolation_forest.py --transform log

# host-feature experiment
python 10_host_features.py
python 03_train.py --data-dir data/prepared_host --out-dir results/host_primary
python 08_leave_one_attack_out.py --data-dir data/prepared_host --primary-dir results/host_primary --out-dir results/host_leave_one_attack_out
python 09_isolation_forest.py --feature-set compact --data-dir data/prepared_host --primary-dir results/host_primary --loao-dir results/host_leave_one_attack_out --out-dir results/host_isolation_forest

# combined detector (forest scores saved, about 45 minutes per run)
python 08_leave_one_attack_out.py --skip-lr --save-scores --out-dir results/leave_one_attack_out_scores
python 08_leave_one_attack_out.py --skip-lr --save-scores --data-dir data/prepared_host --primary-dir results/host_primary --out-dir results/host_leave_one_attack_out_scores
python 11_combine_detectors.py

# test set, once, after the freeze
python 12_evaluate_test.py --freeze
python 10_host_features.py --splits test
python 12_evaluate_test.py
python 13_feature_checks.py
python 14_figures.py
python 15_check_report_numbers.py --report "Final Report.docx" --slides <deck>/project/slides
```

Scripts 05, 06 and 08 compare against the models in `results/primary/models/`,
so run `03_train.py` first. A full run of 03, 06 or 08 peaks at about 10 to
12 GB of memory. 06 and 08 each take about an hour.

All models use seed 520 and 100 trees per forest. Precision, PR-AUC and
false-positive rates are weighted by `weight`, which restores the benign class
share removed by sampling; recall counts rows. Thresholds for recall at a fixed
false-positive rate are chosen on validation, so those figures are not final.

## Decisions

Recorded 2026-11-29, before any model training.

| Topic | Decision |
|---|---|
| Primary split | 60-second purge gap (`data/prepared/`) |
| Sensitivity analysis (declared in advance) | Gap of 0 seconds (`data/prepared_gap0/`) |
| Models in the sensitivity analysis | The same trained models score both. `train.parquet` must be byte-identical between the two folders. |
| Attack windows and classes | Keep the current definitions |
| Day holdout | Deferred |

A gap of 0 still removes validation or test flows whose timestamp equals the
preceding boundary.

Approved 2026-11-29: keep all data as is, with no removals or edits.

Later steps (the table above is left as recorded):

- 2026-12-08: the 0-second gap sensitivity analysis was run as declared (`05_score_gap0.py`).
- 2026-12-08: the deferred day holdout was run as the held-out-day experiment (`06_holdout_day.py`).

### Host-feature experiment

Recorded 2026-12-08, before any host feature was computed.

| Topic | Decision |
|---|---|
| Purpose | Test whether per-host traffic-pattern features help detect attack classes left out of training (Portscan, SSH-BruteForce and Web Attack were missed by every flow-level method). |
| Features (fixed; none added later) | `src_flows_60s`, `src_unique_dst_ip_60s`, `src_unique_dst_port_60s`, `src_rst_syn_ratio_60s`, `src_pcr_60s` per day and source IP; `pair_flows_60s`, `pair_fwd_bytes_std_60s` per day, source IP, destination IP and destination port; `dst_unique_src_60s` per day and destination IP |
| Window | Trailing 60 seconds, the current flow included, flows with the same timestamp excluded. No window is longer than the 60-second purge gap, so no validation or test flow's window contains a flow from an earlier split of its own day, label and attack window. |
| Source of the windows | All raw flows in `data/parquet/` (duplicates and Attempted flows included, as a network sensor would see them). Labels are never used. Grouping uses the file's day. |
| Rows and split | Unchanged: the rows of `data/prepared/` with 8 columns added, in `data/prepared_host/`. `test.parquet` is built only when the models are frozen. |
| Models | Settings unchanged (`03_train.py`: seed 520, 100 trees), so only the features differ. The isolation forest variant uses the 8 host features plus `Flow Duration`, `Total Fwd Packet`, `Total Bwd packets`, `SYN Flag Count` and `RST Flag Count`. |
| Evaluation | Primary models and leave-one-attack-out rerun on the new data, compared with the existing results. False-positive rates reported overall and without benign flows from source IPs that also send attack flows that day. |
| Test set | The current primary models are evaluated on the test set. The host-feature models join them only if they are built and checked by 2026-12-09 18:00. |
| Success criterion (recorded 2026-12-08 after 9 of 12 leave-one-attack-out folds, before reading Portscan, SSH-BruteForce, Web Attack or the isolation forest) | The host features work for their purpose if, with the class left out, (a) NMAP Portscan recall at a 1% benign false-positive rate exceeds 50% in at least one forest (it was 8.5% and 16.6%), or (b) Portscan, SSH-BruteForce or Web Attack recall at a 0.1% rate rises by at least 20 percentage points in at least one forest. In either case the fold models' benign false-positive rate at argmax must not rise above that of the same fold without host features. Otherwise they did not work for this purpose. |
| Combined detector (recorded 2026-12-08, before any combined result was computed) | Forests only. For each left-out class and each forest type (balanced, unweighted), the original-feature forest and the host-feature forest, both trained without that class, are combined: a flow is flagged if either forest's score 1 − P(BENIGN) exceeds that forest's threshold. Both thresholds are set at the same per-forest weighted benign false-positive rate q on validation, with q the largest value for which the combined benign false-positive rate on validation is at most the target (0.1% and 1%). Recall on every row of the left-out class is compared with each forest alone at the same target. The thresholds are chosen on validation, so these rates are not final. |

### Freeze for the test set

Recorded 2026-12-08, after the combined-detector results on validation and before `data/prepared_host/test.parquet` was built. Nothing below changes after the test set is opened, and the test set is evaluated once.

| Topic | Decision |
|---|---|
| Models | Unchanged from validation; no retraining. Original features: `results/primary/models/` (SHA-256 `logistic_regression` 34f562b1…, `random_forest_balanced` 3ea35b35…, `random_forest_unweighted` 27015ecf…). Host features: `results/host_primary/models/` (`logistic_regression` 62f9788b…, `random_forest_balanced` 547a3d1b…, `random_forest_unweighted` 7c00d6a6…). |
| Single-model thresholds | Argmax, plus the validation thresholds in `results/primary/thresholds.json` (SHA-256 29fea998…) and `results/host_primary/thresholds.json` (0142a8f1…) for 0.1% and 1% weighted benign false-positive rate. |
| Chosen detector at 0.1% | Combined detector (rule above), original-feature and host-feature forests of the same type, thresholds set on validation with the primary models before the test set is built. Chosen because on leave-one-attack-out validation it kept the original forests' catches of flood attacks and added SSH-BruteForce. |
| Chosen detector at 1% | Host-feature forest alone. Chosen because combining lowered recall on Portscan, Web Attack and Infiltration at this rate on leave-one-attack-out validation. |
| Reported on test | Every model above at argmax, 0.1% and 1%, plus the combined detector at 0.1% and 1%: weighted precision, recall, benign false-positive rate (overall and without source IPs that also send attacks), macro-F1, per-class recall. Results are reported whether better or worse than validation. |
| Scope of the test set | The test set holds the same attack classes as training, so it measures detection of known attacks over later time. Detection of unseen attacks is reported only from the leave-one-attack-out validation results. |

## Limitations

### Flows dated outside their file's day

11,693 benign flows are dated outside the day in their file's name. None are
attack or Attempted flows. Counts are for the primary split, before benign
sampling.

| File | Total | Train | Test | Removed as duplicate | When |
|---|---:|---:|---:|---:|---|
| Feb 14 | 1,177 | 0 | 1,040 | 137 | just after midnight |
| Feb 15 | 2,970 | 0 | 2,277 | 693 | just after midnight |
| Feb 20 | 732 | 0 | 637 | 95 | just after midnight |
| Feb 21 | 418 | 0 | 358 | 60 | just after midnight |
| Feb 22 | 188 | 0 | 166 | 22 | just after midnight |
| Feb 23 | 2,609 | 1,691 | 0 | 918 | Feb 21 12:33 to Feb 22 12:21 |
| Feb 28 | 2,615 | 0 | 2,231 | 384 | just after midnight |
| Mar 2 | 984 | 0 | 909 | 75 | just after midnight |

None are in validation or were purged. Most continue just past midnight, up to
01:05. The early-dated Feb 23 flows are unexplained.

Effect on splits, measured by redoing deduplication, splitting and the 60-second
purge without these flows (they were not removed from the data):

| Scenario | Attack flow or window changes | Other benign flows changing split or purge status | Duplicates kept instead | Largest benign boundary shift |
|---|---:|---:|---:|---:|
| Without all 11,693 | 0 | 24,680 | 134 | 15.8 s (Feb 15) |
| Without only the early Feb 23 flows | 0 | 1,285 | 67 | 3.1 s (Feb 23) |

The effect on which benign flows are sampled was not measured.

### Identical features with different labels

4 feature vectors are labelled both benign and NMAP Portscan (destination ports
443 and 3389; one packet in each direction). The benign copies come from external
addresses. That they are internet scanning traffic is an unverified inference.
No pair has both labels present in the written train, validation or test files.
