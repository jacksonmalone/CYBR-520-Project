"""Step 14: figures for the report, from saved results only (no data or model is reloaded).

Usage:
    python 14_figures.py      # writes results/figures/*.png

fig1_loao_recall.png        recall on each left-out attack class, original vs host vs
                            combined forest (unweighted), at 0.1% and 1% benign FPR
fig2_detection_curve.png    recall against benign FPR on validation (log scale), with
                            the 0.1% and 1% targets
fig3_fpr_val_vs_test.png    benign FPR at the frozen 0.1% thresholds, validation vs test
fig4_suspect_columns.png    validation macro-F1 of forests trained on suspect columns only
fig5_confusion_test.png     test-set confusion matrix (raw row counts; shading = row %) of the host-feature unweighted
                            forest, from the single test evaluation
fig6_feature_importance.png top 6 features by permutation importance, balanced forests,
                            original vs host features
plotted_values.json         the numbers every figure draws, checked by 15_check_report_numbers.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

OUT = Path("results/figures")
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"   # validated categorical slots 1-3
TEXT, TEXT2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
plt.rcParams.update({
    "font.family": "Helvetica", "font.size": 9, "axes.edgecolor": AXIS,
    "axes.labelcolor": TEXT, "xtick.color": TEXT2, "ytick.color": TEXT2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 10,
    "axes.titleweight": "bold", "axes.titlecolor": TEXT, "legend.frameon": False,
    "savefig.dpi": 200, "savefig.bbox": "tight",
})
PLOTTED = {}      # the values each figure draws, saved for 15_check_report_numbers.py
SHORT = {"Infiltration - Communication Victim Attacker": "Inf. Comm. Victim Attacker",
         "Infiltration - Dropbox Download": "Inf. Dropbox Download",
         "Infiltration - NMAP Portscan": "Inf. NMAP Portscan"}


def grid(ax, axis="x"):
    ax.grid(axis=axis, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)


def fig1() -> None:
    results = json.loads(Path("results/combined_detectors/metrics.json").read_text())
    results = sorted(results, key=lambda r: r["left_out"], reverse=True)
    names = [SHORT.get(r["left_out"], r["left_out"]) for r in results]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 4.6), sharey=True)
    y = np.arange(len(results))
    h = 0.26
    for ax, key, label in zip(axes, ("0.001", "0.01"), ("0.1%", "1%")):
        for k, (field, color, name) in enumerate((
                ("original_alone", BLUE, "Original features"),
                ("host_alone", ORANGE, "Host features"),
                ("combined", AQUA, "Combined"))):
            values = [100 * r["forests"]["random_forest_unweighted"][key][field]
                      for r in results]
            ax.barh(y + (1 - k) * h, values, height=h - 0.03, color=color, label=name)
            for r, v in zip(results, values):
                PLOTTED.setdefault("fig1", {}).setdefault(r["left_out"], {}).setdefault(key, {})[field] = v
        ax.set_xlim(0, 100)
        ax.set_xticks([0, 25, 50, 75, 100])
        ax.set_xlabel("Recall on left-out class (%)")
        ax.set_title(f"At {label} benign false-positive rate", loc="left")
        grid(ax)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(names)
    axes[0].legend(loc="upper center", bbox_to_anchor=(1.05, -0.13), ncol=3)
    fig.savefig(OUT / "fig1_loao_recall.png")
    plt.close(fig)


def weighted_curve(path: Path):
    d = np.load(path)
    s, attack, w = d["attack_score"], d["y_true"] != 0, d["weight"]
    order = np.argsort(-s, kind="stable")
    s, attack, w = s[order], attack[order], w[order]
    last = np.flatnonzero(np.r_[s[1:] != s[:-1], True])
    tp = np.cumsum(attack)[last] / attack.sum()
    fp = np.cumsum(np.where(attack, 0, w))[last] / w[~attack].sum()
    return fp, tp


def fig2() -> None:
    fig, ax = plt.subplots(figsize=(6.0, 3.6))
    series = (("results/primary/logistic_regression", BLUE, "Logistic regression, original"),
              ("results/primary/random_forest_unweighted", ORANGE, "Random Forest, original"),
              ("results/host_primary/random_forest_unweighted", AQUA, "Random Forest, host"))
    for prefix, color, name in series:
        fp, tp = weighted_curve(Path(prefix + "_val_predictions.npz"))
        keep = fp > 0
        PLOTTED.setdefault("fig2", {})[prefix] = {
            t: float(100 * tp[fp <= float(t)].max()) for t in ("0.001", "0.01")}
        ax.plot(100 * fp[keep], 100 * tp[keep], color=color, linewidth=2, label=name)
    for x, text, side in ((0.1, "0.1% target ", "right"), (1, " 1% target", "left")):
        ax.axvline(x, color=AXIS, linewidth=1, linestyle="--")
        ax.text(x, 96, text, color=TEXT2, fontsize=8, ha=side)
    ax.set_xscale("log")
    ax.set_xlim(1e-3, 100)
    ax.set_ylim(80, 100.5)
    ax.set_xlabel("Benign false-positive rate, weighted (%, log scale)")
    ax.set_ylabel("Attack recall (%)")
    ax.set_title("Detection rate against false alarms (validation, all classes seen)",
                 loc="left")
    grid(ax, "both")
    ax.legend(loc="lower left")
    fig.savefig(OUT / "fig2_detection_curve.png")
    plt.close(fig)


def fig3() -> None:
    freeze_metrics = json.loads(Path("results/feature_checks/checks.json").read_text())
    rows = []
    for key, entry in freeze_metrics["thresholds"].items():
        fs, model = key.split("__")
        short = {"logistic_regression": "LR", "random_forest_balanced": "RF bal",
                 "random_forest_unweighted": "RF unw"}[model]
        e = entry["frozen 0.001"]
        rows.append((f"{fs} {short}", 100 * e["val"]["fpr"], 100 * e["test"]["fpr"]))
    rows = rows[::-1]
    PLOTTED["fig3"] = {label: {"val": v, "test": t} for label, v, t in rows}
    fig, ax = plt.subplots(figsize=(6.0, 3.4))
    y = np.arange(len(rows))
    for i, (_, v, t) in enumerate(rows):
        ax.plot([v, t], [i, i], color=AXIS, linewidth=1.5, zorder=1)
    ax.scatter([r[1] for r in rows], y, s=40, color=BLUE, label="Validation (where set)",
               zorder=2, edgecolor="white", linewidth=1)
    ax.scatter([r[2] for r in rows], y, s=40, color=ORANGE, label="Test", zorder=3,
               edgecolor="white", linewidth=1)
    for i, (_, v, t) in enumerate(rows):
        right = t >= v                      # label the test dot on its outer side
        ax.text(t + (0.009 if right else -0.009), i, f"{t:.3f}%", va="center", fontsize=8,
                color=TEXT2, ha="left" if right else "right")
    ax.axvline(0.1, color=TEXT2, linewidth=1, linestyle="--")
    ax.text(0.102, len(rows) - 0.25, "0.1% target", color=TEXT2, fontsize=8, va="center")
    ax.set_ylim(-0.6, len(rows) + 0.1)
    ax.set_yticks(y)
    ax.set_yticklabels([r[0] for r in rows])
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, 0.28)
    ax.set_xlabel("Benign false-positive rate, weighted (%)")
    ax.set_title("Frozen 0.1% thresholds: validation vs test", loc="left")
    grid(ax)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2)
    fig.savefig(OUT / "fig3_fpr_val_vs_test.png")
    plt.close(fig)


def fig4() -> None:
    checks = json.loads(Path("results/feature_checks/checks.json").read_text())
    primary = json.loads(Path("results/primary/metrics.json").read_text())
    items = [(name, s["macro_f1"]) for name, s in checks["suspect"]["subsets"].items()]
    items.append(("All 83 features", primary["random_forest_balanced"]["macro_f1"]))
    PLOTTED["fig4"] = dict(items)
    fig, ax = plt.subplots(figsize=(6.0, 2.6))
    y = np.arange(len(items))[::-1]
    ax.barh(y, [v for _, v in items], height=0.6, color=BLUE)
    for yi, (_, v) in zip(y, items):
        ax.text(v + 0.01, yi, f"{v:.2f}", va="center", fontsize=8, color=TEXT)
    ax.set_yticks(y)
    ax.set_yticklabels([n for n, _ in items])
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, 1.08)
    ax.set_xlabel("Validation macro-F1 (13 classes)")
    ax.set_title("Forests trained on possible fingerprint columns only", loc="left")
    grid(ax)
    fig.savefig(OUT / "fig4_suspect_columns.png")
    plt.close(fig)


def fig5() -> None:
    test = json.loads(Path("results/test_evaluation/metrics.json").read_text())
    classes = test["classes"]
    names = [SHORT.get(c, c).replace("Comm. Victim Attacker", "Comm. Victim Att.")
             for c in classes]
    cm = np.array(test["models"]["host__random_forest_unweighted"]["argmax"]
                  ["confusion_counts"], float)
    PLOTTED["fig5"] = {"classes": list(classes), "counts": cm.astype(int).tolist()}
    share = cm / cm.sum(axis=1, keepdims=True) * 100
    ramp = LinearSegmentedColormap.from_list("blue", ["#ffffff", "#cfe0f7", BLUE, "#0d3c78"])
    fig, ax = plt.subplots(figsize=(9.4, 7.0))
    ax.imshow(share, cmap=ramp, vmin=0, vmax=100)
    for i in range(len(classes)):
        for j in range(len(classes)):
            ax.text(j, i, f"{int(cm[i, j]):,}", ha="center", va="center",
                    fontsize=6.5, color="white" if share[i, j] > 55 else TEXT)
    ax.set_xticks(range(len(classes)))
    ax.set_xticklabels(names, rotation=60, ha="right", fontsize=8)
    ax.set_yticks(range(len(classes)))
    ax.set_yticklabels([f"{n} ({int(cm[i].sum()):,})" for i, n in enumerate(names)], fontsize=8)
    ax.set_xlabel("Predicted class")
    ax.set_ylabel("True class (test rows)")
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0)
    fig.savefig(OUT / "fig5_confusion_test.png")
    plt.close(fig)


def fig6() -> None:
    top = json.loads(Path("results/feature_checks/checks.json").read_text())["top"]
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.6))
    for ax, key, title, color in zip(
            axes, ("original__random_forest_balanced", "host__random_forest_balanced"),
            ("Original features", "Host features"), (BLUE, ORANGE)):
        rows = top[key]["permutation_top"][:6][::-1]
        PLOTTED.setdefault("fig6", {})[key] = {r["feature"]: r["macro_f1_drop"] for r in rows}
        ax.barh(range(len(rows)), [r["macro_f1_drop"] for r in rows], color=color, height=0.6)
        ax.set_yticks(range(len(rows)))
        ax.set_yticklabels([r["feature"] for r in rows], fontsize=9)
        for k, r in enumerate(rows):
            ax.text(r["macro_f1_drop"] + 0.002, k, f"{r['macro_f1_drop']:.3f}", va="center",
                    fontsize=8, color=TEXT)
        ax.set_title(f"{title} (balanced forest)", loc="left")
        ax.set_xlim(0, 0.11)
        ax.set_xlabel("Drop in macro-F1 when shuffled")
        ax.tick_params(axis="y", length=0)
        grid(ax)
    fig.tight_layout(w_pad=3)
    fig.savefig(OUT / "fig6_feature_importance.png")
    plt.close(fig)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for f in (fig1, fig2, fig3, fig4, fig5, fig6):
        f()
        print(f"{f.__name__} done", flush=True)
    (OUT / "plotted_values.json").write_text(json.dumps(PLOTTED, indent=1))


if __name__ == "__main__":
    main()
