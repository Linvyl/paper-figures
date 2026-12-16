#!/usr/bin/env python3
"""Produce synthetic preview figures to exercise the skill's plotting utilities.

Usage: python scripts/chart_demo.py --out /tmp/research-figures
All values are fictional and are for aesthetic testing only.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from research_figures import (
    CORRECTNESS_COLORS, LEAKAGE_COLORS, annotated_heatmap, apply_paper_style,
    category_styles, draw_pareto_frontier, dumbbell, layered_area, paired_delta_bars,
    panel_label, paper_figure, save_figure,
)


def draw_delta(out: Path) -> None:
    panels = [
        ("Reasoning", [-8.2, -15.4, -5.0, -10.3, -2.8, -7.7], [-16.5, -24.2, -10.1, -17.5, -3.7, -18.2]),
        ("Code tasks", [-3.2, -7.4, -4.9, -12.6, -10.2, -18.0], [-6.2, -4.3, -7.8, -15.4, -16.7, -22.4]),
        ("Knowledge", [-6.7, -11.8, -3.3, -8.0, 2.5, -4.6], [-13.5, -17.7, -5.3, -13.6, -24.4, -28.2]),
    ]
    notes = [
        ("What it shows", "Illustrative score changes for three settings, separated by two example outcome groups."),
        ("How to read", "Light blue shows Group A, dark blue Group B. Values to the left of zero fall below the reference."),
        ("Takeaway", "In these fictional values, Group B usually declines more, a pattern visible in the darker bars."),
        ("Used for", "Example of paired signed horizontal bars and aligned panels."),
    ]
    fig, axs = paper_figure(ncols=3, width="text", plot_height=2.08,
                            notes=notes, sharey=True, left=.15, right=.99, top=.88, wspace=.11)
    y = [5, 4, 2.5, 1.5, 0, -1]
    labels = ["Approach 1", "Approach 2"] * 3
    for i, (ax, (name, a, b)) in enumerate(zip(axs[0], panels)):
        paired_delta_bars(ax, labels, a, b, positions=y, labels_visible=i == 0)
        ax.set_title(name, pad=6)
        ax.set_xlim(-41, 13)
        ax.set_xticks([-40, -20, 0])
    axs[0, 1].set_xlabel("Difference from reference (score points)")
    fig.legend(handles=[Patch(facecolor=CORRECTNESS_COLORS[0], label="Group A"),
                        Patch(facecolor=CORRECTNESS_COLORS[1], label="Group B")],
               ncol=2, loc="upper center", bbox_to_anchor=(0.56, .985))
    save_figure(fig, out / "01_paired_differences", ("png", "pdf"))
    plt.close(fig)


def draw_tradeoff(out: Path) -> None:
    styles = category_styles(["Method A", "Method B", "Method C", "Method D", "Method E"])
    datasets = [
        ("System A", {"Method A": (14, .44), "Method B": (30, .56), "Method C": (45, .63), "Method D": (67, .68), "Method E": (83, .73)}),
        ("System B", {"Method A": (17, .42), "Method B": (33, .56), "Method C": (46, .59), "Method D": (69, .65), "Method E": (89, .70)}),
        ("System C", {"Method A": (12, .41), "Method B": (29, .52), "Method C": (50, .63), "Method D": (65, .66), "Method E": (90, .72)}),
    ]
    notes = [
        ("What it shows", "Illustrative performance versus compute in three fictional systems. Each point is a different method."),
        ("How to read", "Up and left is better. The gray step line is the best deployable accuracy reached for each compute budget."),
        ("Takeaway", "These made-up examples show how the Pareto curve distinguishes useful trade-offs from dominated choices."),
        ("Used for", "Example of comparative Pareto panels with restrained background and meaningful references."),
    ]
    fig, axs = paper_figure(ncols=3, sharey=True, width="text", plot_height=2.10,
                            notes=notes, left=.10, right=.985, top=.88, wspace=.12)
    for ax, (name, pts) in zip(axs[0], datasets):
        ax.axhline(.70, color="#888888", lw=.65, ls="--", zorder=1)
        ax.fill_between([0, 100], [.70, .70], [.82, .82], color="#2a9d8f", alpha=.07, lw=0)
        draw_pareto_frontier(ax, list(pts.values()))
        for method, (cost, acc) in pts.items():
            style = styles[method]
            ax.scatter(cost, acc, s=26, marker=style["marker"],
                       color=style["color"], edgecolor="white", lw=.42, zorder=4)
        ax.set_xlim(0, 105)
        ax.set_ylim(.35, .82)
        ax.set_xticks([0, 25, 50, 75, 100])
        ax.set_xticklabels(["0", "25", "50", "75", "100%"])
        ax.set_title(name, pad=7)
    axs[0, 0].set_ylabel("Accuracy")
    axs[0, 1].set_xlabel("Compute (% of reference)")
    handles = [Line2D([], [], color=styles[name]["color"], marker=styles[name]["marker"],
                      linestyle="", markersize=4, label=name) for name in styles]
    handles.append(Line2D([], [], color="#999999", lw=.9, label="Pareto frontier"))
    fig.legend(handles=handles, loc="upper center", ncol=6, bbox_to_anchor=(.53, .99),
               columnspacing=.6, handletextpad=.2)
    save_figure(fig, out / "02_compute_tradeoffs", ("png", "pdf"))
    plt.close(fig)


def draw_area(out: Path) -> None:
    x = np.linspace(2.5, 97.5, 20)
    primary = [
        np.array([3, 4, 5, 5, 6, 6, 7, 6, 8, 7, 8, 9, 8, 10, 12, 14, 13, 11, 5, 1]),
        np.array([3, 2, 3, 4, 4, 3, 3, 3, 4, 3, 4, 3, 4, 3, 2, 3, 2, 1, 1, 0]),
        np.array([1, 2, 3, 3, 4, 3, 4, 5, 5, 6, 5, 6, 6, 5, 4, 3, 3, 2, 1, 0]),
        np.zeros(20),
    ]
    extra = [
        np.array([26, 32, 30, 20, 17, 19, 16, 21, 19, 18, 22, 20, 18, 15, 18, 20, 16, 19, 25, 4]),
        np.array([20, 15, 12, 10, 8, 10, 11, 8, 9, 7, 8, 7, 6, 5, 5, 3, 2, 2, 1, 0]),
        np.array([13, 12, 14, 9, 8, 6, 6, 5, 4, 6, 5, 4, 5, 3, 3, 3, 2, 2, 1, 0]),
        np.array([3, 3, 2, 2, 2, 1, 2, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]),
    ]
    names = ["System A", "System B", "System C", "System D"]
    notes = [
        ("What it shows", "Illustrative primary and additional event rates as sampling position changes."),
        ("How to read", "Dark red is the primary rate. Salmon fills only the extra portion needed to reach the total."),
        ("Takeaway", "Synthetic System A has the largest total area; System D remains close to zero."),
        ("Used for", "Example of nested-area small multiples and a shared percent scale."),
    ]
    fig, axs = paper_figure(ncols=4, sharey=True, width="text", plot_height=1.65,
                            notes=notes, left=.085, right=.99, top=.83, wspace=.10)
    for ax, name, p, e in zip(axs[0], names, primary, extra):
        layered_area(ax, x, p, p + e)
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 50)
        ax.set_xticks([0, 50, 100])
        ax.set_title(name, color="#ad421e" if name == "System A" else "#276f8f")
    axs[0, 0].set_ylabel("Event rate (%)")
    axs[0, 1].set_xlabel("Sampling position (% of sequence)")
    fig.legend(handles=[Patch(facecolor=LEAKAGE_COLORS[0], label="Primary"),
                        Patch(facecolor=LEAKAGE_COLORS[1], label="Additional")],
               loc="upper center", ncol=2, bbox_to_anchor=(.53, .995))
    save_figure(fig, out / "03_layered_areas", ("png", "pdf"))
    plt.close(fig)


def draw_heatmap(out: Path) -> None:
    rng = np.random.default_rng(12)
    models = ["M1", "M2", "M3", "M4", "M5"]
    methods = ["Method A", "Method B", "Method C", "Method D", "Method E", "Method F"]
    matrices = []
    for scale in [0.45, 0.22, 0.18]:
        a = rng.uniform(0, scale, size=(len(methods), len(models)))
        a[4, 3] = np.nan
        matrices.append(a)
    notes = [
        ("What it shows", "Synthetic efficiency scores for six methods and five models in three illustrative domains."),
        ("How to read", "Darker cells are higher values. Bold cells are per-model maxima. Gray dash cells were not observed."),
        ("Takeaway", "The made-up first domain has a broader efficiency range than the remaining domains."),
        ("Used for", "Example of tightly aligned numeric heatmaps with a consistent color scale."),
    ]
    fig, axs = paper_figure(ncols=3, sharey=True, width="text", plot_height=2.0,
                            notes=notes, left=.13, right=.915, top=.82, wspace=.12)
    titles = ["Domain I", "Domain II", "Domain III"]
    for i, (ax, matrix, title) in enumerate(zip(axs[0], matrices, titles)):
        im = annotated_heatmap(ax, matrix, methods, models, vmin=0, vmax=.5, fmt=".2f")
        ax.set_title(title, y=1.15)
        ax.tick_params(axis="x", labelsize=5.8)
        if i:
            ax.tick_params(axis="y", length=0, labelleft=False)
    bar = fig.colorbar(im, ax=list(axs[0]), fraction=.02, pad=.02, shrink=.87)
    bar.set_label("Efficiency (higher is better)", fontsize=6)
    bar.ax.tick_params(labelsize=6, length=2, width=.5)
    save_figure(fig, out / "04_numeric_heatmap", ("png", "pdf"))
    plt.close(fig)



def draw_trend_and_dumbbell(out: Path) -> None:
    x = np.linspace(0, 100, 9)
    first = np.array([.44, .51, .55, .58, .60, .61, .62, .64, .65])
    second = np.array([.48, .52, .54, .57, .59, .58, .61, .62, .64])
    notes = [
        ("(a)", "Two synthetic systems improve as analysis budget increases."),
        ("(b)", "The hollow endpoint is the reference and the filled endpoint is observed."),
        ("Takeaway", "Average gains can coexist with large, variable per-task gaps."),
    ]
    fig, axs = paper_figure(nrows=2, width="column", plot_height=3.23,
                            notes=notes, note_fontsize=5.8, left=.29, right=.94,
                            top=.97, hspace=.60)
    a, b = axs[:, 0]
    a.plot(x, first, "o-", markersize=2.9, color="#0072b2", label="System A",
           markeredgecolor="white", markeredgewidth=.4)
    a.plot(x, second, "s-", markersize=2.7, color="#e69f00", label="System B",
           markeredgecolor="white", markeredgewidth=.4)
    a.set_ylim(.4, .7)
    a.set_xlim(0, 104)
    a.set_xticks([0, 25, 50, 75, 100])
    a.set_xticklabels(["0", "25", "50", "75", "100%"])
    a.set_ylabel("Mean accuracy")
    a.set_xlabel("Elapsed budget (% of full run)")
    a.set_title("Mean outcome improves with budget", loc="left", fontsize=7.5)
    a.legend(loc="lower right", fontsize=5.8)
    panel_label(a, "(a)", x=-.14)

    tasks = ["Benchmark A", "Benchmark B", "Benchmark C", "Benchmark D"]
    dumbbell(b, tasks, [.18, .25, .31, .21], [.54, .64, .39, .57])
    b.set_xlim(0, .8)
    b.set_xlabel("Normalized discrepancy")
    b.set_title("Individual gaps are not uniform", loc="left", fontsize=7.5)
    panel_label(b, "(b)", x=-.14)
    save_figure(fig, out / "05_trend_and_dumbbell", ("png", "pdf"))
    plt.close(fig)

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("./demo-output"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    apply_paper_style()
    for create in [draw_delta, draw_tradeoff, draw_area, draw_heatmap, draw_trend_and_dumbbell]:
        create(args.out)
    print("Created 5 example figures (PNG + PDF) in", args.out)


if __name__ == "__main__":
    main()
