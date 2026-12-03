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
```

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
