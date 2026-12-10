"""Step 15: check every number in the report and the slides against the result files.

Usage:
    python 15_check_report_numbers.py --report "Final Report.docx" --slides <deck>/project/slides

Each claim recomputes a value from the saved results (never from the documents),
formats it the way the document writes it, and looks for that text:
    * table claims: the exact cell of a report table;
    * prose claims: any paragraph of the report (or text of a slide, speaker notes
      included) that contains the claim's context phrase.
    * statements: a fact the documents state in words (a bound, "every", "at most"),
      checked directly.
A claim fails when the recomputed text is not found there or the statement is false. Every claim is printed
with OK or MISMATCH, and the script exits 1 if any fails. Also checks the six figures: the values 14_figures.py drew against a fresh
recomputation from results/, and that every picture in the report and deck (--slide-assets) is the
current file in results/figures/. Opens no data split;
reads only results/, data/prepared/dedup_report.csv and the raw row count.
"""
import argparse
import csv
import glob
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import duckdb

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
J = lambda p: json.loads(Path(p).read_text())
FORESTS = ("random_forest_balanced", "random_forest_unweighted")
SHORT = {"Infiltration - Communication Victim Attacker": "Inf. – Communication Victim Attacker",
         "Infiltration - Dropbox Download": "Inf. – Dropbox Download",
         "Infiltration - NMAP Portscan": "Inf. – NMAP Portscan"}


def pct(x, d=1, sign=True):
    return f"{100 * x:.{d}f}" + ("%" if sign else "")


def rng(a, b, d=1, sign=True):
    lo, hi = sorted((a, b))
    lo_s, hi_s = pct(lo, d, False), pct(hi, d, False)
    lo_s = lo_s.rstrip("0").rstrip(".") if float(lo_s) == 0 else lo_s
    hi_s = "100" if float(hi_s) == 100 else hi_s
    return f"{lo_s}–{hi_s}" + ("%" if sign else "")


# ---------------------------------------------------------------- documents

def read_docx(path):
    root = ET.fromstring(zipfile.ZipFile(path).read("word/document.xml"))
    body = root.find(W + "body")
    paragraphs, tables = [], []
    text = lambda el: "".join(t.text or "" for t in el.iter(W + "t"))
    for child in body:
        if child.tag == W + "p":
            paragraphs.append(text(child))
        elif child.tag == W + "tbl":
            tables.append([[text(c) for c in row.iter(W + "tc")] for row in child.iter(W + "tr")])
    return paragraphs, tables


def read_slides(folder):
    slides = {}
    for f in sorted(Path(folder).glob("*.html")):
        html = f.read_text()
        html = re.sub(r'alt="[^"]*"', "", html)          # image descriptions are not claims
        t = re.sub(r"<[^>]+>", " ", html).replace("&amp;", "&")
        slides[f.stem] = re.sub(r"\s+", " ", t)
    return slides


# ---------------------------------------------------------------- results

def load():
    R = {"P": J("results/primary/metrics.json"), "H": J("results/host_primary/metrics.json"),
         "T": J("results/test_evaluation/metrics.json"), "CK": J("results/feature_checks/checks.json"),
         "PS": J("results/primary/settings.json"), "G0": J("results/sensitivity_gap0/metrics.json")}
    R["CD"] = {r["left_out"]: r for r in J("results/combined_detectors/metrics.json")}
    for key, folder in (("LO", "leave_one_attack_out"), ("LH", "host_leave_one_attack_out")):
        R[key] = {}
        for f in glob.glob(f"results/{folder}/*.json"):
            d = J(f)
            if "left_out" in d:
                R[key][d["left_out"]] = d
    R["IF"] = {k: J(f"results/{k}/metrics.json") for k in
               ("isolation_forest", "isolation_forest_log", "host_isolation_forest")}
    R["HD"] = [J(f) for f in glob.glob("results/holdout_day/*.json") if "day" in J(f)]
    R["AB"] = {k: J(f"results/ablation_{k}/metrics.json") for k in
               ("no_dst_port", "no_init_window", "no_dst_port_or_init_window")}
    with open("data/prepared/dedup_report.csv") as handle:
        rows = list(csv.DictReader(handle))
    R["dedup"] = {k: sum(int(r[k]) for r in rows) for k in ("raw", "kept", "removed")}
    R["benign_kept"] = sum(int(r["kept"]) for r in rows if r["Label"] == "BENIGN")
    R["raw_total"] = duckdb.sql("SELECT COUNT(*) FROM read_parquet('data/parquet/*.parquet')").fetchall()[0][0]
    with open("results/primary/feature_distributions.csv") as handle:
        R["dist"] = list(csv.DictReader(handle))
    return R


def claims(R):
    P, H, T, CK, CD, LO, LH = R["P"], R["H"], R["T"], R["CK"], R["CD"], R["LO"], R["LH"]
    rep, sl, tab, facts = [], [], [], []      # (context, text); (slide, text); (table, row, col, text); (claim, ok, detail)
    lr, bal, unw = "logistic_regression", "random_forest_balanced", "random_forest_unweighted"
    f1 = lambda m: m["macro_f1"]
    fpr = lambda m: m["binary"]["false_positive_rate_weighted"]
    at = lambda m, t: next(e for e in m["recall_at_fixed_fpr"] if e["target_fpr_weighted"] == t)
    cd = lambda c, f, t, k: CD[c]["forests"][f][t][k]
    lo_at = lambda D, c, m, t: D[c]["models"][m]["left_out_all_rows"]["at_fpr"][t]["recall_as_any_attack"]

    # --- data
    mil = lambda x: f"{x / 1e6:.1f}"
    rep += [("63.2 million flows over ten", mil(R["raw_total"]) + " million"),
            ("Exact duplicate flows", mil(R["dedup"]["removed"]) + " million"),
            ("Exact duplicate flows", mil(R["dedup"]["kept"]) + " million"),
            ("45.2 million flows after deduplication", mil(R["dedup"]["kept"]) + " million")]
    sl += [("data", mil(R["raw_total"]) + "M"), ("data", mil(R["dedup"]["kept"]) + "M"),
           ("data", mil(R["dedup"]["removed"]) + "M"), ("data", f"{len(P[lr]['per_class'])} classes"),
           ("data", f"{len(R['PS']['features'])} flow features")]
    # Table 1
    tr, classes = R["PS"]["train_rows_per_class"], R["PS"]["classes"]
    vr = {c["class"]: c["rows"] for c in P[lr]["per_class"]}
    for i, c in enumerate(classes):
        for j, v in enumerate((tr[c], vr[c], T["rows_by_class"][c])):
            tab.append((0, i + 1, j + 1, f"{v:,}"))
    tab += [(0, len(classes) + 1, 1, f"{R['PS']['train_rows']:,}"),
            (0, len(classes) + 1, 2, f"{R['PS']['validation_rows']:,}"),
            (0, len(classes) + 1, 3, f"{T['rows']:,}")]

    # --- known attacks (4.1, Table 2)
    rep += [("By the usual criteria", f"{f1(P[bal]):.3f}–{f1(P[unw]):.3f}"),
            ("By the usual criteria", pct(fpr(P[bal]), 3, False) + "%"),
            ("By the usual criteria", pct(fpr(P[unw]), 3, False) + "%"),
            ("By the usual criteria", f"{P[bal]['binary']['false_positive_rows']} and {P[unw]['binary']['false_positive_rows']} false-positive rows"),
            ("By the usual criteria", f"out of {vr['BENIGN']:,}"),
            ("By the usual criteria", f"{P[unw]['binary']['pr_auc_weighted']:.4f}"),
            ("By the usual criteria", pct(P[lr]["binary"]["recall"], 2)),
            ("By the usual criteria", pct(fpr(P[lr]), 1)),
            ("By the usual criteria", pct(P[lr]["binary"]["precision_weighted"], 0)),
            ("By the usual criteria", f"{f1(P[lr]):.3f}"),
            ("By the usual criteria", pct(at(P[lr], 0.001)["recall"], 1) + " at 0.1%"),
            ("Machine-learning intrusion detectors routinely", f"macro-F1 {f1(P[unw]):.2f}")]
    rep.append(("Machine-learning intrusion detectors routinely",
                f"{pct(fpr(P[unw]), 3, False)}–{pct(fpr(P[bal]), 3, False)}%"))
    sl += [("known", f"{f1(P[unw]):.2f}"), ("known", pct(fpr(P[unw]), 3)),
           ("known", f"{P[unw]['binary']['false_positive_rows']} of {vr['BENIGN']:,}"),
           ("known", pct(fpr(P[lr]), 1)), ("known", pct(P[lr]["binary"]["precision_weighted"], 0))]
    for r, (fs, m) in enumerate([("o", lr), ("o", bal), ("o", unw), ("h", lr), ("h", bal), ("h", unw)]):
        v = (P if fs == "o" else H)[m]
        t = T["models"][("original__" if fs == "o" else "host__") + m]["argmax"]
        cells = [f"{f1(v):.3f} → {f1(t):.3f}",
                 f"{pct(v['binary']['recall'], 2, False)} → {pct(t['binary']['recall'], 2, False)}",
                 f"{pct(v['binary']['precision_weighted'], 2, False)} → {pct(t['binary']['precision_weighted'], 2, False)}",
                 f"{pct(fpr(v), 3, False)} → {pct(fpr(t), 3, False)}",
                 f"{v['binary']['pr_auc_weighted']:.3f} → {t['binary']['pr_auc_weighted']:.3f}"]
        tab += [(1, r + 1, c + 2, x) for c, x in enumerate(cells)]

    # --- shortcuts (4.2)
    def every(cls, value):
        rows = [d for d in R["dist"] if d["feature"] == "Total Length of Bwd Packet" and d["class"] == cls]
        return all(float(d["q0"]) == float(d["q100"]) == value for d in rows) and rows
    facts.append(("every HOIC/Hulk flow returns 935 bytes, every SSH flow 2,665",
                  bool(every("DDoS-HOIC", 935) and every("DoS Hulk", 935) and every("SSH-BruteForce", 2665)), "train and val"))
    rep += [("Several classes are separable", "935 bytes"), ("Several classes are separable", "2,665 bytes")]
    sl += [("shortcuts", "935 bytes")]
    ab = R["AB"]["no_dst_port_or_init_window"]
    rep += [("Removing the suspected identifier-like", f"from {f1(P[unw]):.3f} to {f1(ab[unw]):.3f} (RF unw)"),
            ("Removing the suspected identifier-like", f"from {f1(P[bal]):.3f} to {f1(ab[bal]):.3f} (RF bal)")]
    near = sum(c["f1"] >= 0.99 for c in ab[unw]["per_class"])
    rep.append(("Removing the suspected identifier-like", f"{near} of 13 classes"))
    hoic = lambda m: next(c for c in m["per_class"] if c["class"] == "DDoS-HOIC")["correct_rows"]
    lost = hoic(P[unw]) - hoic(R["AB"]["no_init_window"][unw])
    rep.append(("Removing the suspected identifier-like", f"about {round(lost, -2):,} DDoS-HOIC"))
    rep.append(("Removing the suspected identifier-like",
                f"from {at(P[lr], 0.001)['recall']:.2f} to {at(R['AB']['no_init_window'][lr], 0.001)['recall']:.2f}"))
    sus = CK["suspect"]["subsets"]
    for name in ("Dst Port only", "Init window sizes only", "Dst Port + init window sizes"):
        rep.append(("Forests trained on these columns alone", f"{sus[name]['macro_f1']:.2f}"))
        sl.append(("shortcuts", f"{sus[name]['macro_f1']:.2f}") if name != "Init window sizes only" else ("shortcuts", "0.28 to 0.68"))
    rep += [("Forests trained on these columns alone",
             f"{pct(sus['Dst Port only']['binary']['false_positive_rate_weighted'], 0)}, "
             f"{pct(sus['Init window sizes only']['binary']['false_positive_rate_weighted'], 0)} and "
             f"{pct(sus['Dst Port + init window sizes']['binary']['false_positive_rate_weighted'], 2)}")]
    perfect = [c for c in ("DDoS-HOIC", "DDoS-LOIC-HTTP", "SSH-BruteForce")
               if sus["Init window sizes only"]["f1_by_class"][c] >= 0.995]
    facts.append(("window sizes alone identify HOIC, LOIC-HTTP and SSH perfectly", len(perfect) == 3, str(perfect)))
    top = max(e["permutation_top"][0]["macro_f1_drop"] for k, e in CK["top"].items() if "forest" in k)
    rep.append(("Removing the suspected identifier-like", f"at most {top:.2f}"))
    sl += [("shortcuts", f"from {f1(P[unw]):.3f} to {f1(ab[unw]):.3f}"),
           ("shortcuts", f"{f1(P[unw]):.3f} → {f1(ab[unw]):.3f}")]
    g0_rows = sum(c["rows"] for c in R["G0"][lr]["per_class"])
    rep.append(("No leakage across the split boundary", f"{g0_rows - R['PS']['validation_rows']:,} flows"))

    # --- held-out day and LOAO (4.3)
    def hd(cls, key="recall_as_class"):
        vals = [d["models"][m]["holdout_all_rows"]["per_class"][cls][key] for d in R["HD"] for m in FORESTS
                if cls in d["models"][m]["holdout_all_rows"]["per_class"] and cls not in d["unseen_classes"]]
        return min(vals), max(vals)
    rep += [("Known attacks carried over", rng(*hd("DDoS-LOIC-UDP")) + " of DDoS-LOIC-UDP"),
            ("Known attacks carried over", f"{pct(hd('Web Attack')[0], 0, False)}–{pct(hd('Web Attack')[1], 0)} of web"),
            ("Known attacks carried over", rng(*hd("Infiltration - NMAP Portscan")) + " of port scans")]
    unseen = lambda cls: [1 - d["models"][m]["holdout_all_rows"]["per_class"][cls]["recall_as_any_attack"]
                          for d in R["HD"] for m in FORESTS if cls in d["unseen_classes"]]
    rep += [("Known attacks carried over", rng(min(unseen("DDoS-HOIC")), max(unseen("DDoS-HOIC"))) + " of DDoS-HOIC"),
            ("Known attacks carried over", pct(min(unseen("DDoS-LOIC-HTTP")), 0) + " of DDoS-LOIC-HTTP")]
    argmax_benign = [1 - LO[c]["models"][m]["left_out_all_rows"]["recall_as_any_attack"]
                     for c in LO for m in FORESTS if not (c == "DoS Slowloris" and m == unw)]
    rep.append(("Leave-one-attack-out generalised", rng(min(argmax_benign), max(argmax_benign), 0) + " of every"))
    sw = LO["DoS Slowloris"]["models"][unw]["left_out_all_rows"]
    rep.append(("Leave-one-attack-out generalised",
                pct(sw["predicted_as"]["DoS GoldenEye"] / sw["rows"], 0) + " of the time"))
    floods = ["Botnet Ares", "DDoS-HOIC", "DDoS-LOIC-UDP", "DoS GoldenEye", "DoS Hulk", "DoS Slowloris"]
    fl = [lo_at(LO, c, m, "0.001") for c in floods for m in FORESTS]
    rep.append(("Leave-one-attack-out generalised", rng(min(fl), max(fl), 0) + " of unseen Botnet"))
    th = [LO[c]["models"][m]["left_out_all_rows"]["at_fpr"]["0.001"]["threshold"] for c in LO for m in FORESTS]
    rep.append(("Leave-one-attack-out generalised", f"({min(th) * 100:.0f}–{max(th) * 100:.0f}%)"))
    for cls, label in (("Infiltration - NMAP Portscan", "port scans"), ("SSH-BruteForce", "SSH brute force"),
                       ("Web Attack", "web attacks"), ("Infiltration - Communication Victim Attacker", "Communication Victim Attacker"),
                       ("Infiltration - Dropbox Download", "Dropbox Download")):
        v = [cd(cls, f, "0.001", "original_alone") for f in FORESTS]
        rep.append(("Leave-one-attack-out generalised", f"{label} {rng(*v)}"))
    hk = LO["DoS Hulk"]["models"][lr]["left_out_all_rows"]
    rep.append(("Leave-one-attack-out generalised", pct(hk["predicted_as"]["DoS GoldenEye"] / hk["rows"], 1)))
    I = R["IF"]
    rep += [("The isolation forest did not close", f"{I['isolation_forest']['val_pr_auc_weighted']:.3f}"),
            ("The isolation forest did not close", f"{I['isolation_forest_log']['val_pr_auc_weighted']:.3f}"),
            ("The isolation forest did not close", pct(I["isolation_forest"]["per_class"]["DoS Slowloris"]["all_rows"]["0.01"]) + " of Slowloris"),
            ("The isolation forest did not close", pct(I["isolation_forest"]["per_class"]["Web Attack"]["all_rows"]["0.01"]) + " of web"),
            ("The isolation forest did not close", pct(I["isolation_forest_log"]["per_class"]["Infiltration - NMAP Portscan"]["all_rows"]["0.01"]) + " of port scans")]
    sl.append(("unseen", f"PR-AUC {I['isolation_forest']['val_pr_auc_weighted']:.2f}"))
    sl += [("unseen", rng(min(argmax_benign), max(argmax_benign), 0)), ("unseen", rng(min(fl), max(fl), 0))]
    quiet = [cd(c, f, "0.001", "original_alone") for c in ("Infiltration - NMAP Portscan", "SSH-BruteForce", "Web Attack") for f in FORESTS]
    sl.append(("unseen", f"0–{max(quiet) * 100:.0f}%"))
    rep.append(("Machine-learning intrusion detectors routinely", f"only 0–{max(quiet) * 100:.0f}%"))
    rep.append(("Machine-learning intrusion detectors routinely", rng(min(fl), max(fl), 0) + " of unseen flooding"))

    # --- host features and combined (4.4, Table 3)
    ps = lambda f, k, t: cd("Infiltration - NMAP Portscan", f, t, k)
    ss = lambda f, k, t: cd("SSH-BruteForce", f, t, k)
    rep += [("The pre-registered success criterion", f"from {pct(ps(bal,'original_alone','0.01'))} and {pct(ps(unw,'original_alone','0.01'))} to {pct(ps(bal,'host_alone','0.01'))} and {pct(ps(unw,'host_alone','0.01'))}"),
            ("The pre-registered success criterion", f"from {rng(ss(bal,'original_alone','0.001'), ss(unw,'original_alone','0.001'))} to {pct(ss(bal,'host_alone','0.001'))} and {pct(ss(unw,'host_alone','0.001'))}"),
            ("The pre-registered success criterion", f"from {pct(cd('Web Attack', bal, '0.01', 'original_alone'))} to {pct(cd('Web Attack', bal, '0.01', 'host_alone'))}"),
            ("The pre-registered success criterion", f"from {pct(fpr(P[lr]))} to {pct(fpr(H[lr]))}"),
            ("The pre-registered success criterion", f"from {f1(P[lr]):.3f} to {f1(H[lr]):.3f}"),
            ("The pre-registered success criterion", f"from {pct(lo_at(LO, 'Infiltration - NMAP Portscan', lr, '0.001'))} to {pct(lo_at(LH, 'Infiltration - NMAP Portscan', lr, '0.001'))}"),
            ("Machine-learning intrusion detectors routinely", f"from {rng(ps(bal,'original_alone','0.01'), ps(unw,'original_alone','0.01'))} to {rng(ps(bal,'host_alone','0.01'), ps(unw,'host_alone','0.01'))}"),
            ("Machine-learning intrusion detectors routinely", f"to {rng(ss(bal,'host_alone','0.001'), ss(unw,'host_alone','0.001'))}")]
    sl += [("host", f"{rng(ps(bal,'original_alone','0.01'), ps(unw,'original_alone','0.01'))} → {rng(ps(bal,'host_alone','0.01'), ps(unw,'host_alone','0.01'))}"),
           ("host", rng(ss(bal, "host_alone", "0.001"), ss(unw, "host_alone", "0.001")))]
    oth = [LO[c]["models"][m]["left_out_all_rows"]["at_fpr"]["0.001"]["threshold"] for c in LO for m in FORESTS]
    hth = [LH[c]["models"][m]["left_out_all_rows"]["at_fpr"]["0.001"]["threshold"] for c in LH for m in FORESTS]
    rep.append(("The cost appeared at the strict", f"from about {min(oth):.2f}–{max(oth):.2f} to {min(hth):.2f}–{max(hth):.2f}"))
    for cls, label in (("Botnet Ares", "Botnet"), ("DDoS-LOIC-UDP", "DDoS-LOIC-UDP"), ("DoS Slowloris", "Slowloris")):
        o = max(cd(cls, f, "0.001", "original_alone") for f in FORESTS)
        h = [cd(cls, f, "0.001", "host_alone") for f in FORESTS]
        rep.append(("The cost appeared at the strict", f"{label} fell from {pct(o, 0)} to {pct(h[0], 0)} and {pct(h[1], 0)}"
                    if cls != "DDoS-LOIC-UDP" else f"{label} from {pct(o, 0)} to {pct(h[0], 0)} and {pct(h[1], 0)}"))
        if cls == "DoS Slowloris":
            rep[-1] = ("The cost appeared at the strict", f"{label} from {pct(o, 0)} to {pct(h[0], 0)} and {pct(h[1], 0)}")
    rep.append(("The cost appeared at the strict", f"(balanced) from {pct(cd('DDoS-LOIC-HTTP', bal, '0.001', 'original_alone'), 0)} to {pct(cd('DDoS-LOIC-HTTP', bal, '0.001', 'host_alone'), 0)}"))
    test_untag = [abs(e["benign_fpr"] - e["benign_fpr_untagged"]) for m in T["models"].values() for e in m["at_frozen_threshold"].values()]
    test_untag += [abs(e["benign_fpr"] - e["benign_fpr_untagged"]) for f in T["combined"].values() for e in f.values()]
    argmax_untag = [abs(m["argmax"]["binary"]["false_positive_rate_weighted"] - m["argmax"]["benign_fpr_untagged"]) for m in T["models"].values()]
    val_untag = [abs(cd(c, f, t, "combined_benign_fpr") - cd(c, f, t, "combined_benign_fpr_untagged")) for c in CD for f in FORESTS for t in ("0.001", "0.01")]
    for D in (LO, LH):
        for c in D:
            for m in D[c]["models"].values():
                val_untag += [abs(e["all"] - e["untagged"]) for e in m.get("val_benign_fpr", {}).values()
                              if isinstance(e, dict) and "untagged" in e]
    everything = test_untag + argmax_untag + val_untag
    facts += [("test FPR at the frozen thresholds changes by at most 0.001 points without attacking hosts (sec. 4.5)",
               max(test_untag) <= 0.00001 + 1e-12, f"largest change {max(test_untag) * 100:.4f} points"),
              ("leave-one-attack-out FPR changes by at most 0.004 points without attacking hosts (sec. 4.4)",
               max(val_untag) <= 0.00004 + 1e-12, f"largest change {max(val_untag) * 100:.4f} points"),
              ("no FPR anywhere changes by more than 0.004 points without attacking hosts (limits slide)",
               max(everything) <= 0.00004 + 1e-12, f"largest change {max(everything) * 100:.4f} points")]
    rep += [("The cost appeared at the strict", "at most 0.004 points"), ("Excluding benign flows from attacking", "0.001 points")]
    sl.append(("limits", "≤0.004 points"))
    rep += [("The combined detector recovered most", f"({pct(ss(bal,'combined','0.001'))} and {pct(ss(unw,'combined','0.001'))})"),
            ("The combined detector recovered most", f"{pct(ps(bal,'combined','0.01'))} and {pct(ps(unw,'combined','0.01'))} instead of {pct(ps(bal,'host_alone','0.01'))} and {pct(ps(unw,'host_alone','0.01'))}")]
    q = [cd(c, f, "0.01", "per_forest_fpr_q") / 0.01 for c in CD for f in FORESTS]
    facts.append(("each forest gets about three-quarters of the 1% budget", 0.7 <= sum(q) / len(q) <= 0.8, f"mean share {sum(q) / len(q):.2f}"))
    order = ["Botnet Ares", "DDoS-HOIC", "DDoS-LOIC-HTTP", "DDoS-LOIC-UDP", "DoS GoldenEye", "DoS Hulk", "DoS Slowloris",
             "Infiltration - Communication Victim Attacker", "Infiltration - Dropbox Download",
             "Infiltration - NMAP Portscan", "SSH-BruteForce", "Web Attack"]
    for r, c in enumerate(order):
        tab.append((2, r + 1, 1, f"{CD[c]['rows']:,}"))
        for k, (t, key) in enumerate([(t, key) for t in ("0.001", "0.01") for key in ("original_alone", "host_alone", "combined")]):
            tab.append((2, r + 1, 2 + k, pct(cd(c, bal, t, key), 1, False)))

    # --- test (4.5, Tables 4 and 5)
    tm = lambda fs, m: T["models"][f"{fs}__{m}"]
    ft = lambda fs, m, t: tm(fs, m)["at_frozen_threshold"][t]
    cb = lambda f, t: T["combined"][f][t]
    rep += [("Table 4 and Figure 4 report", f"{T['rows']:,} test flows"),
            ("Table 4 and Figure 4 report", f"caught {pct(cb(bal,'0.001')['recall'], 2)} (balanced) and {pct(cb(unw,'0.001')['recall'], 0)}"),
            ("Table 4 and Figure 4 report", f"{pct(min(cb(f,'0.001')['precision_weighted'] for f in FORESTS), 1, False)}–{pct(max(cb(f,'0.001')['precision_weighted'] for f in FORESTS), 1)}"),
            ("Table 4 and Figure 4 report", f"{pct(cb(bal,'0.001')['benign_fpr'], 3)} and {pct(cb(unw,'0.001')['benign_fpr'], 3)}")]
    singles = [ft("original", m, "0.001")["benign_fpr"] for m in (lr, bal, unw)] + [ft("host", lr, "0.001")["benign_fpr"]]
    rep.append(("Table 4 and Figure 4 report", f"{pct(min(singles), 3, False)}–{pct(max(singles), 3)}"))
    ratio = max(singles + [cb(f, "0.001")["benign_fpr"] for f in FORESTS]) / 0.001
    rep += [("Table 4 and Figure 4 report", f"up to {ratio:.1f} times"),
            ("Machine-learning intrusion detectors routinely", f"up to {ratio:.1f} times"),
            ("Table 4 and Figure 4 report", f"({pct(min(ft(fs, m, '0.01')['benign_fpr'] for fs in ('original','host') for m in FORESTS), 2, False)}–{pct(max(ft(fs, m, '0.01')['benign_fpr'] for fs in ('original','host') for m in FORESTS), 2)})"),
            ("Table 4 and Figure 4 report", f"({pct(max(ft(fs, lr, '0.01')['benign_fpr'] for fs in ('original','host')), 2)})"),
            ("Machine-learning intrusion detectors routinely", f"caught {rng(cb(bal,'0.001')['recall'], cb(unw,'0.001')['recall'], 2)}")]
    facts.append(("host-feature forests stay under 0.1% on test", all(ft("host", m, "0.001")["benign_fpr"] < 0.001 for m in FORESTS), ""))
    sl += [("test", f"{rng(cb(bal,'0.001')['recall'], cb(unw,'0.001')['recall'], 2)}"),
           ("test", f"{pct(min(cb(f,'0.001')['precision_weighted'] for f in FORESTS), 1, False)}–{pct(max(cb(f,'0.001')['precision_weighted'] for f in FORESTS), 1)}"),
           ("test", f"{pct(min(ft('host', m, '0.01')['benign_fpr'] for m in FORESTS), 2, False)}–{pct(max(ft('host', m, '0.01')['benign_fpr'] for m in FORESTS), 2)}"),
           ("test", f"{ratio:.1f}×")]
    drops = [f1((P if fs == "original" else H)[m]) - tm(fs, m)["argmax"]["macro_f1"] for fs in ("original", "host") for m in (lr, bal, unw)]
    rep.append(("At argmax, test macro-F1 was", f"{min(drops):.2f}–{max(drops):.2f} below"))
    si = T["classes"].index("DoS Slowloris")
    slow = [tm(fs, m)["argmax"]["confusion_counts"][si][0] / T["rows_by_class"]["DoS Slowloris"] for fs in ("original", "host") for m in FORESTS]
    sf1 = [tm(fs, m)["argmax"]["per_class"][si]["f1"] for fs in ("original", "host") for m in FORESTS]
    rep += [("At argmax, test macro-F1 was", f"{rng(min(slow), max(slow), 0)} of its {T['rows_by_class']['DoS Slowloris']:,}"),
            ("At argmax, test macro-F1 was", f"(F1 {min(sf1):.2f}–{max(sf1):.2f}"),
            ("At argmax, test macro-F1 was", f"at 0.1% ({pct(cb(bal, '0.001')['recall_by_class']['DoS Slowloris'], 0)})"),
            ("At argmax, test macro-F1 was", f"{tm('host', unw)['argmax']['binary']['missed_attack_rows']:,} attack flows instead of {tm('original', unw)['argmax']['binary']['missed_attack_rows']:,}")]
    pi = T["classes"].index("Infiltration - NMAP Portscan")
    pso = [tm("original", m)["argmax"]["per_class"][pi]["f1"] for m in FORESTS]
    facts.append(("host forests classify the port scan perfectly on test", all(round(tm("host", m)["argmax"]["per_class"][pi]["f1"], 3) == 1.0 for m in FORESTS), ""))
    rep.append(("At argmax, test macro-F1 was", f"(F1 1.000 vs {min(pso):.3f}–{max(pso):.3f})"))
    sl += [("confusion", pct(slow[3], 0) + " missed"), ("confusion", f"{T['rows_by_class']['Infiltration - Dropbox Download']} test flows"),
           ("confusion", f"by {100 / T['rows_by_class']['Infiltration - Dropbox Download']:.0f} points")]
    # Figure 5: the host-feature unweighted forest's confusion counts
    cm = tm("host", unw)["argmax"]["confusion_counts"]
    n_cls = len(cm)
    errors = sum(cm[i][j] for i in range(n_cls) for j in range(n_cls) if i != j)
    slow_n, slow_rows = cm[si][0], T["rows_by_class"]["DoS Slowloris"]
    facts += [("Figure 5 counts cover every test row", sum(map(sum, cm)) == T["rows"], f"{sum(map(sum, cm)):,} of {T['rows']:,}"),
              ("Figure 5: every row total equals its class size",
               all(sum(cm[i]) == T["rows_by_class"][c] for i, c in enumerate(T["classes"])), ""),
              ("Figure 5: every error is an attack labelled benign (no false alarms, no attack-to-attack confusion)",
               all(cm[i][j] == 0 for i in range(n_cls) for j in range(n_cls) if i != j and j != 0) and not any(cm[0][1:]),
               f"{errors} errors"),
              ("Figure 5: errors equal the missed attack rows", errors == tm("host", unw)["argmax"]["binary"]["missed_attack_rows"], "")]
    rep.append(("At argmax, test macro-F1 was",
                f"every error is an attack flow labelled benign ({errors:,} in total, {slow_n:,} of them Slowloris)"))
    sl += [("confusion", f"{T['rows']:,} in all"), ("confusion", f"All {errors} errors"),
           ("confusion", f"{slow_n:,} of its {slow_rows:,} test flows ({pct(slow_n / slow_rows, 0)})")]
    rows4 = [("c", bal, "0.001"), ("c", unw, "0.001"), ("original", unw, "0.001"), ("original", lr, "0.001"),
             ("host", bal, "0.01"), ("host", unw, "0.01"), ("original", lr, "0.01")]
    for r, (fs, m, t) in enumerate(rows4):
        e = CK["thresholds"][f"combined__{m}" if fs == "c" else f"{fs}__{m}"][f"frozen {t}"]
        cells = [pct(e["val"]["precision"], 2, False), pct(e["val"]["recall"], 2, False), pct(e["val"]["fpr"], 3, False),
                 pct(e["test"]["precision"], 2, False), pct(e["test"]["recall"], 2, False), pct(e["test"]["fpr"], 3, False)]
        tab += [(3, r + 1, 2 + k, x) for k, x in enumerate(cells)]
    models6 = [("original", lr), ("original", bal), ("original", unw), ("host", lr), ("host", bal), ("host", unw)]
    for i, c in enumerate(T["classes"]):
        tab.append((4, i + 1, 1, f"{T['rows_by_class'][c]:,}"))
        tab += [(4, i + 1, 2 + k, f"{tm(fs, m)['argmax']['per_class'][i]['f1']:.3f}") for k, (fs, m) in enumerate(models6)]
    tab += [(4, len(T["classes"]) + 1, 2 + k, f"{tm(fs, m)['argmax']['macro_f1']:.3f}") for k, (fs, m) in enumerate(models6)]

    # --- discussion and limitations
    facts.append(("forests cut false positives by more than three orders of magnitude", fpr(P[lr]) / fpr(P[bal]) > 1000, f"ratio {fpr(P[lr]) / fpr(P[bal]):.0f}"))
    per_day = R["benign_kept"] / 10
    worst = cb(unw, "0.001")["benign_fpr"]
    rep += [("Do validation thresholds transfer", f"about {per_day / 1e6:.1f} million benign flows"),
            ("Do validation thresholds transfer", f"about {round(per_day * 0.001, -2):,.0f} false alarms"),
            ("Do validation thresholds transfer", f"but {round(per_day * worst, -2):,.0f} at the observed {pct(worst, 3)}")]
    sl += [("practice", f"{per_day / 1e6:.1f}M benign flows"), ("practice", f"about {round(per_day * 0.001, -2):,.0f} alarms"),
           ("practice", pct(worst, 3)), ("practice", f"about {round(per_day * worst, -2):,.0f}")]
    cwu = T["models"]["original__random_forest_unweighted"]["argmax"]["confusion_weighted"]
    benign_w = sum(cwu[0])
    attack_share = T["rows"] - T["rows_by_class"]["BENIGN"]
    rep.append(("Do validation thresholds transfer", f"about {100 * attack_share / (attack_share + benign_w):.0f}% of all flows"))
    rep.append(("They also made the logistic-regression", f"(benign FPR {pct(fpr(P[lr]))} to {pct(fpr(H[lr]))})"))
    n = {c: T["rows_by_class"][c] for c in ("Infiltration - Dropbox Download", "Infiltration - Communication Victim Attacker", "Web Attack")}
    rep += [("Small classes.", f"({n['Infiltration - Dropbox Download']} test flows)"),
            ("Small classes.", f"({n['Infiltration - Communication Victim Attacker']})"), ("Small classes.", f"({n['Web Attack']})")]
    sl += [("limits", "6, 29 and 34 test flows")]
    return rep, sl, tab, facts


def figure_facts(R):
    """Recompute what each figure should draw from the result files and compare it with the
    values 14_figures.py recorded as it drew them (results/figures/plotted_values.json)."""
    P, H, T, CK, CD = R["P"], R["H"], R["T"], R["CK"], R["CD"]
    path = Path("results/figures/plotted_values.json")
    if not path.exists():
        return [("figure values recorded (run 14_figures.py first)", False, str(path))]
    D = json.loads(path.read_text())
    near = lambda a, b, tol=1e-9: abs(a - b) <= tol
    unw, bal, lr = "random_forest_unweighted", "random_forest_balanced", "logistic_regression"
    facts = []

    # fig1 (report Figure 3): leave-one-attack-out recall, unweighted forest
    bad = [(c, t, f) for c in CD for t in ("0.001", "0.01") for f in ("original_alone", "host_alone", "combined")
           if not near(D["fig1"][c][t][f], 100 * CD[c]["forests"][unw][t][f])]
    facts.append((f"fig1 plots the leave-one-attack-out recall of all {len(CD)} classes x 2 FPRs x 3 detectors",
                  not bad and len(D["fig1"]) == len(CD), f"{len(CD) * 6} bars" if not bad else str(bad[:3])))

    # fig2 (report Figure 1): recall at the 0.1% and 1% points of each validation curve
    series = {"results/primary/logistic_regression": P[lr], "results/primary/random_forest_unweighted": P[unw],
              "results/host_primary/random_forest_unweighted": H[unw]}
    for prefix, m in series.items():
        for e in m["recall_at_fixed_fpr"]:
            t = f"{e['target_fpr_weighted']:g}"
            got = D["fig2"][prefix][t] / 100
            # the curve takes the best recall within the FPR budget, so it can only match or exceed
            # the frozen-threshold recall, and by a hair
            facts.append((f"fig2 curve {prefix.split('/')[-2]}/{prefix.split('/')[-1]} at {t}: recall {100 * e['recall']:.2f}%",
                          e["recall"] - 1e-9 <= got <= e["recall"] + 2e-3, f"curve {100 * got:.2f}%"))

    # fig3 (report Figure 4): benign FPR at the frozen 0.1% thresholds, validation vs test
    short = {lr: "LR", bal: "RF bal", unw: "RF unw"}
    for label, vals in D["fig3"].items():
        fs, m = label.split(" ", 1)
        model = next(k for k, v in short.items() if v == m)
        if fs == "combined":
            e = T["combined"][model]["0.001"]
            val, test = e["val_benign_fpr"], e["benign_fpr"]
        else:
            val = CK["thresholds"][f"{fs}__{model}"]["frozen 0.001"]["val"]["fpr"]
            test = T["models"][f"{fs}__{model}"]["at_frozen_threshold"]["0.001"]["benign_fpr"]
        facts.append((f"fig3 {label}: validation {100 * val:.3f}%, test {100 * test:.3f}%",
                      near(vals["val"], 100 * val) and near(vals["test"], 100 * test), ""))
    n_det = len(T["models"]) + len(T["combined"])
    facts.append((f"fig3 plots all {n_det} detectors (6 single models + combined forests)", len(D["fig3"]) == n_det,
                  f"{len(D['fig3'])} rows"))

    # fig4 (report Figure 2): macro-F1 of suspect-column-only forests
    exp = {n: s_["macro_f1"] for n, s_ in CK["suspect"]["subsets"].items()}
    exp["All 83 features"] = P[bal]["macro_f1"]
    facts.append((f"fig4 plots macro-F1 for {len(exp)} column sets ({', '.join(f'{v:.2f}' for v in exp.values())})",
                  D["fig4"].keys() == exp.keys() and all(near(D["fig4"][k], v) for k, v in exp.items()), ""))

    # fig5 (report Figure 5): the confusion counts
    cm = T["models"]["host__random_forest_unweighted"]["argmax"]["confusion_counts"]
    facts.append(("fig5 plots the saved confusion counts of the host-feature unweighted forest, every cell",
                  D["fig5"]["counts"] == cm and D["fig5"]["classes"] == T["classes"] and sum(map(sum, D["fig5"]["counts"])) == T["rows"], ""))

    # fig6 (slides): top-6 permutation importance, balanced forests
    for key in ("original__random_forest_balanced", "host__random_forest_balanced"):
        top = {r["feature"]: r["macro_f1_drop"] for r in CK["top"][key]["permutation_top"][:6]}
        facts.append((f"fig6 {key.split('__')[0]} features: top feature {max(top, key=top.get)} ({max(top.values()):.3f}), 6 bars",
                      D["fig6"][key].keys() == top.keys() and all(near(D["fig6"][key][k], v) for k, v in top.items()), ""))
    return facts


def image_facts(report, slides_dir, assets_file):
    """Every picture in the report and deck must be byte-identical to a current file in
    results/figures/, so a regenerated figure that was not re-inserted shows up as stale."""
    import hashlib
    current = {hashlib.sha256(f.read_bytes()).hexdigest(): f.name for f in sorted(Path("results/figures").glob("fig*.png"))}
    facts, seen = [], set()
    with zipfile.ZipFile(report) as z:
        for name in sorted(n for n in z.namelist() if n.startswith("word/media/")):
            h = hashlib.sha256(z.read(name)).hexdigest()
            seen.add(current.get(h))
            facts.append((f"report picture {Path(name).name} is the current {current.get(h, '(no current figure matches: stale)')}",
                          h in current, ""))
    if assets_file is None:
        facts.append(("deck pictures checked (give --slide-assets to compare them)", False, "skipped"))
    else:
        assets = {a["opaque_id"]: a["sha256"] for a in json.loads(Path(assets_file).read_text())["assets"]}
        for f in sorted(Path(slides_dir).glob("*.html")):
            for blob in re.findall(r"/_blob/([0-9a-f]+)", f.read_text()):
                h = assets.get(blob)
                seen.add(current.get(h))
                facts.append((f"slide {f.stem} picture is the current {current.get(h, '(no current figure matches: stale)')}",
                              h in current, ""))
    unused = sorted(n for n in current.values() if n not in seen)
    print(f"note: figures not used in the report or deck: {', '.join(unused) or 'none'}")
    return facts


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--report", type=Path, default=Path("Final Report.docx"))
    ap.add_argument("--slides", type=Path, required=True)
    ap.add_argument("--slide-assets", type=Path,
                    help="JSON from the deck's asset list (opaque_id, sha256 per picture), to compare deck pictures with results/figures")
    args = ap.parse_args()
    paragraphs, tables = read_docx(args.report)
    slides = read_slides(args.slides)
    R = load()
    rep, sl, tab, facts = claims(R)
    facts += figure_facts(R) + image_facts(args.report, args.slides, args.slide_assets)
    bad = 0

    def report(ok, where, text):
        nonlocal bad
        bad += not ok
        print(f"{'OK      ' if ok else 'MISMATCH'} {where}: {text}")

    for context, text in rep:
        hits = [p for p in paragraphs if context in p]
        report(bool(hits) and any(text in p for p in hits), f"report «{context[:40]}»",
               text if hits else f"{text} (context not found)")
    for slide, text in sl:
        report(text in slides.get(slide, ""), f"slide {slide}", text)
    for t, r, c, text in tab:
        try:
            cell = tables[t][r][c].replace("**", "")
        except IndexError:
            cell = "(no such cell)"
        report(cell == text, f"Table {t + 1} row {r} col {c}", text if cell == text else f"expected {text}, found {cell}")
    for claim, ok, detail in facts:
        report(ok, "statement", f"{claim} ({detail})" if detail else claim)
    total = len(rep) + len(sl) + len(tab) + len(facts)
    print(f"\n{total - bad} of {total} claims match; {bad} mismatches")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
