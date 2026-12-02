"""Summarises all finished runs: tables (results/summary.md, summary.json) and figures.

Pre-specified primary comparison: E3 vs E2 (same augmentation budget) on test macro-F1 and on
test recall of the CGDA-targeted classes. Everything else is secondary.
Usage: python analyze.py [--quick]
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import yaml
from scipy.stats import spearmanr, ttest_rel

from cgda.class_names import GTSRB_CLASSES

cfg = yaml.safe_load(open("config.yaml"))
RES = Path(cfg["results_dir"] + ("_quick" if "--quick" in sys.argv else ""))
EXPS = cfg["experiments"]
NAMES = {"E0": "E0 - No augmentation", "E1": "E1 - Baseline", "E2": "E2 - Uniform augmentation", "E3": "E3 - CGDA"}
COLORS = {"E0": "#9aa5b1", "E1": "#257de0", "E2": "#f47230", "E3": "#00b894"}

guide = json.loads((RES / "cgda_probs.json").read_text())
runs = {e: {} for e in EXPS}
for f in sorted((RES / "runs").glob("*.json")):
    d = json.loads(f.read_text())
    runs[d["experiment"]][d["seed"]] = d
seeds = sorted(set.intersection(*[set(runs[e]) for e in EXPS]))  # seeds finished for every experiment
assert seeds, "No seed has finished all experiments yet"

targeted = guide["targeted_classes"]
oof_rec = np.diag(np.array(guide["oof_confusion_matrix"])) / np.array(guide["oof_confusion_matrix"]).sum(1)
hardest5 = [int(c) for c in np.argsort(oof_rec)[:5]]  # chosen from out-of-fold results, not from any E run


def per_seed(e, fn):
    return np.array([fn(runs[e][s]) for s in seeds])


METRICS = {
    "Test accuracy": lambda r: r["test"]["accuracy"] * 100,
    "Test macro-F1": lambda r: r["test"]["macro_f1"] * 100,
    "Test macro-recall": lambda r: r["test"]["macro_recall"] * 100,
    "Recall, 10 targeted classes": lambda r: np.mean([r["test"]["per_class_recall"][c] for c in targeted]) * 100,
    "Recall, 5 hardest classes": lambda r: np.mean([r["test"]["per_class_recall"][c] for c in hardest5]) * 100,
}
PAIRS = [("E3", "E2"), ("E3", "E1"), ("E2", "E1"), ("E1", "E0"), ("E2", "E0"), ("E3", "E0")]
PRIMARY = {("E3", "E2", "Test macro-F1"), ("E3", "E2", "Recall, 10 targeted classes")}

summary = {"seeds": seeds, "targeted_classes": targeted, "hardest5_oof": hardest5, "table": {}, "paired": []}
md = [f"# Results ({len(seeds)} seeds: {seeds})\n",
      f"E2 uses p = {guide['budget_matched_p']:.4f}. Targeted classes (E3): " + ", ".join(guide["targeted_names"]) + ".",
      "Hardest 5 classes (lowest out-of-fold recall): " + ", ".join(GTSRB_CLASSES[c] for c in hardest5) + ".\n",
      "## Mean ± SD over seeds (%)\n", "| Experiment | " + " | ".join(METRICS) + " |", "|---" * (len(METRICS) + 1) + "|"]
for e in EXPS:
    vals = {m: per_seed(e, fn) for m, fn in METRICS.items()}
    summary["table"][e] = {m: [float(v.mean()), float(v.std(ddof=1)) if len(v) > 1 else 0.0] for m, v in vals.items()}
    md.append(f"| {NAMES[e]} | " + " | ".join(f"{v.mean():.2f} ± {v.std(ddof=1) if len(v) > 1 else 0:.2f}" for v in vals.values()) + " |")

md += ["\n## Paired differences across seeds (B − A, points)\n", "| Comparison | Type | Metric | Mean Δ | Seeds where B > A | p (paired t) |", "|---|---|---|---|---|---|"]
for b, a in PAIRS:
    for m, fn in METRICS.items():
        kind = "primary" if (b, a, m) in PRIMARY else "secondary"
        vb, va = per_seed(b, fn), per_seed(a, fn)
        d = vb - va
        p = float(ttest_rel(vb, va).pvalue) if len(seeds) > 1 else float("nan")
        summary["paired"].append({"b": b, "a": a, "type": kind, "metric": m, "mean_diff": float(d.mean()), "b_wins": int((d > 0).sum()), "p": p})
        md.append(f"| {b} − {a} | {kind} | {m} | {d.mean():+.2f} | {(d > 0).sum()}/{len(seeds)} | {p:.3f} |")

# Does the out-of-fold ranking predict test difficulty better than a single validation fold?
def f1(C):
    C = np.array(C)
    return 2 * np.diag(C) / np.maximum(C.sum(0) + C.sum(1), 1)


test_diff = [1 - f1(runs["E1"][s]["test"]["confusion_matrix"]) for s in seeds]
rho_oof = [spearmanr(guide["adjusted_score"], t)[0] for t in test_diff]
rho_val = [spearmanr(1 - f1(runs["E1"][s]["val"]["confusion_matrix"]), t)[0] for s, t in zip(seeds, test_diff)]
summary["spearman_vs_E1_test"] = {"out_of_fold": [float(x) for x in rho_oof], "single_val_fold": [float(x) for x in rho_val]}
md += ["\n## How well does each difficulty ranking predict test difficulty? (Spearman ρ with E1 test 1 − F1)\n",
       f"- Out-of-fold (used by CGDA): mean {np.mean(rho_oof):.2f} (per seed {np.round(rho_oof, 2).tolist()})",
       f"- Single validation fold: mean {np.mean(rho_val):.2f} (per seed {np.round(rho_val, 2).tolist()})"]

md += ["\n## Test recall per targeted class (mean over seeds, %)\n", "| Class | " + " | ".join(EXPS) + " |", "|---" * (len(EXPS) + 1) + "|"]
for c in targeted:
    md.append(f"| {GTSRB_CLASSES[c]} | " + " | ".join(f"{np.mean([runs[e][s]['test']['per_class_recall'][c] for s in seeds]) * 100:.1f}" for e in EXPS) + " |")

(RES / "summary.md").write_text("\n".join(md) + "\n")
(RES / "summary.json").write_text(json.dumps(summary, indent=2))

# Figures
fig_dir = RES / "figures"; fig_dir.mkdir(exist_ok=True)
fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))
for ax, m in zip(axes, ["Test macro-F1", "Recall, 10 targeted classes", "Recall, 5 hardest classes"]):
    means = [summary["table"][e][m][0] for e in EXPS]; sds = [summary["table"][e][m][1] for e in EXPS]
    ax.bar(EXPS, means, yerr=sds, capsize=4, color=[COLORS[e] for e in EXPS])
    lo = min(means) - 3 * max(max(sds), 0.5)
    ax.set_ylim(lo, 100); ax.set_title(m); ax.grid(axis="y", color="#e5e5e5"); ax.set_axisbelow(True)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(fig_dir / "overview.png", dpi=180)

fig, ax = plt.subplots(figsize=(12, 4.2))
x = np.arange(len(targeted)); w = 0.2
for i, e in enumerate(EXPS):
    ax.bar(x + (i - 1.5) * w, [np.mean([runs[e][s]["test"]["per_class_recall"][c] for s in seeds]) * 100 for c in targeted], w * 0.92, color=COLORS[e], label=NAMES[e])
ax.set_xticks(x); ax.set_xticklabels([GTSRB_CLASSES[c] for c in targeted], rotation=25, ha="right", fontsize=9)
ax.set_ylabel("Test recall (%)"); ax.set_ylim(50, 101); ax.grid(axis="y", color="#e5e5e5"); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(frameon=False, ncol=4, loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=9)
fig.tight_layout(); fig.savefig(fig_dir / "targeted_recall.png", dpi=180)

print("\n".join(md))
