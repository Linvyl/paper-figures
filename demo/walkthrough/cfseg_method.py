"""Walkthrough demo: the method figure of CF-Seg (Mehta et al., MICCAI 2025, arXiv:2506.16213, CC BY 4.0), rebuilt with the skill.
Layout chosen in round 2: option B, one tinted method panel with an image strip, plus an evidence strip below.
Palette: the authors' own Fig. 2 colours (sage panel, cream DSCM, sky-blue U-Net), confirmed in step 2.
Every label comes from the paper (see build/notation_table.md); images are the paper's own, cropped from Fig. 1 and Fig. 2.
Usage: python ../../skills/paper-figures/scripts/build.py cfseg_method.py build --width-in 4.8 --venue miccai"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "skills/paper-figures/scripts"))
import figkit as kit
from figkit import *

kit.scene.clear(); kit.FONT = "Arial"; kit.LABEL = False
IMG = HERE / "images"
INK, MUTED, ARROW = "26302A", "5B665D", "3A433C"
SAGE, SAGE_LINE = "E4F0DD", "A9CB98"          # the CF-Seg panel (authors' green)
CREAM, CREAM_LINE = "FFF1C9", "D8B24E"        # DSCM
SKY, SKY_LINE = "D3E6F7", "6E9FCF"            # U-Net
ACCENT = "3E8E41"                             # do(Healthy) and the highlight on CF-Seg
T_HEAD, T_LAB, T_TXT, T_SM = 15.5, 14.5, 13.5, 13   # at 4.8 in (scale 0.48): 7.4, 7.0, 6.5, 6.2 pt
W = 720

def bowtie(x, y, w, h, fill, line, name):
    """Encoder narrowing into a decoder, drawn as two trapezoids that meet at the bottleneck (as in the authors' figure)."""
    n = h * 0.36; m = x + w / 2
    add("poly", pts=[(x, y), (m, y + n), (m, y + h - n), (x, y + h)], fill=fill, line=line, lw=1.3, name=name + " encoder")
    add("poly", pts=[(m, y + n), (x + w, y), (x + w, y + h), (m, y + h - n)], fill=fill, line=line, lw=1.3, name=name + " decoder")
    return dict(x=x, y=y, w=w, h=h)

def picture(x, y, s, path, top, bottom=None, top_color=INK, frame=None, name="image"):
    text(x - 20, y - 24, s + 40, 20, f"<b>{top}</b>", size=T_LAB, color=top_color, align="c")
    add("img", x=x, y=y, w=s, h=s, path=str(path), line=frame, lw=2.2 if frame else 0, name=name)
    if bottom: text(x - 24, y + s + 4, s + 48, 20, bottom, size=T_TXT, color=MUTED, align="c")
    return dict(x=x, y=y, w=s, h=s)

def flow(a, b, y):
    arrow([(a, y), (b, y)], color=ARROW, lw=2.0, name="flow")

# ---------------- the method panel ----------------
P = box(8, 8, W - 16, 252, fill=SAGE, line=SAGE_LINE, lw=1.2, r=10, name="CF-Seg panel")
text(26, 16, 640, 22, "<b>CF-Seg</b>   segment a pseudo-healthy counterfactual instead of the diseased image",
     size=T_HEAD, color=INK)
S, IY = 100, 72
obs = picture(28, IY, S, IMG / "fig2_observation.png", "Observation", "pleural effusion", name="observation")
dscm = bowtie(164, IY + 2, 112, S - 4, CREAM, CREAM_LINE, "DSCM")
text(150, IY + S + 4, 140, 20, "<b>DSCM</b>", size=T_LAB, color=INK, align="c")
cf = picture(314, IY, S, IMG / "fig2_counterfactual.png", "Counterfactual", "<i>do</i>(Healthy)", name="counterfactual")
unet = bowtie(452, IY + 2, 104, S - 4, SKY, SKY_LINE, "U-Net")
text(434, IY + S + 4, 140, 20, "<b>U-Net</b>", size=T_LAB, color=INK, align="c")
text(424, IY + S + 24, 160, 36, "trained as usual;\nno changes needed", size=T_SM, color=MUTED, align="c")
seg = picture(592, IY, S, IMG / "fig2_cfseg_segmentation.png", "Segmentation", name="segmentation")
ym = IY + S / 2
for x0, x1 in ((130, 160), (280, 310), (418, 448), (560, 588)):
    flow(x0, x1, ym)

# the three steps of counterfactual inference (Sec. 3.1), under the DSCM
steps = ["<b>1</b>  Abduction", "<b>2</b>  Action: <i>do</i>(Healthy)", "<b>3</b>  Prediction"]
for i, s in enumerate(steps):
    box(146, 198 + i * 19, 148, 16, s, fill="FFFFFF", line=CREAM_LINE, lw=0.9, r=8, size=T_SM, color=INK, name=f"step {i + 1}")
# legend for the masks (Fig. 1 caption); R and L also on the image, so the masks read in greyscale
for i, (c, t) in enumerate((("E5231E", "R  right lung"), ("2BC52B", "L  left lung"))):
    box(600, 184 + i * 18, 12, 3, fill=c, line=None, name=t + " swatch")
    text(616, 176 + i * 18, 90, 18, t, size=T_SM, color=INK)
for t, dx, dy in (("R", 13, 32), ("L", 74, 32)):
    text(592 + dx - 8, IY + dy - 9, 16, 18, f"<b>{t}</b>", size=T_LAB, color="FFFFFF", align="c")

# ---------------- evidence panel (Fig. 1, another subject) ----------------
EY = 274
box(8, EY, W - 16, 130, fill="FFFFFF", line="D3DBD0", lw=1.0, r=10, name="evidence panel")
text(28, EY + 22, 270, 60, "<b>Why it helps</b>\nsubject with pleural effusion (paper, Fig. 1)", size=T_TXT, color=INK)
text(28, EY + 70, 270, 40, "on the counterfactual, the same U-Net\ncomes closer to the expert", size=T_TXT, color=ACCENT)
s2, gx = 78, [332, 458, 584]
for (f, top, bottom, col, frame), x in zip([("fig1_expert.png", "Expert", "reference", INK, None),
                                             ("fig1_unet.png", "U-Net", "observation", INK, None),
                                             ("fig1_cfseg.png", "CF-Seg", "counterfactual", ACCENT, ACCENT)], gx):
    text(x - 20, EY + 6, s2 + 40, 18, f"<b>{top}</b>", size=T_LAB, color=col, align="c")
    add("img", x=x, y=EY + 24, w=s2, h=s2, path=str(IMG / f), line=frame, lw=2.2 if frame else 0, name=f"evidence {top}")
    text(x - 30, EY + 24 + s2 + 4, s2 + 60, 16, bottom, size=T_SM, color=MUTED, align="c")

H = 412
if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "build"); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("1", "CF-Seg method figure", kit.FONT, W, H, list(kit.scene))]
    to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
