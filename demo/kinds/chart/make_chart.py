#!/usr/bin/env python3
"""Results chart for nnU-Net Revisited (Isensee et al., MICCAI 2024, arXiv:2404.09556, CC BY 4.0), three variants.

All numbers are the paper's Table 1 (page 7), transcribed in table1_dsc.csv and checked against the PDF text.
The mean over the six datasets and the difference to nnU-Net (org.) are computed here; the paper does not print them.

  python make_chart.py            # builds variants A, B, C into variants/<name>/
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
S = HERE.parents[2] / "skills" / "paper-figures" / "scripts"
sys.path.insert(0, str(S))
from research_figures import apply_paper_style, apply_venue, draw_pareto_frontier  # noqa: E402
import themes  # noqa: E402
import palettes  # noqa: E402

DATASETS = ["BTCV", "ACDC", "LiTS", "BraTS", "KiTS", "AMOS"]
FAMILY = {  # from the Arch. and nnU columns of Table 1
    ("CNN", "Yes"): "CNN U-Net in nnU-Net",
    ("TF", "Yes"): "Transformer in nnU-Net",
    ("Mam", "Yes"): "Mamba in nnU-Net",
    ("CNN", "No"): "Auto3DSeg",
    ("TF", "No"): "Auto3DSeg",
}
ORDER = ["CNN U-Net in nnU-Net", "Mamba in nnU-Net", "Transformer in nnU-Net", "Auto3DSeg"]
MARK = {"CNN U-Net in nnU-Net": "o", "Mamba in nnU-Net": "D", "Transformer in nnU-Net": "^", "Auto3DSeg": "s"}
REF = "nnU-Net (org.)"

# Color Hunt palettes (colorhunt.co/palette/<code>); family -> colour, Auto3DSeg always a neutral grey
VARIANTS = {
    "A_ranking": dict(code="364f6b3fc1c9f5f5f5fc5185",
                      col={"CNN U-Net in nnU-Net": "#364F6B", "Mamba in nnU-Net": "#2A9DA4",
                           "Transformer in nnU-Net": "#FC5185", "Auto3DSeg": "#A7A9AC"}),
    "B_delta": dict(code="111d5ec70039f37121ffbd69",
                    col={"CNN U-Net in nnU-Net": "#111D5E", "Mamba in nnU-Net": "#F37121",
                         "Transformer in nnU-Net": "#C70039", "Auto3DSeg": "#A7A9AC"}),
    "C_cost": dict(code="f0e3caff8303a357091b1a17",
                   col={"CNN U-Net in nnU-Net": "#1B1A17", "Mamba in nnU-Net": "#A35709",
                        "Transformer in nnU-Net": "#FF8303", "Auto3DSeg": "#B8B2A6"}),
}


def load():
    rows = []
    for r in csv.DictReader(open(HERE / "table1_dsc.csv")):
        r["dsc"] = np.array([float(r[d]) for d in DATASETS])
        r["mean"] = float(r["dsc"].mean())
        r["family"] = FAMILY[(r["arch"], r["in_nnunet"])]
        r["vram_gb"], r["runtime_h"] = float(r["vram_gb"]), float(r["runtime_h"])
        rows.append(r)
    return rows


def setup(code):
    apply_paper_style()
    apply_venue("miccai")
    colors = [code[i:i + 6].upper() for i in range(0, 24, 6)]
    th = themes.custom(font="Arial", **palettes.theme_roles(colors))   # theme_roles sets no font: name the venue's
    themes.apply_to_charts(th)
    plt.rcParams.update({"axes.grid": False, "axes.edgecolor": "#444444", "xtick.color": "#444444",
                         "ytick.color": "#444444", "axes.labelcolor": "#222222", "text.color": "#222222"})


def key_line(fig, ax, col, y=1.0, x0=0.0, families=ORDER, fs=6.5):
    """A one-line key written in the family colours with their markers, above the axes (no boxed legend)."""
    from matplotlib.offsetbox import AnchoredOffsetbox, HPacker, TextArea, DrawingArea
    from matplotlib.lines import Line2D
    items = []
    for f in families:
        da = DrawingArea(7, 7, 0, 0)
        da.add_artist(Line2D([3.5], [3.5], marker=MARK[f], ms=4.2, color=col[f], mec="white", mew=0.4, ls=""))
        items += [da, TextArea(f, textprops=dict(color=col[f], fontsize=fs, fontweight="bold")), TextArea("   ")]
    box = AnchoredOffsetbox(loc="lower left", child=HPacker(children=items[:-1], align="center", pad=0, sep=1.5),
                            frameon=False, bbox_to_anchor=(x0, y), bbox_transform=ax.transAxes, borderpad=0)
    ax.add_artist(box)


# ---------------------------------------------------------------- A: ranking of the six-dataset mean
def title(fig, text, sub=None):
    fig.text(0.012, 0.988, text, fontsize=8, fontweight="bold", va="top", ha="left")
    if sub:
        fig.text(0.012, 0.935, sub, fontsize=6.5, color="#5F656B", va="top", ha="left")


def variant_a(rows, col):
    rows = sorted(rows, key=lambda r: r["mean"])
    fig, ax = plt.subplots(figsize=(4.8, 3.7))
    ref = next(r for r in rows if r["method"] == REF)["mean"]
    y = np.arange(len(rows))
    ax.axvline(ref, color="#9AA3AB", lw=0.7, ls=(0, (3, 2)), zorder=0)
    ax.text(ref, len(rows) - 0.35, "nnU-Net (org.)", ha="center", va="bottom", fontsize=6, color="#6B737A")
    for i, r in enumerate(rows):
        c = col[r["family"]]
        ax.plot([74, r["mean"]], [i, i], color=c, lw=1.1, alpha=0.3, solid_capstyle="round", zorder=1)
        ax.plot(r["mean"], i, marker=MARK[r["family"]], ms=5.4, color=c, mec="white", mew=0.5, ls="", zorder=3)
        bold = r["method"] in (REF, "MedNeXt L k5")
        ax.text(r["mean"] + 0.38, i, f"{r['mean']:.1f}", va="center", ha="left", fontsize=6, zorder=4,
                color=c if r["family"] != "Auto3DSeg" else "#6B6E72", fontweight="bold" if bold else "normal",
                bbox=dict(boxstyle="square,pad=0.08", fc="white", ec="none"))
    ax.set_yticks(y)
    ax.set_yticklabels([r["method"] for r in rows])
    for t, r in zip(ax.get_yticklabels(), rows):
        t.set_color(col[r["family"]] if r["family"] != "Auto3DSeg" else "#6B6E72")
        if r["method"] in (REF, "MedNeXt L k5"):
            t.set_fontweight("bold")
    ax.tick_params(axis="y", length=0, pad=3)
    ax.set_xlim(74, 90)
    ax.set_xticks([74, 78, 82, 86, 90])
    ax.set_ylim(-0.7, len(rows) + 0.3)
    ax.set_xlabel("Mean DSC over BTCV, ACDC, LiTS, BraTS, KiTS, AMOS (%)")
    ax.spines[["left", "top", "right"]].set_visible(False)
    title(fig, "CNN U-Nets in nnU-Net lead; Transformers and Auto3DSeg trail")
    key_line(fig, ax, col, y=1.045, x0=-0.36, fs=6)
    fig.subplots_adjust(left=0.25, right=0.975, top=0.88, bottom=0.105)
    return fig


# ---------------------------------------------------------------- B: per dataset, difference to nnU-Net (org.)
def variant_b(rows, col):
    ref = next(r for r in rows if r["method"] == REF)["dsc"]
    lo, hi = -6.0, 5.3
    fig, ax = plt.subplots(figsize=(4.8, 3.1))
    ax.axvspan(0, 2.95, color=col["CNN U-Net in nnU-Net"], alpha=0.045, lw=0, zorder=0)
    ax.axvline(0, color="#555555", lw=0.8, zorder=1)
    offs = {f: (k - 1.5) * 0.15 for k, f in enumerate(ORDER)}
    for j, d in enumerate(DATASETS):
        clipped = []
        for r in rows:
            if r["method"] == REF:
                continue
            v = r["dsc"][j] - ref[j]
            if v < lo:
                clipped.append(v)
                continue
            ax.plot(v, j + offs[r["family"]], marker=MARK[r["family"]], ms=4.3, color=col[r["family"]],
                    mec="white", mew=0.4, ls="", zorder=3)
        best = max(rows, key=lambda r: r["dsc"][j])
        bv = best["dsc"][j] - ref[j]
        ax.text(3.05, j, f"+{bv:.2f}", fontsize=6.5, fontweight="bold", color=col[best["family"]], va="bottom", ha="left")
        ax.text(3.05, j + 0.05, best["method"], fontsize=6, color=col[best["family"]], va="top", ha="left")
        ax.text(-0.115, j, d, transform=ax.get_yaxis_transform(), fontsize=7, fontweight="bold", ha="right", va="bottom")
        if clipped:
            ax.text(-0.115, j + 0.05, f"{len(clipped)} off scale, to {min(clipped):.1f}".replace("-", "−"),
                    transform=ax.get_yaxis_transform(), fontsize=6, color="#6B6E72", ha="right", va="top")
            ax.plot(lo, j + offs["Auto3DSeg"], marker="<", ms=4, color=col["Auto3DSeg"], ls="", zorder=3, clip_on=False)
    ax.set_yticks([])
    ax.set_ylim(len(DATASETS) - 0.45, -0.75)
    ax.set_xlim(lo, hi)
    ax.set_xticks([-6, -4, -2, 0, 2])
    ax.set_xticklabels(["−6", "−4", "−2", "0", "+2"])
    ax.text(0.08, -0.6, "better →", fontsize=6, color="#555555", ha="left", va="center")
    ax.text(-0.08, -0.6, "← worse", fontsize=6, color="#555555", ha="right", va="center")
    ax.text(3.05, -0.6, "best per dataset", fontsize=6, color="#555555", ha="left", va="center")
    ax.set_xlabel("DSC difference to nnU-Net (org.), points")
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_bounds(lo, 2.95)
    title(fig, "No method beats the original nnU-Net by more than 2.63 DSC points")
    key_line(fig, ax, col, y=1.06, x0=-0.27, fs=6)
    fig.subplots_adjust(left=0.24, right=0.985, top=0.85, bottom=0.13)
    return fig


# ---------------------------------------------------------------- C: accuracy against training cost
def variant_c(rows, col):
    fig, ax = plt.subplots(figsize=(4.8, 3.05))
    pts = [(r["runtime_h"], r["mean"]) for r in rows]
    draw_pareto_frontier(ax, pts, color="#CFC8BA", label=None)
    for r in rows:
        ax.scatter(r["runtime_h"], r["mean"], s=10 + 1.4 * r["vram_gb"], marker=MARK[r["family"]],
                   color=col[r["family"]], edgecolor="white", linewidth=0.5, zorder=3)
    lab = {"nnU-Net (org.)": (-6, -1, "right", "center"), "nnU-Net ResEnc M": (0, 7, "center", "bottom"),
           "nnU-Net ResEnc L": (0, 7, "center", "bottom"), "nnU-Net ResEnc XL": (8, -1, "left", "center"),
           "MedNeXt L k3": (0, 8, "center", "bottom"), "MedNeXt L k5": (0, -8, "center", "top"),
           "STU-Net S": (0, -6, "center", "top"),
           "nnFormer": (0, -7, "center", "top"), "SwinUNETR": (6, 0, "left", "center"),
           "A3DS SwinUNETR": (8, 0, "left", "center"), "A3DS DiNTS": (8, 0, "left", "center"),
           "A3DS SegResNet": (8, 0, "left", "center"), "U-Mamba Enc": (-7, -3, "right", "center")}
    for r in rows:
        if r["method"] in lab:
            dx, dy, ha, va = lab[r["method"]]
            ax.annotate(r["method"], (r["runtime_h"], r["mean"]), xytext=(dx, dy), textcoords="offset points",
                        fontsize=6, color=col[r["family"]] if r["family"] != "Auto3DSeg" else "#77736B",
                        ha=ha, va=va, fontweight="bold" if r["method"] == "nnU-Net ResEnc M" else "normal")
    ax.set_xscale("log")
    ax.set_xticks([10, 20, 50, 100, 200])
    ax.set_xticklabels(["10", "20", "50", "100", "200"])
    ax.minorticks_off()
    ax.set_xlim(6.5, 330)
    ax.set_ylim(74.5, 89.3)
    ax.set_xlabel("Training time (A100 GPU hours, log scale)")
    ax.set_ylabel("Mean DSC, six datasets (%)")
    ax.text(325, 74.8, "marker area: GPU memory (VRAM)\nline: best mean DSC for the time", fontsize=6,
            color="#77736B", ha="right", va="bottom", linespacing=1.3)
    title(fig, "Past 12 GPU hours, more training adds about 1 DSC point at most")
    key_line(fig, ax, col, y=1.05, x0=-0.12, fs=6)
    fig.subplots_adjust(left=0.11, right=0.985, top=0.85, bottom=0.135)
    return fig


# ---------------------------------------------------------------- lint for charts
def lint(fig, venue_min=6.0, venue_max=None):
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()
    W, H = fig.bbox.width, fig.bbox.height
    texts = [t for t in fig.findobj(matplotlib.text.Text) if t.get_visible() and t.get_text().strip()]
    for ax in fig.axes:   # tick labels outside the axis limits are not drawn
        for axis, lim in ((ax.xaxis, ax.get_xlim()), (ax.yaxis, ax.get_ylim())):
            lo_, hi_ = min(lim), max(lim)
            for tk in axis.get_major_ticks():
                if not lo_ - 1e-9 <= tk.get_loc() <= hi_ + 1e-9:
                    texts = [t for t in texts if t not in (tk.label1, tk.label2)]
    sizes = [t.get_fontsize() for t in texts]
    out = []
    small = [t for t in texts if t.get_fontsize() < venue_min - 1e-6]
    for t in small:
        out.append(f"text below {venue_min} pt: {t.get_text()!r} ({t.get_fontsize()} pt)")
    boxes = [(t, t.get_window_extent(rend)) for t in texts]
    for t, b in boxes:
        if b.x0 < -1 or b.y0 < -1 or b.x1 > W + 1 or b.y1 > H + 1:
            out.append(f"text outside the canvas: {t.get_text()!r}")
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i][1], boxes[j][1]
            ov = max(0, min(a.x1, b.x1) - max(a.x0, b.x0)) * max(0, min(a.y1, b.y1) - max(a.y0, b.y0))
            if ov > 4:
                out.append(f"labels overlap: {boxes[i][0].get_text()!r} / {boxes[j][0].get_text()!r}")
    head = f"lint: {len(texts)} text items, sizes {min(sizes):.1f}-{max(sizes):.1f} pt, width {W / fig.dpi:.2f} in; {len(out)} finding(s)"
    return "\n".join([head] + out)


def gray(png, out):
    Image.open(png).convert("L").save(out, optimize=True)


def quant(png):
    im = Image.open(png).convert("RGB")
    im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(png, optimize=True)


def main():
    rows = load()
    build = {"A_ranking": variant_a, "B_delta": variant_b, "C_cost": variant_c}
    for name, spec in VARIANTS.items():
        setup(spec["code"])
        fig = build[name](rows, spec["col"])
        o = HERE / "variants" / name
        o.mkdir(parents=True, exist_ok=True)
        report = lint(fig)
        (o / "figure_lint.txt").write_text(report + "\n")
        fig.savefig(o / "figure.pdf")
        fig.savefig(o / "figure.svg")
        fig.savefig(o / "figure_preview.png", dpi=300)
        plt.close(fig)
        gray(o / "figure_preview.png", o / "figure_gray.png")
        quant(o / "figure_preview.png")
        print(name, report.splitlines()[0])
        for line in report.splitlines()[1:]:
            print("   ", line)


if __name__ == "__main__":
    main()
