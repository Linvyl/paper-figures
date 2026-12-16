"""Example 1: a one-row pipeline (input, encoder, latent, decoder, output) with a training-only path.
Copy this file and rewrite the scene for your paper. Usage: python example_pipeline.py OUT_DIR [THEME]"""
import sys
from pathlib import Path
import figkit as kit
from figkit import *
import themes
th = themes.get(sys.argv[2] if len(sys.argv) > 2 else None)
kit.scene.clear(); kit.FONT = th.font; kit.LABEL = False
m = lambda s: f"<m>{s}</m>"
def T(x, y, w, t, size=16, align="c", color=None, h=22): return text(x, y, w, h, t, size=size, align=align, color=color or th.ink)
def block(slot, t, fill=None, line=None):
    fill = fill or th.block_fill
    return box(*slot, t, fill=fill, line=line or th.block_line, lw=th.lw_block, r=th.radius, size=18, color=themes.text_on(fill, th))
def flow(p, dash=False, **k): return arrow(p, color=th.arrow, lw=th.lw_arrow, dash=dash, name="training only" if dash else "data flow", **k)

W, H = 900, 300
box(4, 6, W - 8, H - 12, fill=th.panel_fill, line=th.frame, lw=th.lw_frame, r=16, dash=th.dash_frames, name="panel frame")
T(4, 22, W - 8, "<b>Method overview (schematic)</b>", size=19, h=26)
s = row(34, 96, [120, 150, 110, 150, 130], 84, gap=42)
x_in = block(s[0], "Input " + m("x"), fill=th.soft_fill)
enc = block(s[1], "Encoder " + m("f") + "<sub>" + m("θ") + "</sub>", fill=th.fills[0])
lat = block((s[2][0], s[2][1] + 17, s[2][2], 50), m("z") + " ∈ <r>ℝ</r><sup>" + m("d") + "</sup>", fill=th.fills[1])
dec = block(s[3], "Decoder " + m("g") + "<sub>" + m("ϕ") + "</sub>", fill=th.fills[2])
out = block(s[4], "Output " + m(hat("x")), fill=th.accent_fill, line=th.accent)
for a, b in ((x_in, enc), (enc, lat), (lat, dec), (dec, out)): connect(a, b, color=th.arrow, lw=th.lw_arrow, name="data flow")
loss = box(360, 214, 180, 34, "Loss  ‖" + m("x") + " − " + m(hat("x")) + "‖<sup>2</sup>", fill=th.soft_fill, r=5, size=16, color=th.ink, name="loss")
flow([mid(x_in, "b"), (mid(x_in, "b")[0], 231), (360, 231)], dash=True); flow([mid(out, "b"), (mid(out, "b")[0], 231), (540, 231)], dash=True)
flow([(40, 270), (90, 270)]); T(98, 259, 110, "Data flow", align="l")
flow([(230, 270), (280, 270)], dash=True); T(288, 259, 130, "Training only", align="l")

kit.scene.sort(key=lambda k: 0 if k["name"] == "panel frame" else 1)
if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("1", "Method overview", kit.FONT, W, H, list(kit.scene))]; to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
