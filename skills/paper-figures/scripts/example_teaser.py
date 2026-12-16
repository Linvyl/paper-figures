"""Example 6 (introduction / teaser, Figure 1): what goes in, the method as ONE block, what comes out, and the single
result the paper leads with. No internals: those belong to the method figure. Every text is a placeholder to replace
with the paper's own words and a real, sourced number. Usage: python example_teaser.py OUT_DIR [THEME]"""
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

W, H = 900, 330
T(20, 8, 220, "Input", size=15); T(330, 8, 240, "Proposed method", size=15); T(640, 8, 240, "What it enables", size=15)
i1 = ph(30, 40, 96, 84); i2 = ph(134, 40, 96, 84); q = blk((30, 136, 200, 44), "Second input (text, signal)", fill=th.soft_fill, size=13)
core = blk((350, 72, 200, 88), "Method name", fill=th.fills[0], size=18)
arrow([(230, 82), (350, 82)], color=th.arrow, lw=th.lw_arrow, name="data flow")
arrow([(230, 158), (290, 158), (290, 140), (350, 140)], color=th.arrow, lw=th.lw_arrow, name="data flow")
outs = col(660, 40, 210, [44, 44, 44], gap=10)
for s, t in zip(outs, ("Capability 1", "Capability 2", "Capability 3")): blk(s, t, fill=th.block_fill, size=14)
for s, y in zip(outs, (94, 116, 138)):
    yc = s[1] + s[3] / 2; arrow([(550, y), (605, y), (605, yc), (660, yc)], color=th.arrow, lw=th.lw_arrow, name="data flow")
box(30, 222, 840, 92, fill=th.accent_fill, line=th.accent, lw=th.lw_block, r=th.radius, name="headline frame")
T(50, 234, 800, "<b>The one result the paper leads with</b>", size=16, align="l", h=24)
T(50, 264, 800, "Replace with the real number, its metric, the dataset and the comparison (for example: metric on dataset, against the strongest baseline).", size=13, align="l", h=40)
kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)

if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("6", "Teaser", kit.FONT, W, H, list(kit.scene))]; to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
