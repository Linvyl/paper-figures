"""Example 5 (clinical video AI): video strip -> model -> nested timeline, the layout surgical-video papers use to
show what is decoded at each time scale. Frames are placeholders: put de-identified frames there with add("img", ...).
Names are generic: replace each with the paper's own terms. Usage: python example_surgical_video.py OUT_DIR [THEME]"""
import sys
from pathlib import Path
import figkit as kit
from figkit import *
import themes
th = themes.get(sys.argv[2] if len(sys.argv) > 2 else "clin-green-cream")
kit.scene.clear(); kit.FONT = th.font; kit.LABEL = False
m = lambda s: f"<m>{s}</m>"
def T(x, y, w, t, size=14, align="c", color=None, h=20): return text(x, y, w, h, t, size=size, align=align, color=color or th.ink)
def seg(x, y, w, h, fill, name="segment"): return box(x, y, w, h, fill=fill, line=th.block_line, lw=th.lw_block, name=name)

W, H = 900, 430
T(14, 8, 30, "<b>a</b>", size=17, align="l", h=22); T(44, 10, 300, "Video of a procedure", align="l")
box(40, 32, 820, 78, fill=th.soft_fill, line=th.block_line, lw=th.lw_block, name="video strip frame")
for i, x in enumerate([52, 172, 292, 628, 748]):
    box(x, 42, 100, 58, "Frame", fill="FFFFFF", line=th.muted, lw=1, size=12, color=th.muted, name="frame placeholder")
T(410, 58, 200, "...", size=20)
model = box(380, 140, 140, 46, "Model " + m("f"), fill=th.fills[0], line=th.block_line, lw=th.lw_block, r=th.radius, size=15, color=themes.text_on(th.fills[0], th))
arrow([(450, 110), (450, 140)], color=th.arrow, lw=th.lw_arrow, name="data flow")
arrow([(450, 186), (450, 216)], color=th.arrow, lw=th.lw_arrow, name="data flow")
box(14, 216, 872, 204, fill=None, line=th.frame, lw=th.lw_frame, dash=True, name="decoded activity frame")
T(30, 224, 300, "Decoded activity", align="l")
# level 1: the whole procedure, one step picked out
seg(60, 256, 780, 26, th.soft_fill); step = seg(300, 256, 90, 26, th.fills[1]); T(300, 236, 90, "Step " + m("k"), size=13)
arrow([(60, 296), (130, 296)], color=th.arrow, lw=1.2, name="time axis"); T(60, 300, 70, "Time", size=12, align="l")
# zoom to level 2: the step split into ordered sub-steps
polyline([(300, 282), (140, 330)], color=th.arrow, lw=1.1, dash=True, name="zoom guide")
polyline([(390, 282), (760, 330)], color=th.arrow, lw=1.1, dash=True, name="zoom guide")
cat = th.categorical; xs = 140
for wid, c in ((150, cat[0]), (90, th.soft_fill), (170, cat[1]), (70, th.soft_fill), (140, cat[2])):
    seg(xs, 330, wid, 28, c); xs += wid
for x, wdt, lab in ((140, 150, "Sub-step A"), (380, 170, "Sub-step B"), (620, 140, "Sub-step C")): T(x, 362, wdt, lab, size=13)
T(140, 386, 620, "Second level: what is done inside the step", size=12, color=th.muted)
kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)
if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("5", "Video to nested timeline", kit.FONT, W, H, list(kit.scene))]; to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
