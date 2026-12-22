"""Qualitative demo: GeoDiff (Pham, Le, Xie, Mandt, ICCV 2025, arXiv:2510.18291, CC BY 4.0) on the Booster benchmark.
A new figure in our own layout from the paper's own images (supplementary Figs. 13 and 14) and numbers (Table 1).
Three variants:
  A  grid: two scenes x six columns (input, GT, MiDas, ZoeDepth, UniDepth, GeoDiff), proposed column framed
  B  hero + zoom: the oven scene, a large input, then full maps and the same zoomed region for every method
  C  hero + 2x3: a large input, GT beside GeoDiff, the baselines below, Table 1 numbers in a card
Usage: python geodiff_qualitative.py A|B|C OUT_DIR"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "skills/paper-figures/scripts"))
import figkit as kit
from figkit import *

IMG = HERE / "images"
AR = 1028 / 752                                    # aspect of the paper's images
REGION = (0.30, 0.33, 0.461, 0.630)                # the glass door: x, y, w, h as fractions; the zoom crop uses the same
# Booster, Table 1: AbsRel (lower is better). Metric depth without alignment, except MiDas (affine-invariant, GT-aligned).
ABSREL = {"midas": ("0.18", "GT-aligned"), "zoedepth": ("7.37", ""), "unidepth": ("4.55", ""), "ours": ("0.11", "")}
NAMES = {"input": "Input", "gt": "GT", "midas": "MiDas", "zoedepth": "ZoeDepth", "unidepth": "UniDepth", "ours": "GeoDiff (ours)"}
ORDER = ["midas", "zoedepth", "unidepth", "ours"]  # Table 1 order, proposed last

PALETTES = {  # ink, muted, accent (proposed), accent fill, card line
    "A": dict(ink="1F2A33", muted="5E6B75", accent="0F4C75", fill="E3EEF6", line="C9D3DA"),
    "B": dict(ink="1B262C", muted="56636B", accent="0F4C75", fill="DCEBF6", line="BBE1FA"),
    "C": dict(ink="27374D", muted="526D82", accent="27374D", fill="DDE6ED", line="9DB2BF"),
}

def T(x, y, w, t, size, color, h=20, align="c"): return text(x, y, w, h, t, size=size, color=color, align=align)

def region(x, y, w, h, name):
    """The dashed mark, drawn twice (white under ink) so it reads on the dark photo and on the light maps."""
    rx, ry, rw, rh = x + REGION[0] * w, y + REGION[1] * h, REGION[2] * w, REGION[3] * h
    box(rx, ry, rw, rh, fill=None, line="FFFFFF", lw=2.6, name=name + " mark halo")
    box(rx, ry, rw, rh, fill=None, line="1B262C", lw=1.2, dash=True, name=name + " mark")

def pic(x, y, w, h, f, name, frame=None):
    add("img", x=x, y=y, w=w, h=h, path=str(IMG / f), line=frame, lw=2.4 if frame else 0, name=name)

def variant_a(p):
    W, x0, cw, g = 900, 86, 128, 8
    ch = round(cw / AR)
    cols = ["input", "gt"] + ORDER
    xs = [x0 + i * (cw + g) for i in range(6)]
    y1, y2 = 52, 52 + ch + 10
    box(xs[5] - 5, 4, cw + 10, y2 + ch + 5 - 4, fill=p["fill"], line=p["accent"], lw=1.4, r=6, name="proposed column frame")
    for c, x in zip(cols, xs):
        T(x - 4, 6, cw + 8, f"<b>{NAMES[c]}</b>", 14.5, p["accent"] if c == "ours" else p["ink"])
        if c in ABSREL:
            v, note = ABSREL[c]
            T(x - 4, 26, cw + 8, f"AbsRel {v}" + (f" ({note})" if note else ""), 12.5, p["accent"] if c == "ours" else p["muted"])
    T(6, 26, 76, "Booster", 12.5, p["muted"], align="r")
    for (scene, label), y in ((("oven", "Glass\noven door"), y1), (("kitchen", "Pan with\nglass lid"), y2)):
        T(4, y + ch / 2 - 18, 76, label, 13, p["ink"], h=36, align="r")
        for c, x in zip(cols, xs):
            pic(x, y, cw, ch, f"{scene}_{c}.jpg", f"{scene} {c}")
            if scene == "oven": region(x, y, cw, ch, f"{scene} {c}")
    fy = y2 + ch + 10
    T(x0, fy, 806, "Two Booster scenes shown in the paper's supplement (Figs. 13–14). Dashed box: the glass door, where MiDas and ZoeDepth\n"
      "break the door into a separate region and GeoDiff keeps one smooth surface. AbsRel on Booster from Table 1 (lower is better).",
      12, p["muted"], h=36, align="l")
    return W, fy + 42

def variant_b(p):
    W = 900
    T(8, 4, 884, "<b>A glass oven door (Booster): GeoDiff keeps the door one smooth surface, like the ground truth</b>", 16, p["ink"], h=24, align="l")
    iy, iw = 64, 302
    ih = round(iw / AR)
    T(8, iy - 22, iw, "<b>Input</b>", 14.5, p["ink"], align="l")
    pic(8, iy, iw, ih, "oven_input.jpg", "input"); region(8, iy, iw, ih, "input")
    x0, cw, g = 330, 106, 8
    chh = round(cw / AR)
    cols = ["gt"] + ORDER
    xs = [x0 + i * (cw + g) for i in range(5)]
    zy = iy + chh + 12
    zb = zy + cw
    box(xs[4] - 5, iy - 26, cw + 10, zb + 40 - (iy - 26), fill=p["fill"], line=p["accent"], lw=1.4, r=6, name="proposed column frame")
    for c, x in zip(cols, xs):
        col = p["accent"] if c == "ours" else p["ink"]
        T(x - 6, iy - 22, cw + 12, f"<b>{NAMES[c]}</b>", 14, col)
        pic(x, iy, cw, chh, f"oven_{c}.jpg", f"{c} full"); region(x, iy, cw, chh, c)
        pic(x, zy, cw, cw, f"oven_{c}_zoom.jpg", f"{c} zoom")
        if c in ABSREL:
            v, note = ABSREL[c]
            T(x - 6, zb + 4, cw + 12, f"AbsRel {v}", 13, col)
            if note: T(x - 6, zb + 20, cw + 12, note, 12, p["muted"])
    fy = max(iy + ih, zb + 36) + 12
    T(8, fy, 884, "Top: full depth maps, colours as in the paper (it gives no scale). Below: the dashed region, the glass door, cropped at the same\n"
      "place and scale for every method. MiDas and ZoeDepth break the door into a separate region; UniDepth keeps it smooth but its metric\n"
      "scale is off. Scene from the paper's supplement (Figs. 13–14); AbsRel on Booster from Table 1 (lower is better).",
      12, p["muted"], h=54, align="l")
    return W, fy + 58

def variant_c(p):
    W = 900
    T(8, 4, 884, "<b>A glass oven door (Booster): where the depth breaks</b>", 16, p["ink"], h=24, align="l")
    top = 52
    h = 119; cw = round(h * AR); iw = 363; ih = 2 * h + 28
    T(8, top - 22, iw, "<b>Input</b>", 14.5, p["ink"], align="l")
    pic(8, top, iw, ih, "oven_input.jpg", "input"); region(8, top, iw, ih, "input")
    gx = 8 + iw + 16
    xs = [gx + i * (cw + 8) for i in range(3)]
    r1, r2 = top, top + h + 28
    cells = [("gt", xs[0], r1), ("ours", xs[1], r1), ("midas", xs[0], r2), ("zoedepth", xs[1], r2), ("unidepth", xs[2], r2)]
    box(xs[1] - 5, r1 - 26, cw + 10, h + 31, fill=p["fill"], line=p["accent"], lw=1.4, r=6, name="proposed frame")
    for c, x, y in cells:
        col = p["accent"] if c == "ours" else p["ink"]
        T(x, y - 22, cw, f"<b>{NAMES[c]}</b>", 14, col, align="l")
        pic(x, y, cw, h, f"oven_{c}.jpg", c); region(x, y, cw, h, c)
    # Table 1 card
    cx, cy = xs[2], r1 - 22
    box(cx, cy, cw, h + 22, fill="FFFFFF", line=p["line"], lw=1.0, r=8, name="numbers card")
    T(cx + 10, cy + 6, cw - 20, "<b>Booster, AbsRel ↓</b>", 13, p["ink"], align="l")
    for i, c in enumerate(ORDER):
        v, note = ABSREL[c]
        col = p["accent"] if c == "ours" else p["ink"]
        nm = "GeoDiff" if c == "ours" else NAMES[c]
        T(cx + 10, cy + 30 + i * 21, 100, (f"<b>{nm}</b>" if c == "ours" else nm) + ("*" if note else ""), 13, col, align="l")
        T(cx + cw - 70, cy + 30 + i * 21, 60, f"<b>{v}</b>" if c == "ours" else v, 13, col, align="r")
    T(cx + 10, cy + 30 + 4 * 21, cw - 20, "* GT-aligned (Table 1)", 12, p["muted"], align="l")
    fy = top + ih + 12
    T(8, fy, 884, "Dashed box: the glass door. MiDas and ZoeDepth break it into a separate region; GeoDiff keeps one smooth surface, like GT.\n"
      "Scene from the paper's supplement (Figs. 13–14); AbsRel on the Booster benchmark from Table 1 (lower is better).",
      12, p["muted"], h=36, align="l")
    return W, fy + 40

def draw(v):
    kit.scene.clear(); kit.FONT = "Arial"; kit.LABEL = False
    return {"A": variant_a, "B": variant_b, "C": variant_c}[v](PALETTES[v])

if __name__ == "__main__":
    v = sys.argv[1]; o = Path(sys.argv[2]); o.mkdir(parents=True, exist_ok=True)
    W, H = draw(v); kit.SW, kit.SH = W + 20, H + 20
    F = [("1", f"GeoDiff qualitative {v}", kit.FONT, W, H, list(kit.scene))]
    to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
