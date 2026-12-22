"""The CF-Seg method figure (Mehta et al., MICCAI 2025, arXiv:2506.16213, CC BY 4.0) in four layouts and any palette.
Same content and labels as demo/walkthrough (see its build/notation_table.md); only layout and colour change.
  A  one tinted panel, left to right, evidence strip below (the walkthrough's pick)
  B  two rows: the standard pipeline above, CF-Seg below, the expert reference on the right
  C  panels a / b / c: the pipeline, the three inference steps, the evidence
  D  overview with a zoomed inset of the DSCM
draw(pal, layout) fills figkit's scene; pal comes from palette_to_roles() (four hex colours -> figure roles)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "skills/paper-figures/scripts"))
import figkit as kit
from figkit import add, arrow, box, text, polyline
import palettes as P

IMG = ROOT / "demo/walkthrough/images"
W = 720
T_HEAD, T_LAB, T_TXT, T_SM = 15.5, 14.5, 13.5, 13       # at 4.8 in: 7.4, 7.0, 6.5, 6.2 pt
AUTHORS = ["3E8E41", "D8B24E", "6E9FCF", "D8EAD2"]     # the authors' Fig. 2 colours: green, cream-gold, sky blue, sage

def palette_to_roles(colors):
    """Four palette colours -> the roles this figure needs: a pale panel, two module colours, an accent, a dark ink."""
    by_l = sorted(colors, key=lambda c: P.lab(c)[0]); dark, light = by_l[0], by_l[-1]
    mods = sorted(by_l[1:3] if P.lab(by_l[1])[0] < 88 else by_l[0:2], key=lambda c: P.lab(c)[0])
    r = P.theme_roles(colors)
    tint = lambda c, t: P.mix(c, "FFFFFF", t)
    return dict(ink=r["ink"], muted=P.mix(r["ink"], "FFFFFF", 0.38), arrow=r["ink"],
                panel=tint(light, 0.5) if P.lab(light)[0] < 96 else tint(by_l[2], 0.8), panel_line=P.mix(light, dark, 0.28),
                m1=tint(mods[0], 0.55), m1_line=P.mix(mods[0], "000000", 0.12), m2=tint(mods[1], 0.55), m2_line=P.mix(mods[1], "000000", 0.12),
                accent=r["accent"], soft=tint(light, 0.75), card="FFFFFF", evid_line=P.mix(light, dark, 0.2))

# ---------------- pieces ----------------
def bowtie(x, y, w, h, fill, line, name):
    n = h * 0.36; m = x + w / 2
    add("poly", pts=[(x, y), (m, y + n), (m, y + h - n), (x, y + h)], fill=fill, line=line, lw=1.3, name=name + " encoder")
    add("poly", pts=[(m, y + n), (x + w, y), (x + w, y + h), (m, y + h - n)], fill=fill, line=line, lw=1.3, name=name + " decoder")

def picture(c, x, y, s, f, top=None, bottom=None, top_color=None, frame=None, rl=False):
    if top: text(x - 24, y - 22, s + 48, 20, f"<b>{top}</b>", size=T_LAB, color=top_color or c["ink"], align="c")
    add("img", x=x, y=y, w=s, h=s, path=str(IMG / f), line=frame, lw=2.2 if frame else 0, name=f)
    if bottom: text(x - 28, y + s + 3, s + 56, 18, bottom, size=T_TXT, color=c["muted"], align="c")
    if rl:                                              # R and L on the mask, so it reads in greyscale
        for t, dx in (("R", 0.13), ("L", 0.74)):
            text(x + dx * s - 8, y + 0.32 * s - 9, 16, 18, f"<b>{t}</b>", size=T_LAB, color="FFFFFF", align="c")

def flow(c, x0, x1, y): arrow([(x0, y), (x1, y)], color=c["arrow"], lw=2.0, name="flow")
def down(c, x, y0, y1): arrow([(x, y0), (x, y1)], color=c["arrow"], lw=1.6, name="flow")

def module(c, which, x, y, w, h, label, note=None):
    fill, line = (c["m1"], c["m1_line"]) if which == 1 else (c["m2"], c["m2_line"])
    bowtie(x, y, w, h, fill, line, label)
    text(x - 14, y + h + 4, w + 28, 20, f"<b>{label}</b>", size=T_LAB, color=c["ink"], align="c")
    if note: text(x - 30, y + h + 24, w + 60, 34, note, size=T_SM, color=c["muted"], align="c")

STEPS = ["<b>1</b>  Abduction", "<b>2</b>  Action: <i>do</i>(Healthy)", "<b>3</b>  Prediction"]
STEPS_LONG = [("1  Abduction", "infer <m>P</m><sub><m>U</m>|<m>X</m></sub> from the image"),
              ("2  Action", "intervene: <i>do</i>(Healthy)"),
              ("3  Prediction", "generate the counterfactual")]

def chips(c, x, y, w=148):
    for i, s in enumerate(STEPS):
        box(x, y + i * 19, w, 16, s, fill="FFFFFF", line=c["m1_line"], lw=0.9, r=8, size=T_SM, color=c["ink"], name=f"step {i + 1}")

def legend(c, x, y):
    for i, (col, t) in enumerate((("E5231E", "R  right lung"), ("2BC52B", "L  left lung"))):
        box(x, y + 8 + i * 18, 12, 3, fill=col, line=None, name=t + " swatch")
        text(x + 16, y + i * 18, 90, 18, t, size=T_SM, color=c["ink"])

def evidence(c, x, y, s=78, gap=126, captions=True):
    for k, (f, top, bottom) in enumerate((("fig1_expert.png", "Expert", "reference"), ("fig1_unet.png", "U-Net", "observation"),
                                          ("fig1_cfseg.png", "CF-Seg", "counterfactual"))):
        hi = top == "CF-Seg"
        picture(c, x + k * gap, y, s, f, top, bottom if captions else None, top_color=c["accent"] if hi else None, frame=c["accent"] if hi else None)

HEAD = "<b>CF-Seg</b>   segment a pseudo-healthy counterfactual instead of the diseased image"
WHY = "on the counterfactual, the same U-Net\ncomes closer to the expert"

# ---------------- layouts ----------------
def layout_A(c):
    box(8, 8, W - 16, 252, fill=c["panel"], line=c["panel_line"], lw=1.2, r=10, name="panel frame")
    text(26, 16, 660, 22, HEAD, size=T_HEAD, color=c["ink"])
    S, IY = 100, 72
    picture(c, 28, IY, S, "fig2_observation.png", "Observation", "pleural effusion")
    module(c, 1, 164, IY + 2, 112, S - 4, "DSCM")
    picture(c, 314, IY, S, "fig2_counterfactual.png", "Counterfactual", "<i>do</i>(Healthy)")
    module(c, 2, 452, IY + 2, 104, S - 4, "U-Net", "trained as usual;\nno changes needed")
    picture(c, 592, IY, S, "fig2_cfseg_segmentation.png", "Segmentation", rl=True)
    for a, b in ((130, 160), (280, 310), (418, 448), (560, 588)): flow(c, a, b, IY + S / 2)
    chips(c, 146, 198); legend(c, 600, 176)
    EY = 274
    box(8, EY, W - 16, 130, fill=c["card"], line=c["evid_line"], lw=1.0, r=10, name="evidence frame")
    text(28, EY + 22, 270, 60, "<b>Why it helps</b>\nsubject with pleural effusion (paper, Fig. 1)", size=T_TXT, color=c["ink"])
    text(28, EY + 70, 270, 40, WHY, size=T_TXT, color=c["accent"])
    evidence(c, 332, EY + 24)
    return 412

def layout_B(c):
    text(14, 6, 690, 22, HEAD, size=T_HEAD, color=c["ink"])
    rows = [("Standard", 40, False), ("CF-Seg", 178, True)]
    for name, y, cf in rows:
        box(8, y, 560, 126, fill=c["panel"] if cf else c["soft"], line=c["panel_line"] if cf else None, lw=1.2, r=10, name=f"{name} frame")
        text(20, y + 8, 200, 20, f"<b>{name}</b>", size=T_LAB, color=c["accent"] if cf else c["ink"])
        ym = y + 66
        box(22, ym - 22, 92, 44, "Observation\n<i>pleural effusion</i>", fill="FFFFFF", line=c["panel_line"], lw=1, r=6, size=T_SM, color=c["ink"])
        if cf:
            flow(c, 114, 138, ym); module(c, 1, 140, ym - 40, 86, 72, "DSCM")
            flow(c, 228, 252, ym)
            box(254, ym - 22, 96, 44, "Counterfactual\n<i>do</i>(Healthy)", fill="FFFFFF", line=c["m1_line"], lw=1.2, r=6, size=T_SM, color=c["ink"])
            flow(c, 350, 374, ym)
        else:
            arrow([(114, ym), (374, ym)], color=c["arrow"], lw=2.0, name="flow")
            text(170, ym - 22, 160, 18, "segment the image directly", size=T_SM, color=c["muted"], align="c")
        module(c, 2, 376, ym - 40, 80, 72, "U-Net")
        flow(c, 458, 474, ym)
        picture(c, 476, ym - 42, 84, "fig1_cfseg.png" if cf else "fig1_unet.png", frame=c["accent"] if cf else None)
    # expert reference on the right, for both rows
    box(580, 40, 132, 264, fill=c["card"], line=c["evid_line"], lw=1.0, r=10, name="reference frame")
    picture(c, 604, 100, 84, "fig1_expert.png", "Expert", "reference")
    text(586, 220, 120, 76, "on the counter-\nfactual, the same\nU-Net comes closer\nto the expert", size=T_SM, color=c["accent"], align="c")
    text(14, 312, 700, 36, "Subject with pleural effusion (paper, Fig. 1).\nDSCM: 1 Abduction · 2 Action <i>do</i>(Healthy) · 3 Prediction.",
         size=T_SM, color=c["muted"])
    return 354

def layout_C(c):
    # a: the pipeline
    box(8, 8, W - 16, 186, fill=c["panel"], line=c["panel_line"], lw=1.2, r=10, name="panel a frame")
    text(22, 14, 680, 22, "<b>a</b>   " + HEAD, size=T_HEAD, color=c["ink"])
    S, IY = 92, 62
    xs = [40, 168, 300, 432, 566]
    picture(c, xs[0], IY, S, "fig2_observation.png", "Observation", "pleural effusion")
    module(c, 1, xs[1], IY + 4, 104, S - 8, "DSCM")
    picture(c, xs[2], IY, S, "fig2_counterfactual.png", "Counterfactual", "<i>do</i>(Healthy)")
    module(c, 2, xs[3], IY + 4, 98, S - 8, "U-Net")
    picture(c, xs[4], IY, S, "fig2_cfseg_segmentation.png", "Segmentation", rl=True)
    for a, b in ((136, 164), (276, 296), (396, 428), (534, 562)): flow(c, a, b, IY + S / 2)
    # b: the inference steps
    box(8, 204, 300, 194, fill=c["soft"], line=None, r=10, name="panel b frame")
    text(22, 212, 280, 20, "<b>b</b>   inside the DSCM (Sec. 3.1)", size=T_LAB, color=c["ink"])
    for i, (h, d) in enumerate(STEPS_LONG):
        y = 242 + i * 50
        box(24, y, 268, 38, f"<b>{h}</b>\n{d}", fill="FFFFFF", line=c["m1_line"], lw=1.0, r=8, size=T_SM, color=c["ink"], name=f"step {i + 1}")
        if i < 2: down(c, 158, y + 38, y + 50)
    # c: the evidence
    box(318, 204, W - 326, 194, fill=c["card"], line=c["evid_line"], lw=1.0, r=10, name="panel c frame")
    text(332, 212, 370, 20, "<b>c</b>   why it helps (paper, Fig. 1)", size=T_LAB, color=c["ink"])
    evidence(c, 346, 258, s=84, gap=122)
    text(332, 370, 370, 20, WHY.replace("\n", " "), size=T_SM, color=c["accent"], align="c")
    return 406

def layout_D(c):
    box(8, 8, W - 16, 404, fill=c["panel"], line=c["panel_line"], lw=1.2, r=10, name="panel frame")
    text(26, 16, 660, 22, HEAD, size=T_HEAD, color=c["ink"])
    S, IY = 92, 66
    xs = [40, 170, 304, 438, 574]
    picture(c, xs[0], IY, S, "fig2_observation.png", "Observation", "pleural effusion")
    module(c, 1, xs[1], IY + 4, 104, S - 8, "DSCM")
    picture(c, xs[2], IY, S, "fig2_counterfactual.png", "Counterfactual", "<i>do</i>(Healthy)")
    module(c, 2, xs[3], IY + 4, 98, S - 8, "U-Net", "no changes needed")
    picture(c, xs[4], IY, S, "fig2_cfseg_segmentation.png", "Segmentation", rl=True)
    for a, b in ((136, 166), (278, 300), (400, 434), (540, 570)): flow(c, a, b, IY + S / 2)
    # zoomed inset of the DSCM
    IX, IYn, IW, IH = 26, 214, 300, 186
    box(IX, IYn, IW, IH, fill="FFFFFF", line=c["m1_line"], lw=1.1, r=8, name="inset frame")
    polyline([(xs[1], IY + S + 22), (IX, IYn)], color=c["m1_line"], lw=0.9, dash=True, name="zoom guide")
    polyline([(xs[1] + 104, IY + S + 22), (IX + IW, IYn)], color=c["m1_line"], lw=0.9, dash=True, name="zoom guide")
    text(IX + 12, IYn + 8, 280, 20, "<b>Inside the DSCM</b>  (Sec. 3.1)", size=T_LAB, color=c["ink"])
    for i, (h, d) in enumerate(STEPS_LONG):
        y = IYn + 36 + i * 48
        box(IX + 14, y, IW - 28, 36, f"<b>{h}</b>  {d}", fill=c["m1"], line=None, r=8, size=T_SM, color=c["ink"], name=f"step {i + 1}")
        if i < 2: down(c, IX + IW / 2, y + 36, y + 48)
    # evidence, right
    box(342, 214, 360, 186, fill=c["card"], line=c["evid_line"], lw=1.0, r=8, name="evidence frame")
    text(356, 222, 330, 20, "<b>Why it helps</b>  (paper, Fig. 1)", size=T_LAB, color=c["ink"])
    evidence(c, 380, 272, s=70, gap=106, captions=False)
    text(356, 362, 330, 34, WHY, size=T_SM, color=c["accent"], align="c")
    return 420

LAYOUTS = dict(A=layout_A, B=layout_B, C=layout_C, D=layout_D)
NAMES = dict(A="One tinted panel, left to right", B="Two rows: standard vs CF-Seg", C="Panels a / b / c", D="Overview + zoomed inset")

def draw(colors, layout):
    kit.scene.clear(); kit.FONT = "Arial"; kit.LABEL = False
    c = palette_to_roles(colors)
    H = LAYOUTS[layout](c)
    kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)
    return H

def export(colors, layout, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    H = draw(colors, layout); kit.SW, kit.SH = W + 20, H + 20
    F = [("1", f"CF-Seg layout {layout}", kit.FONT, W, H, list(kit.scene))]
    kit.to_pptx(out / "figure.pptx", F); kit.to_drawio(out / "figure.drawio", F)
