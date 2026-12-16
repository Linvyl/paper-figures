"""Example 2: two framed panels, (a) inputs on top and (b) the method below, with tokens and a legend.
Copy this file and rewrite the scene for your paper. Usage: python example_two_panel.py OUT_DIR [THEME]"""
import sys
from pathlib import Path
import figkit as kit
from figkit import *
import themes
th = themes.get(sys.argv[2] if len(sys.argv) > 2 else None)
kit.scene.clear(); kit.FONT = th.font; kit.LABEL = False
m = lambda s: f"<m>{s}</m>"
def T(x, y, w, t, size=16, align="c", color=None, h=22): return text(x, y, w, h, t, size=size, align=align, color=color or th.ink)
def frame(x, y, w, h, name): return box(x, y, w, h, fill=th.panel_fill, line=th.frame, lw=th.lw_frame, r=16, dash=th.dash_frames, name=name)
def block(x, y, w, h, t, fill=None, line=None):
    fill = fill or th.block_fill
    return box(x, y, w, h, t, fill=fill, line=line or th.block_line, lw=th.lw_block, r=th.radius, size=17, color=themes.text_on(fill, th))
def tok(x, y, c, s=24, accent=False): return box(x, y, s, s, fill=c, line=(th.ink if accent else th.block_line), lw=(2.4 if accent else 1.2), r=s * .2, name="token")
def flow(p, dash=False): return arrow(p, color=th.arrow, lw=th.lw_arrow, dash=dash, name="training only" if dash else "data flow")

W, H = 900, 470
# (a) inputs
frame(4, 6, W - 8, 130, "panel a frame")
T(4, 104, W - 8, "<b>(a) Inputs</b>", size=18, h=26)
xs = spread(60, W - 60, 4, 150)
ins = [block(x, 30, 150, 56, t, fill=th.soft_fill) for x, t in zip(xs, ("Signal " + m("x") + "<sub><r>1</r></sub>", "Signal " + m("x") + "<sub><r>2</r></sub>", "Context " + m("c"), "Query " + m("q")))]
# (b) method
frame(4, 150, W - 8, H - 156, "panel b frame")
T(4, H - 40, W - 8, "<b>(b) Method (schematic)</b>", size=18, h=26)
enc = block(60, 220, 170, 110, "Encoder " + m("f"), fill=th.fills[0])
fus = block(300, 220, 150, 110, "Fusion", fill=th.fills[2])
head = block(520, 220, 150, 110, "Head " + m("g"), fill=th.fills[3])
out = block(740, 245, 110, 60, m(hat("y")), fill=th.accent_fill, line=th.accent)
for b in ins[:2]: flow([mid(b, "b"), (mid(b, "b")[0], 168), (145, 168), (145, 220)])
for b in ins[2:]: flow([mid(b, "b"), (mid(b, "b")[0], 190), (375, 190), (375, 220)])
for a, b in ((enc, fus), (fus, head), (head, out)): connect(a, b, color=th.arrow, lw=th.lw_arrow, name="data flow")
for i, c in enumerate(th.fills): tok(244 + (i % 2) * 28, 350 + (i // 2) * 28, c)
T(304, 366, 170, m("K") + " tokens per input", align="l")
lab = box(520, 356, 150, 34, "Labels " + m("y"), fill=th.soft_fill, r=5, size=16, color=th.ink, name="labels")
flow([mid(lab, "t"), mid(head, "b")], dash=True)
flow([(690, 366), (740, 366)]); T(748, 355, 110, "Data flow", align="l")
flow([(690, 392), (740, 392)], dash=True); T(748, 381, 120, "Training only", align="l")

kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)
if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("2", "Two-panel method", kit.FONT, W, H, list(kit.scene))]; to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
