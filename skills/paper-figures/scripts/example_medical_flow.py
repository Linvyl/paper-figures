"""Example 3 (medical): participant flow and data split for a clinical AI study, in the layout that
CONSORT, STARD and TRIPOD flow diagrams share: a vertical spine, exclusions to the right, the split at the bottom.
Counts are placeholders (N1, E1, ...): replace every one with the number stated in the paper, and check that they add up.
Usage: python example_medical_flow.py OUT_DIR [THEME]"""
import sys
from pathlib import Path
import figkit as kit
from figkit import *
import themes
th = themes.get(sys.argv[2] if len(sys.argv) > 2 else "med-lancet")
kit.scene.clear(); kit.FONT = th.font; kit.LABEL = False
def T(x, y, w, t, size=15, align="c", color=None, h=20): return text(x, y, w, h, t, size=size, align=align, color=color or th.ink)
def step(x, y, w, h, title, n, fill=None):
    fill = fill or th.block_fill
    return box(x, y, w, h, f"<b>{title}</b>\n{n}", fill=fill, line=th.block_line, lw=th.lw_block, r=th.radius, size=15, color=themes.text_on(fill, th))
def excl(x, y, w, h, lines):
    return box(x, y, w, h, "<b>Excluded</b>\n" + "\n".join(lines), fill=th.soft_fill, line=th.block_line, lw=1.0, r=th.radius, size=13, color=th.ink)
def flow(p, **k): return arrow(p, color=th.arrow, lw=th.lw_arrow, name="participant flow", **k)

W, H = 760, 560; SX, SW_ = 150, 260; CX = SX + SW_ / 2
s1 = step(SX, 20, SW_, 56, "Assessed for eligibility", "n = N1")
s2 = step(SX, 138, SW_, 56, "Eligible", "n = N2")
s3 = step(SX, 256, SW_, 56, "Included in analysis", "n = N3", fill=th.fills[0])
e1 = excl(470, 82, 270, 62, ["Age below 18 years (n = E1)", "No reference standard (n = E2)"])
e2 = excl(470, 200, 270, 62, ["Unreadable image (n = E3)", "Withdrew consent (n = E4)"])
flow([mid(s1, "b"), mid(s2, "t")]); flow([mid(s2, "b"), mid(s3, "t")])
flow([(CX, 113), (470, 113)]); flow([(CX, 231), (470, 231)])
# split: development data stays inside one frame; external data is visibly separate
box(20, 362, 500, 178, fill=th.panel_fill, line=th.frame, lw=th.lw_frame, r=10, dash=True, name="development frame")
T(20, 512, 500, "Development site (split by patient)", size=14, color=th.muted)
xs = spread(36, 504, 3, 146)
tr = step(xs[0], 402, 146, 58, "Training", "n = N4", fill=th.fills[1])
va = step(xs[1], 402, 146, 58, "Tuning", "n = N5", fill=th.fills[1])
te = step(xs[2], 402, 146, 58, "Internal test", "n = N6", fill=th.fills[2])
ex = step(560, 402, 180, 58, "External test", "n = N7, other site", fill=th.accent_fill)
ex["line"] = th.accent
flow([mid(s3, "b"), (CX, 340)], head=False); flow([(xs[0] + 73, 340), (xs[2] + 73, 340)], head=False)
for b in (tr, va, te): flow([(mid(b, "t")[0], 340), mid(b, "t")])
T(560, 372, 180, "Independent cohort", size=14, color=th.muted)

kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)
if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("3", "Participant flow", kit.FONT, W, H, list(kit.scene))]; to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
