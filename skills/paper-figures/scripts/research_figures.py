"""Reusable Matplotlib grammar for compact, annotated research-paper figures.

No project-specific models, methods, metrics, or data are embedded here.
Requires matplotlib and numpy.  Install with: pip install matplotlib numpy
"""

from __future__ import annotations

import math
import textwrap
from pathlib import Path
from typing import Sequence

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

WIDTH_COLUMN = 3.03
WIDTH_TEXT = 6.30

# Colorblind-aware core with extra muted accents. Reuse one mapping per paper.
CATEGORY_COLORS = (
    "#0072b2", "#e69f00", "#009e73", "#d55e00", "#cc79a7",
    "#6a3d9a", "#56b4e9", "#4d4d4d", "#b294cf", "#a07800",
)
CATEGORY_MARKERS = ("o", "s", "D", "^", "v", "P", "X", "h", "<", ">")
CORRECTNESS_COLORS = ("#7fb3d5", "#1f4e79")
LEAKAGE_COLORS = ("#b2182b", "#f4a582")
TRAP_COLORS = ("#4f86c6", "#d1495b", "#edae49")
NOTE_BACKGROUND = "#f7f6f1"
GRID_COLOR = "#e6e6e6"


def apply_paper_style() -> None:
    """Set deliberate, print-oriented defaults. Call before creating figures."""
    mpl.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times", "Times New Roman", "STIXGeneral", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 7.5,
        "axes.titlesize": 8.0,
        "axes.labelsize": 7.5,
        "xtick.labelsize": 6.5,
        "ytick.labelsize": 6.5,
        "legend.fontsize": 6.5,
        "axes.linewidth": 0.6,
        "axes.edgecolor": "#333333",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": GRID_COLOR,
        "grid.linewidth": 0.5,
        "axes.axisbelow": True,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.major.size": 2.5,
        "ytick.major.size": 2.5,
        "lines.linewidth": 1.1,
        "lines.markersize": 4,
        "legend.frameon": False,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.06,
    })


def category_styles(names: Sequence[str]) -> dict[str, dict[str, str]]:
    """Build a stable name-to-color-and-marker mapping, then reuse it everywhere.

    Pass the entire universe of category names once, not panel-specific subsets.
    For more than ten categories, colors repeat but markers change; consider facets.
    """
    unique_names = list(dict.fromkeys(names))
    return {
        name: {
            "color": CATEGORY_COLORS[i % len(CATEGORY_COLORS)],
            "marker": CATEGORY_MARKERS[(i // len(CATEGORY_COLORS) + i) % len(CATEGORY_MARKERS)],
        }
        for i, name in enumerate(unique_names)
    }


def panel_label(ax, label: str, x: float = -0.04, y: float = 1.02):
    """Place a subtle bold panel letter in axes coordinates."""
    return ax.text(x, y, label, transform=ax.transAxes, ha="right", va="bottom",
                   fontsize=8, weight="bold", clip_on=False)


def _format_note(rows: Sequence[tuple[str, str]], width_in: float, fontsize: float) -> tuple[str, int]:
    max_chars = max(38, int((width_in - 0.35) * 72 / (fontsize * 0.47)))
    lines = []
    for header, body in rows:
        header = str(header).strip()
        body = str(body).strip()
        if not header or not body:
            continue
        # Keep header intact during wrapping and typeset its label in MathText bold.
        placeholder = header.replace(" ", "\u00a0")
        wrapped = textwrap.fill(f"{placeholder}: {body}", width=max_chars,
                                break_long_words=False, break_on_hyphens=False)
        math_header = r"$\mathbf{" + header.replace(" ", r"\ ") + "}$:"
        lines.append(wrapped.replace(placeholder + ":", math_header, 1))
    block = "\n".join(lines)
    return block, (sum(s.count("\n") + 1 for s in lines))


def _draw_note(ax, rows: Sequence[tuple[str, str]], width_in: float, fontsize: float) -> None:
    ax.set_axis_off()
    patch = FancyBboxPatch(
        (0.004, 0.015), 0.992, 0.97,
        boxstyle="round,pad=0.007,rounding_size=0.026",
        transform=ax.transAxes, facecolor=NOTE_BACKGROUND,
        edgecolor="#b5b5b5", linewidth=0.55, clip_on=False,
    )
    ax.add_patch(patch)
    note, _ = _format_note(rows, width_in, fontsize)
    ax.text(0.021, 0.955, note, ha="left", va="top", fontsize=fontsize,
            linespacing=1.42, color="#222222", transform=ax.transAxes)


VENUE = None   # set by apply_venue(); themes.apply_to_charts() then keeps the venue's font


def apply_venue(name: str) -> dict:
    """Fit the chart text, font and widths to a venue in venues.json (nature, ieee, miccai, icdar, iccv, generic).
    Call after apply_paper_style().

    Nature: Arial/Helvetica, text 5-7 pt (6.5 pt body, 6 pt ticks), no background grid, widths 89/183 mm.
    IEEE: sans-serif from IEEE's list, text about 9-10 pt, widths 3.5/7.16 in.
    MICCAI, ICDAR (LNCS): one column, at most 4.8 in wide ("column" and "text" are both 4.8 in), text at least 6 pt.
    ICCV (CVF): 3.281 in column, 6.875 in full width; text sizes from what published papers print.
    The user's own choice of size or font still wins; say the cost once when it breaks the venue's rule.
    """
    import json
    global WIDTH_COLUMN, WIDTH_TEXT, VENUE
    VENUE = name
    v = json.loads((Path(__file__).parent / "venues.json").read_text())[name]
    lo, hi, t = v.get("min_pt") or 6, v.get("max_pt") or 99, v.get("target_pt") or 7
    small = max(lo, min(hi, t - 0.5)); big = max(lo, min(hi, t + 0.5))
    sans = [f for f in v.get("fonts", []) if f not in ("Times New Roman", "Cambria", "Symbol", "Computer Modern")] or ["Arial"]
    mpl.rcParams.update({
        "font.family": "sans-serif", "font.sans-serif": sans + ["Arial", "Helvetica", "DejaVu Sans"],
        "mathtext.fontset": "dejavusans",
        "font.size": t, "axes.labelsize": t, "axes.titlesize": big,
        "xtick.labelsize": small, "ytick.labelsize": small, "legend.fontsize": small,
    })
    if name == "nature":
        mpl.rcParams["axes.grid"] = False   # Nature's guide asks to avoid background gridlines
    WIDTH_COLUMN, WIDTH_TEXT = v["widths_in"]["column"], v["widths_in"]["double"]
    return v


def paper_figure(
    nrows: int = 1,
    ncols: int = 1,
    *,
    width: str | float = "text",
    plot_height: float = 2.0,
    notes: Sequence[tuple[str, str]] | None = None,
    note_fontsize: float = 6.2,
    sharex: bool = False,
    sharey: bool = False,
    left: float = 0.10,
    right: float = 0.985,
    top: float = 0.955,
    wspace: float = 0.18,
    hspace: float = 0.32,
):
    """Create compact paper axes, optionally with a reserved explanation card.

    Returns (fig, axes) with axes as a 2-D numpy array, including for 1x1.
    Plot titles and labels go on returned axes. Place legends inside axes or
    above the plot, avoiding the card. For a figure with notes, the plot height
    is the plot region's approximate height in inches, not whole-image height.
    """
    if nrows < 1 or ncols < 1 or plot_height <= 0:
        raise ValueError("nrows, ncols and plot_height must be positive")
    page_width = {"text": WIDTH_TEXT, "column": WIDTH_COLUMN}.get(width, width)
    page_width = float(page_width)
    if page_width < 1.5:
        raise ValueError("Figure width is too small for this style")
    if notes:
        text, nlines = _format_note(notes, page_width * (right - left), note_fontsize)
        del text
        note_height = max(0.45, nlines * note_fontsize * 1.42 / 72 + 0.25)
        fig_height = plot_height + note_height + 0.68
    else:
        note_height = 0
        fig_height = plot_height
    fig = plt.figure(figsize=(page_width, fig_height))
    if notes:
        gs = fig.add_gridspec(3, 1, height_ratios=[plot_height, 0.54, note_height],
                              left=left, right=right, top=top, bottom=0.04, hspace=0.02)
        graph_grid = gs[0].subgridspec(nrows, ncols, wspace=wspace, hspace=hspace)
    else:
        graph_grid = fig.add_gridspec(nrows, ncols, left=left, right=right,
                                     top=top, bottom=0.17, wspace=wspace, hspace=hspace)
    axes = np.empty((nrows, ncols), dtype=object)
    first_ax = None
    for i in range(nrows):
        for j in range(ncols):
            ax = fig.add_subplot(
                graph_grid[i, j],
                sharex=first_ax if sharex else None,
                sharey=first_ax if sharey else None,
            )
            if first_ax is None:
                first_ax = ax
            axes[i, j] = ax
            if sharey and j > 0:
                ax.tick_params(axis="y", labelleft=False)
            if sharex and i < nrows - 1:
                ax.tick_params(axis="x", labelbottom=False)
    if notes:
        _draw_note(fig.add_subplot(gs[2]), notes, page_width * (right - left), note_fontsize)
    return fig, axes


def paired_delta_bars(
    ax,
    labels: Sequence[str],
    series_a: Sequence[float],
    series_b: Sequence[float],
    *,
    colors: tuple[str, str] = CORRECTNESS_COLORS,
    positions: Sequence[float] | None = None,
    labels_visible: bool = True,
    annotate: bool = True,
    fmt: str = "+.1f",
):
    """Paired positive/negative horizontal bars with a meaningful zero line."""
    a, b = np.asarray(series_a, dtype=float), np.asarray(series_b, dtype=float)
    if a.shape != b.shape or a.ndim != 1 or len(labels) != len(a):
        raise ValueError("labels, series_a and series_b must have equal 1-D lengths")
    y = np.asarray(positions, dtype=float) if positions is not None else np.arange(len(a))[::-1] * 1.20
    if y.shape != a.shape:
        raise ValueError("positions length must match values")
    ax.barh(y + 0.19, a, height=0.36, color=colors[0], edgecolor="none")
    ax.barh(y - 0.19, b, height=0.36, color=colors[1], edgecolor="none")
    ax.axvline(0, color="#333333", lw=0.7, zorder=2)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    if not labels_visible:
        ax.tick_params(axis="y", labelleft=False, length=0)
    ax.grid(axis="y", visible=False)
    valid = np.r_[a[np.isfinite(a)], b[np.isfinite(b)]]
    if len(valid):
        span = max(1, float(np.ptp(np.r_[valid, 0])))
        margin = 0.15 * span
        ax.set_xlim(min(0, np.min(valid)) - margin, max(0, np.max(valid)) + margin)
        if annotate:
            offset = 0.02 * span
            for val, yy in [(v, yy + 0.19) for v, yy in zip(a, y)] + [(v, yy - 0.19) for v, yy in zip(b, y)]:
                if np.isfinite(val):
                    ax.text(val + (offset if val >= 0 else -offset), yy,
                            format(val, fmt), va="center",
                            ha="left" if val >= 0 else "right", fontsize=5.6,
                            color="#333333")
    return ax


def layered_area(ax, x: Sequence[float], primary: Sequence[float],
                 total: Sequence[float], *, colors=LEAKAGE_COLORS,
                 total_line: bool = True):
    """Plot primary amount plus a lighter incremental total-minus-primary band.

    Primary and total must use the same unit. Missing values are not imputed.
    """
    x = np.asarray(x, dtype=float)
    p, t = np.asarray(primary, dtype=float), np.asarray(total, dtype=float)
    if x.ndim != 1 or x.shape != p.shape or p.shape != t.shape:
        raise ValueError("x, primary and total must be equal-length 1-D arrays")
    if np.any((t < p) & np.isfinite(p) & np.isfinite(t)):
        raise ValueError("total must be at least primary; do not silently change data")
    ax.fill_between(x, 0, p, color=colors[0], alpha=0.86, lw=0)
    ax.fill_between(x, p, t, where=np.isfinite(p) & np.isfinite(t),
                    color=colors[1], alpha=0.76, lw=0)
    if total_line:
        ax.plot(x, t, color=colors[1], lw=0.8)
    return ax


def annotated_heatmap(ax, values, row_labels: Sequence[str],
                      col_labels: Sequence[str], *, vmin: float = 0,
                      vmax: float | None = None, fmt: str = ".2f",
                      best_per_column: bool = True,
                      missing_label: str = "–", cmap="YlGnBu"):
    """Dense scientific heatmap with explicit missing data and legible cell labels."""
    data = np.asarray(values, dtype=float)
    if data.ndim != 2 or data.shape != (len(row_labels), len(col_labels)):
        raise ValueError("data shape must equal (number of row labels, number of column labels)")
    if not np.any(np.isfinite(data)):
        raise ValueError("Heatmap needs at least one finite cell")
    finite = data[np.isfinite(data)]
    if vmax is None:
        vmax = float(np.max(finite))
    if vmax <= vmin:
        vmax = vmin + 1
    colormap = plt.get_cmap(cmap).copy()
    colormap.set_bad("#f2f2f2")
    image = ax.imshow(np.ma.masked_invalid(data), cmap=colormap, vmin=vmin,
                      vmax=vmax, aspect="auto", interpolation="nearest")
    for j in range(data.shape[1]):
        valid = data[:, j][np.isfinite(data[:, j])]
        best = float(np.max(valid)) if len(valid) else math.nan
        for i in range(data.shape[0]):
            v = data[i, j]
            is_best = best_per_column and np.isfinite(v) and v == best
            ax.text(j, i, format(v, fmt) if np.isfinite(v) else missing_label,
                    ha="center", va="center", fontsize=5.7,
                    color="white" if np.isfinite(v) and v > vmin + 0.60 * (vmax - vmin) else "#222222",
                    fontweight="bold" if is_best else "normal")
    ax.set_xticks(range(len(col_labels)), col_labels)
    ax.set_yticks(range(len(row_labels)), row_labels)
    ax.xaxis.tick_top()
    ax.tick_params(length=0, pad=1.5)
    ax.grid(False)
    for spine in ax.spines.values():
        spine.set_visible(False)
    return image


def pareto_frontier(points: Sequence[tuple[float, float]]) -> np.ndarray:
    """Return the nondominated frontier for smaller x and larger y.

    Same-x ties retain the highest y. Inputs may be in any order. Returned
    frontier follows increasing x, with strictly increasing y.
    """
    valid = []
    for x, y in points:
        if math.isfinite(x) and math.isfinite(y):
            valid.append((float(x), float(y)))
    if not valid:
        return np.empty((0, 2), dtype=float)
    valid.sort(key=lambda p: (p[0], -p[1]))
    frontier = []
    best_y = -math.inf
    for x, y in valid:
        if y > best_y:
            frontier.append((x, y))
            best_y = y
    return np.asarray(frontier, dtype=float)


def draw_pareto_frontier(ax, points: Sequence[tuple[float, float]], *,
                         label="Pareto frontier", color="#999999") -> np.ndarray:
    frontier = pareto_frontier(points)
    if len(frontier):
        ax.plot(frontier[:, 0], frontier[:, 1], color=color, lw=0.95,
                drawstyle="steps-post", label=label, zorder=2)
    return frontier


def dumbbell(ax, labels: Sequence[str], left: Sequence[float], right: Sequence[float],
             *, color="#0072b2", positions=None, left_label="Reference",
             right_label="Observed"):
    """Compare two values per row using hollow and filled endpoints."""
    a, b = np.asarray(left, dtype=float), np.asarray(right, dtype=float)
    if a.shape != b.shape or a.ndim != 1 or len(labels) != len(a):
        raise ValueError("labels, left and right need equal 1-D lengths")
    y = np.arange(len(a))[::-1] if positions is None else np.asarray(positions)
    for a1, b1, yy in zip(a, b, y):
        if not (np.isfinite(a1) and np.isfinite(b1)):
            continue
        ax.plot([a1, b1], [yy, yy], color=color, lw=1.3, alpha=0.45, zorder=2)
        ax.scatter(a1, yy, s=18, facecolor="white", edgecolor=color, lw=0.9, zorder=4)
        ax.scatter(b1, yy, s=18, facecolor=color, edgecolor="white", lw=0.35, zorder=5)
    ax.set_yticks(y, labels)
    ax.grid(axis="y", visible=False)
    return ax


def save_figure(fig, stem: str | Path, formats=("png", "pdf"), dpi: int = 300) -> list[Path]:
    """Save to high-resolution raster and/or vector formats; return actual paths."""
    path = Path(stem)
    path.parent.mkdir(parents=True, exist_ok=True)
    outputs = []
    for extension in formats:
        ext = extension.lower().lstrip(".")
        if ext not in {"png", "pdf", "svg"}:
            raise ValueError(f"Unsupported format: {extension}")
        destination = path.with_suffix("." + ext)
        fig.savefig(destination, dpi=dpi, bbox_inches="tight", pad_inches=0.06)
        outputs.append(destination)
    return outputs
