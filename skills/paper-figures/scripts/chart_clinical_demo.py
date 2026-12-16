#!/usr/bin/env python3
"""Clinical-AI chart patterns seen across surgical and medical AI papers, drawn with synthetic numbers.
Usage: python chart_clinical_demo.py --out OUT_DIR [--theme clin-amber-navy]
Panels: (a) ROC curves with a spread band and the AUC written in the legend, (b) small-multiple bars where every
comparator shares one colour and the proposed model gets its own, (c) ablation as dots per run with the mean as a
diamond and a zero line, (d) a timeline ribbon of predicted against reference phases. All values are fictional."""
from __future__ import annotations
import argparse
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch
from research_figures import apply_paper_style, panel_label, save_figure
import themes


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default="."); ap.add_argument("--theme", default="clin-amber-navy")
    a = ap.parse_args(); th = themes.get(a.theme); apply_paper_style(); cat = themes.apply_to_charts(th)
    ink = "#" + th.ink; ours = "#" + th.fills[0]; other = "#" + th.fills[3]; rng = np.random.default_rng(7)
    plt.rcParams.update({"font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "legend.fontsize": 6.5, "axes.titlesize": 7.5})
    plt.rcParams["axes.grid"] = False
    fig = plt.figure(figsize=(7.2, 5.4)); gs = fig.add_gridspec(3, 6, height_ratios=[1.15, 1, 0.5], hspace=0.75, wspace=1.4)

    ax = fig.add_subplot(gs[0, 0:2]); x = np.linspace(0, 1, 200)                         # (a) ROC with band
    for (name, k), c in zip((("Class A", 9), ("Class B", 6), ("Class C", 4)), cat[2:5]):
        y = 1 - (1 - x) ** k; sd = 0.05 * np.sin(np.pi * x) + 0.01
        ax.plot(x, y, color=c, lw=1.1, label=f"{name}  {np.trapezoid(y, x):.3f}"); ax.fill_between(x, np.clip(y - sd, 0, 1), np.clip(y + sd, 0, 1), color=c, alpha=0.18, lw=0)
    ax.set(xlabel="1 - specificity", ylabel="Sensitivity", xlim=(-0.02, 1.02), ylim=(0, 1.03)); ax.set_title("Train: site 1  \u2192  Test: site 2")
    ax.legend(title="AUC", frameon=False, loc="lower right", title_fontsize=6.5); panel_label(ax, "a", x=-0.22)

    names = ["Model 1", "Model 2", "Model 3", "Model 4", "Proposed"]                      # (b) highlight bars, small multiples
    for j, ds in enumerate(("Dataset 1", "Dataset 2")):
        ax = fig.add_subplot(gs[0, 2 + 2 * j:4 + 2 * j]); v = np.r_[rng.uniform(0.35, 0.8, 4), rng.uniform(0.82, 0.93)]
        ax.bar(range(5), v, color=[other] * 4 + [ours], width=0.78); ax.set_ylim(0, 1); ax.set_title(ds)
        ax.set_xticks(range(5)); ax.set_xticklabels(names, rotation=40, ha="right"); ax.spines[["top", "right"]].set_visible(False)
        if j == 0: ax.set_ylabel("Accuracy"); panel_label(ax, "b", x=-0.24)
        else: ax.legend(handles=[Patch(color=ours, label="Proposed"), Patch(color=other, label="Comparators")], frameon=False, loc="upper left", bbox_to_anchor=(-0.02, 1.02))

    ax = fig.add_subplot(gs[1, 0:3]); rows = ["Full model", "Without part 1", "Without part 2", "Without part 3"]   # (c) ablation dots
    for i, (lab, mu) in enumerate(zip(rows, (0, -1.5, -3.5, -18))):
        d = rng.normal(mu, 3.2, 10); d = d - d.mean() + mu; c = cat[(i + 1) % len(cat)]
        ax.scatter(d, np.full(10, i) + rng.uniform(-0.08, 0.08, 10), s=7, color=c, alpha=0.75, lw=0); ax.scatter([d.mean()], [i], marker="d", s=34, color=c, edgecolor=ink, lw=0.4, zorder=3)
    ax.axvline(0, color="#" + th.muted, lw=0.7, ls="--"); ax.set_yticks(range(4)); ax.set_yticklabels(rows); ax.invert_yaxis()
    ax.set_xlabel("Change in PPV against the full model (points); dot: one run, diamond: mean"); panel_label(ax, "c", x=-0.3)

    ax = fig.add_subplot(gs[1, 3:6]); xs = np.arange(1, 11)                               # ordered setting: a ramp, not a rainbow
    ramp = plt.get_cmap("Blues")(np.linspace(0.35, 0.95, 4))
    for i, (shots, c) in enumerate(zip((0, 8, 16, 32), ramp)):
        ax.bar(np.arange(4) + (i - 1.5) * 0.2, np.clip(rng.uniform(0.45, 0.6, 4) + 0.08 * i, 0, 1), width=0.2, color=c, label=f"{shots}-shot")
    ax.set_xticks(range(4)); ax.set_xticklabels([f"Dataset {i}" for i in range(1, 5)]); ax.set_ylim(0, 1); ax.set_ylabel("F1 score")
    ax.legend(frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.2), columnspacing=1, handlelength=1); ax.spines[["top", "right"]].set_visible(False); panel_label(ax, "d", x=-0.16)

    ax = fig.add_subplot(gs[2, :]); n = 600; ref = np.repeat([0, 1, 2, 3, 2, 4], [80, 140, 90, 120, 60, 110]); pred = ref.copy()   # (e) phase ribbon
    for s in rng.integers(0, n - 12, 14): pred[s:s + rng.integers(3, 12)] = rng.integers(0, 5)
    cm = plt.matplotlib.colors.ListedColormap(list(cat[:5]))
    ax.imshow(np.vstack([ref, pred]), aspect="auto", cmap=cm, interpolation="nearest", extent=(0, n / 60, 2, 0), vmin=0, vmax=4)
    ax.axhline(1, color="white", lw=2); ax.set_yticks([0.5, 1.5]); ax.set_yticklabels(["Reference", "Predicted"]); ax.set_xlabel("Time (min)"); ax.tick_params(length=0, axis="y")
    for s in ax.spines.values(): s.set_visible(False)
    ax.legend(handles=[Patch(color=cat[i], label=f"Phase {i + 1}") for i in range(5)], frameon=False, ncol=5, loc="lower center", bbox_to_anchor=(0.5, 1.02), handlelength=1, columnspacing=1.2); panel_label(ax, "e", x=-0.09, y=1.1)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); print(save_figure(fig, out / "clinical_patterns"))


if __name__ == "__main__":
    main()
