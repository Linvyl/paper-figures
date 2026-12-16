"""Example 8 (qualitative comparison): rows are cases, columns are input, reference and methods in a fixed order with the
proposed method last. One frame marks the proposed column; one dashed mark shows where a baseline goes wrong; the last
row is a failure case of the proposed method. Placeholders take real images with add("img", ...): same crop, same size,
same scale for every method in a row. Usage: python example_qualitative.py OUT_DIR [THEME]"""
import sys
from pathlib import Path
import figkit as kit
from figkit import *
import themes
th = themes.get(sys.argv[2] if len(sys.argv) > 2 else themes.DEFAULT)
kit.scene.clear(); kit.FONT = th.font; kit.LABEL = False
m = lambda s: f"<m>{s}</m>"
def T(x, y, w, t, size=14, align="c", color=None, h=20): return text(x, y, w, h, t, size=size, align=align, color=color or th.ink)
def blk(slot, t, fill=None, line=None, size=15):
    fill = fill or th.block_fill
    return box(*slot, t, fill=fill, line=line or th.block_line, lw=th.lw_block, r=th.radius, size=size, color=themes.text_on(fill, th))
def ph(x, y, w, h, t="image"): return box(x, y, w, h, t, fill="FFFFFF", line=th.muted, lw=1, size=12, color=th.muted, name="image placeholder")
def flow(a, b, **k): return connect(a, b, color=th.arrow, lw=th.lw_arrow, name="data flow", **k)

W, H = 900, 462
cols = ["Input", "Reference", "Baseline A", "Baseline B", "Proposed"]; rows = ["Case 1", "Case 2", "Failure case"]
x0, y0, cw, chh, gx, gy = 96, 40, 150, 118, 10, 12
box(x0 + 4 * (cw + gx) - 5, 10, cw + 10, y0 - 10 + 3 * (chh + gy) - 6, fill=th.accent_fill, line=th.accent, lw=th.lw_frame, r=6, name="proposed column frame")
for j, c in enumerate(cols): T(x0 + j * (cw + gx), 14, cw, f"<b>{c}</b>" if j == 4 else c, size=14, h=22)
for i, r in enumerate(rows):
    y = y0 + i * (chh + gy); T(4, y + chh / 2 - 11, 88, r, size=13, align="r", h=22)
    for j in range(5): ph(x0 + j * (cw + gx), y, cw, chh)
box(x0 + 2 * (cw + gx) + 84, y0 + 62, 52, 44, fill=None, line=th.accent, lw=1.6, dash=True, name="error mark")
box(x0 + 4 * (cw + gx) + 84, y0 + 62, 52, 44, fill=None, line=th.accent, lw=1.6, dash=True, name="error mark")
T(x0, y0 + 3 * (chh + gy) + 6, 5 * cw + 4 * gx, "Dashed mark: the same region in every column of a row. Replace with what the mark shows.", size=12, color=th.muted, h=20)
kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)

if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("8", "Qualitative", kit.FONT, W, H, list(kit.scene))]; to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
