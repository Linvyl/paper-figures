"""Example 4 (medical): overview of a clinical AI method in three lanes that medical readers expect:
(a) data and reference standard, (b) model, (c) evaluation and intended use. Left to right inside each lane.
Names are generic: replace each with the term the paper uses. Usage: python example_medical_pipeline.py OUT_DIR [THEME]"""
import sys
from pathlib import Path
import figkit as kit
from figkit import *
import themes
th = themes.get(sys.argv[2] if len(sys.argv) > 2 else "med-nature")
kit.scene.clear(); kit.FONT = th.font; kit.LABEL = False
m = lambda s: f"<m>{s}</m>"
def T(x, y, w, t, size=15, align="c", color=None, h=20): return text(x, y, w, h, t, size=size, align=align, color=color or th.ink)
def blk(slot, t, fill=None, line=None):
    fill = fill or th.block_fill
    return box(*slot, t, fill=fill, line=line or th.block_line, lw=th.lw_block, r=th.radius, size=15, color=themes.text_on(fill, th))
def flow(p, dash=False, **k): return arrow(p, color=th.arrow, lw=th.lw_arrow, dash=dash, name="training only" if dash else "data flow", **k)
def lane(y, h, tag, title):
    box(6, y, W - 12, h, fill=th.panel_fill, line=th.frame, lw=th.lw_frame, r=8, dash=th.dash_frames, name="lane frame")
    T(40, y + 8, 300, f"<b>{tag}</b>  {title}", size=16, align="l")

W, H = 900, 520
lane(6, 160, "a", "Data and reference standard")
a = row(40, 62, [170, 170, 190, 190], 76, gap=34)
src = blk(a[0], "Patients\nat " + m("S") + " sites", fill=th.soft_fill); acq = blk(a[1], "Acquisition\n(modality, protocol)")
pre = blk(a[2], "De-identification\nand preprocessing"); ref = blk(a[3], "Reference standard\n(expert readers)", fill=th.accent_fill, line=th.accent)
for p, q in ((src, acq), (acq, pre)): connect(p, q, color=th.arrow, lw=th.lw_arrow, name="data flow")
lane(178, 168, "b", "Model")
b = row(40, 240, [170, 170, 190, 190], 76, gap=34)
inp = blk(b[0], "Input " + m("x"), fill=th.soft_fill); enc = blk(b[1], "Encoder " + m("f"), fill=th.fills[0])
head = blk(b[2], "Prediction head " + m("g"), fill=th.fills[1]); out = blk(b[3], "Output " + m(hat("y")) + "\nwith uncertainty", fill=th.fills[2])
for p, q in ((inp, enc), (enc, head), (head, out)): connect(p, q, color=th.arrow, lw=th.lw_arrow, name="data flow")
flow([mid(pre, "b"), (mid(pre, "b")[0], 170), (mid(inp, "t")[0], 170), mid(inp, "t")])
flow([mid(ref, "b"), (mid(ref, "b")[0], 200), (mid(head, "t")[0], 200), mid(head, "t")], dash=True)
lane(358, 156, "c", "Evaluation and intended use")
c = row(40, 412, [170, 170, 190, 190], 76, gap=34)
it = blk(c[0], "Internal test\n(held-out patients)"); et = blk(c[1], "External test\n(other site)", fill=th.accent_fill, line=th.accent)
met = blk(c[2], "Metrics with 95% CI\nand subgroups"); use = blk(c[3], "Intended use\n(reader support)", fill=th.soft_fill)
flow([mid(out, "b"), (mid(out, "b")[0], 350), (22, 350), (22, mid(it, "l")[1]), mid(it, "l")])
for p, q in ((it, et), (et, met), (met, use)): connect(p, q, color=th.arrow, lw=th.lw_arrow, name="data flow")
flow([(600, 30), (640, 30)]); T(646, 20, 90, "Data flow", size=14, align="l")
flow([(746, 30), (786, 30)], dash=True); T(792, 20, 100, "Training only", size=14, align="l")

kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)
if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("4", "Clinical AI overview", kit.FONT, W, H, list(kit.scene))]; to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
