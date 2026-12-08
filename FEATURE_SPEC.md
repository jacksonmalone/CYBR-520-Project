# Implementation Spec: Per-Host Behavioral Features for Quiet Attack Detection (Corrected CSE-CIC-IDS2018)

## 1. Objective
Extend our existing network intrusion detection pipeline on the **corrected CSE-CIC-IDS2018 dataset** (Liu et al. corrected CICFlowMeter CSVs) by engineering **causal, per-host traffic-pattern features**. 

Standard single-flow volumetric features fail on low-and-slow attacks (**Infiltration** and **Bot** classes) because individual flows mimic normal background traffic. We need temporal, directional, and topological per-host features to improve recall and PR-AUC on quiet attacks across four models:
1. **Logistic Regression** (L2 regularized, class-weighted)
2. **Unweighted Random Forest** (`RandomForestClassifier`)
3. **Class-Balanced Random Forest** (`class_weight="balanced_subsample"` or `imblearn.ensemble.BalancedRandomForestClassifier`)
4. **Isolation Forest** (unsupervised/semi-supervised novelty detection trained strictly on `Benign` flows)

---

## 2. Dataset Constraints & Anti-Leakage Rules (CRITICAL)
Before writing any feature engineering code, enforce these three rules:

1. **Composite Host Grouping (`Day` + `Src IP`):**
   - In CSE-CIC-IDS2018, internal NAT/subnet topologies shift across capture days. Never group across the entire multi-day dataset.
   - Extract `capture_date` from `Timestamp` (or file source) and group all rolling computations by `['capture_date', 'Src IP']` (and `['capture_date', 'Src IP', 'Dst IP']` for pair-level features).
2. **Strictly Causal (Backward-Looking) Windows:**
   - Sort each group chronologically by `Timestamp` (parse to UTC/epoch nanoseconds first; tie-break deterministically).
   - Every rolling feature at row $t$ must ONLY use flows from $\le t$. Never use centered windows, full-file aggregations, or future rows.
3. **No Random Train/Test Splitting:**
   - Random `train_test_split` causes massive temporal leakage when rolling features are present.
   - Use chronological splitting per capture day or attack-session/host-disjoint splits. Fit all scalers, encoders, and models strictly on `X_train`.

---

## 3. Feature Engineering Specification
Verify exact column names in the corrected CSVs (e.g., `Timestamp`, `Src IP`, `Dst IP`, `Dst Port`, `Protocol`, `Flow Duration`, `Tot Fwd Pkts`, `Tot Bwd Pkts`, `TotLen Fwd Pkts`, `TotLen Bwd Pkts`, `SYN Flag Cnt`, `RST Flag Cnt`, `Label`). Handle `inf`/`NaN` safely.

Implement the following per-host features (use Polars or vectorized Pandas `.rolling()` / `groupby` operations for performance):

### A. Temporal & Beaconing Features (Target: `Bot` C2)
* **`inter_flow_iat_mean_20` & `inter_flow_iat_std_20`:** Time delta (in seconds) between consecutive flow `Timestamp`s for the same `['capture_date', 'Src IP', 'Dst IP']` pair, rolled over the last 20 flows (`min_periods=2`).
* **`inter_flow_iat_cv_20`:** Coefficient of variation: `inter_flow_iat_std_20 / (inter_flow_iat_mean_20 + 1e-6)`. Low values (`0.0` to `0.3`) indicate robotic/jittered C2 beaconing.
* **`fwd_bytes_std_20`:** Rolling standard deviation of `TotLen Fwd Pkts` over the last 20 flows for `['capture_date', 'Src IP', 'Dst IP']` (detects fixed-size C2 heartbeats).

### B. Directional & Session Asymmetry (Target: `Infiltration` Exfiltration / Reverse Shells)
* **`host_pcr_10m`:** Rolling 10-minute Producer-Consumer Ratio per `['capture_date', 'Src IP']`:
  $$\text{PCR} = \frac{\sum \text{TotLen Fwd Pkts} - \sum \text{TotLen Bwd Pkts}}{\sum \text{TotLen Fwd Pkts} + \sum \text{TotLen Bwd Pkts} + 10^{-6}}$$
* **`host_pcr_drift_10m`:** Difference between `host_pcr_10m` and the host's longer-term rolling baseline (`host_pcr_60m`), capturing sudden shifts from downloading to uploading.
* **`flow_byte_rate_ratio`:** `(TotLen Fwd Pkts + TotLen Bwd Pkts) / (Flow Duration + 1e-6)` compared against the host's rolling 10-minute median byte rate (detects long-lived, low-throughput reverse shells).

### C. Graph Fan-Out & Probing Topology (Target: `Infiltration` Lateral Recon)
* **`unique_dst_ip_5m`:** Count of distinct `Dst IP`s contacted by `['capture_date', 'Src IP']` in the trailing 5-minute window.
* **`unique_dst_port_5m`:** Count of distinct `Dst Port`s contacted by `['capture_date', 'Src IP']` in the trailing 5-minute window.
* **`dst_port_entropy_20`:** Shannon entropy of `Dst Port` over the last 20 flows for `['capture_date', 'Src IP']`.
* **`host_rst_syn_ratio_5m`:** Trailing 5-minute sum of `RST Flag Cnt` divided by `(sum of SYN Flag Cnt + 1.0)` per `['capture_date', 'Src IP']` (detects quiet port probing hitting closed ports).
* **`dst_ip_prevalence_10m`:** Number of distinct `Src IP`s talking to the current flow's `Dst IP` in the trailing 10 minutes (helps models distinguish common infrastructure/DNS/update servers from rare C2 endpoints).

---

## 4. Model-Specific Pipelines

Build separate preprocessing/feature selection paths tailored to each model's inductive bias:

### 1. Logistic Regression
* **Input Features:** All base numeric features + new per-host features.
* **Transformations:** Apply `np.log1p(np.clip(x, 0, None))` to skewed count/duration/byte columns, followed by `RobustScaler()` (fit on train only). Drop raw high-cardinality identifiers (`Src IP`, `Dst IP`, `Timestamp`).
* **Config:** `LogisticRegression(class_weight="balanced", max_iter=1000, C=1.0, solver="lbfgs")` (tune `C` via time-series/group-aware CV).

### 2. Unweighted Random Forest
* **Input Features:** Base numeric features + new per-host features (no scaling required; impute any cold-start `NaN`s in rolling features with `-1` or `0` as appropriate).
* **Config:** `RandomForestClassifier(n_estimators=200, min_samples_leaf=3, n_jobs=-1, random_state=42)`. Keep `min_samples_leaf` low (`2–5`) so subtle splits for minority quiet attacks are preserved.

### 3. Class-Balanced Random Forest
* **Input Features:** Same as Unweighted Random Forest.
* **Config:** `RandomForestClassifier(n_estimators=200, class_weight="balanced_subsample", min_samples_leaf=3, n_jobs=-1, random_state=42)`.

### 4. Isolation Forest
* **Training Data:** Filter `X_train` to **`Label == "Benign"` ONLY** (novelty detection setup).
* **Feature Subsetting (CRITICAL):** Isolation Forest degrades in high dimensions (>25 features) due to irrelevant cuts diluting anomaly depth. Pass a **compact 12–15 feature subset** consisting primarily of the new behavioral features (`inter_flow_iat_cv_20`, `fwd_bytes_std_20`, `host_pcr_10m`, `host_pcr_drift_10m`, `unique_dst_ip_5m`, `unique_dst_port_5m`, `dst_port_entropy_20`, `host_rst_syn_ratio_5m`, `dst_ip_prevalence_10m`) plus 3–5 core flow ratios (`Flow Duration`, `Tot Fwd Pkts`, `Tot Bwd Pkts`, `SYN Flag Cnt`, `RST Flag Cnt`).
* **Config:** `IsolationForest(n_estimators=200, contamination="auto", max_samples=256, n_jobs=-1, random_state=42)`. Invert `.decision_function()` scores so higher values = more anomalous for PR-AUC/ROC-AUC computation.

---

## 5. Evaluation & Verification Requirements
1. **Ablation Comparison:** Log metrics **before** (baseline flow features only) and **after** (baseline + per-host features) across all 4 models.
2. **Granular Per-Class Metrics:** Do not rely on overall accuracy. Report **Precision, Recall, F1-score, and PR-AUC (Average Precision)** broken down specifically for:
   - `Infiltration`
   - `Bot`
   - Macro-average across all attack classes
   - False Positive Rate (FPR) on `Benign`
3. **Feature Importance / Sanity Check:** Output top 15 feature importances for both Random Forest models and verify there is zero leakage (e.g., no suspiciously near-1.000 F1 caused by timestamp artifacts or future window bleed).

---

## 6. Suggested Implementation Steps for Claude Code
1. Inspect the existing repository structure, data loading scripts, and corrected CSE-CIC-IDS2018 schema.
2. Implement the causal per-host feature extractor in a modular module (e.g., `src/features/host_patterns.py`) with unit tests verifying causality (changing row $t+1$ must not change features at row $t$).
3. Update the dataset splitting and preprocessing pipelines to support the 4 model configurations cleanly.
4. Run the baseline vs. per-host feature ablation experiment and output a markdown summary table of results.
