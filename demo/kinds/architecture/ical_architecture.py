"""Architecture demo: ICAL (Zhu, Gao, Zhao, ICDAR 2024, arXiv:2405.09032, CC BY 4.0), a new figure built with the skill.
Every label comes from the paper (notation_table.md). The input image is the authors' own, cropped from their Fig. 2.
Three variants, one script:
  A  one panel, left to right, the two new modules in the accent, token rows aligned at the right
  B  (a) overview on one row, (b) what the ICCM is trained to predict, token by token
  C  three titled columns: encode, decode, correct (new)
Usage: python ../../../skills/paper-figures/scripts/build.py ical_architecture.py OUT --width-in 4.8 --venue icdar A"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "skills/paper-figures/scripts"))
import figkit as kit
from figkit import *

VARIANT = (sys.argv[2] if len(sys.argv) > 2 else "A").upper()
kit.scene.clear(); kit.FONT = "Arial"; kit.LABEL = False
IMG = HERE / "images" / "input_B_m1.png"

# Colour roles per variant (palettes from Color Hunt, see README.md)
PAL = {
    # 15133C 73777B EC994B F1EEE9: navy ink, grey standard modules, orange accent on the contribution, cream panel
    "A": dict(ink="15133C", muted="5E6268", arrow="2E2C4F", panel="F7F5F1", panel_line="E2DDD3",
              std="E9E7E3", std_line="9A9DA1", acc="EC994B", acc_fill="FBE3C8", acc_line="C9741F", acc_text="8A4A0C",
              space="E4E4E4", other="FFFFFF"),
    # 364F6B 3FC1C9 F5F5F5 FC5185: slate ink, teal standard modules, pink accent
    "B": dict(ink="27384D", muted="5A6878", arrow="364F6B", panel="F5F7F9", panel_line="DCE3EA",
              std="D5F0F2", std_line="3FA6AD", acc="FC5185", acc_fill="FFE0E8", acc_line="D63566", acc_text="A3164A",
              space="E2E6EA", other="FFFFFF"),
    # 2B3467 BAD7E9 FCFFE7 EB455F: navy ink, light-blue standard modules, coral accent, cream column for the new part
    "C": dict(ink="2B3467", muted="56608A", arrow="2B3467", panel="F3F8FC", panel_line="D3E3EF",
              std="BAD7E9", std_line="6E9CBD", acc="EB455F", acc_fill="FDE3E7", acc_line="C42A44", acc_text="A31D35",
              space="E3E6EE", other="FFFFFF", cream="FCFFE7", cream_line="DCDFB8"),
}[VARIANT]
P = PAL
T_HEAD, T_LAB, T_TXT, T_SM = 16, 14.5, 13.5, 13      # x0.48 at 4.8 in: 7.7, 7.0, 6.5, 6.2 pt
W = 720
m = lambda s: f"<m>{s}</m>"
E = "<b>E</b>" + "<sub><m>feature</m></sub>"
I = "<b>I</b>" + "<sub><m>feature</m></sub>"
V = "<b>V</b>" + "<sub><m>feature</m></sub>"
L = lambda s: "ℒ" + f"<sub><m>{s}</m></sub>"
FF = "<b>F</b>"
FATT = "<b>f</b><sub><m>att</m></sub>"

def block(x, y, w, h, t, new=False, size=T_LAB, name=None):
    if new:
        return box(x, y, w, h, t, fill=P["acc_fill"], line=P["acc_line"], lw=2.0, r=9, size=size, color=P["ink"], name=name)
    return box(x, y, w, h, t, fill=P["std"], line=P["std_line"], lw=1.1, r=9, size=size, color=P["ink"], name=name)

def flow(pts, dash=False, name="data flow", color=None):
    return arrow(pts, color=color or P["arrow"], lw=1.6, dash=dash, name=name)

def T(x, y, w, h, t, size=T_TXT, color=None, align="c"):
    return text(x, y, w, h, t, size=size, color=color or P["ink"], align=align)

IMPLICIT = {"_", "{", "}", "^"}
SP = "‹s›"   # the paper's <s> (<space>); single guillemets so every renderer shows it (see notation_table.md)
def chips(x, y, toks, cw=26, ch=24, gap=2, name="tokens"):
    """One LaTeX token per chip. Implicit characters (^ _ { }) in the accent, <space> in grey, other characters white."""
    out = []
    for i, t in enumerate(toks):
        cx = x + i * (cw + gap)
        if t in IMPLICIT:
            out.append(box(cx, y, cw, ch, f"<b>{t}</b>", fill=P["acc"], line=P["acc_line"], lw=1.2, r=5, size=T_LAB, color="FFFFFF", name=f"{name} implicit"))
        elif t == SP:
            out.append(box(cx, y, cw, ch, SP, fill=P["space"], line="B9BEC6", lw=0.8, r=5, size=12.5, color=P["muted"], name=f"{name} space"))
        else:
            out.append(box(cx, y, cw, ch, t, fill=P["other"], line=P["ink"], lw=1.0, r=5, size=T_LAB, color=P["ink"], name=f"{name} char"))
    return out

PRED = ["B", "_", "{", "m", "+", "1", "}"]
IMPL = [SP, "_", "{", SP, SP, SP, "}"]
def NEW_TAG(x, y): return box(x, y, 36, 16, "<b>new</b>", fill=P["acc"], line=None, r=8, size=12.5, color="FFFFFF", name="new tag")

def legend(x, y, items=("impl", "space", "char")):
    """Swatch legend in one row; returns the x where it ends."""
    spec = dict(impl=(P["acc"], P["acc_line"], "implicit character ^ _ { }", 170),
                space=(P["space"], "B9BEC6", SP + " = <space> token".replace("<space>", "space"), 120),
                char=(P["other"], P["ink"], "other character", 100),
                std=(P["std"], P["std_line"], "standard module", 104),
                new=(P["acc_fill"], P["acc_line"], "new in ICAL", 80))
    for k in items:
        f, l, t, w = spec[k]
        box(x, y + 3, 14, 14, fill=f, line=l, lw=1.4 if k == "new" else 1, r=3, name=f"legend {k} swatch")
        T(x + 19, y, w, 20, t, align="l", size=T_SM); x += 19 + w + 12
    return x

# ======================================================================================
if VARIANT == "A":
    H = 330
    box(6, 6, W - 12, H - 12, fill=P["panel"], line=P["panel_line"], lw=1.0, r=12, name="panel frame")
    T(22, 16, 680, 24, "<b>ICAL</b>   also predict the implicit characters, then fuse them in to correct the LaTeX", size=T_HEAD, align="l")
    Y, BH = 92, 64                                   # the spine
    add("img", x=18, y=Y + 11, w=72, h=42, path=str(IMG), line=None, lw=0, name="input image")
    T(6, Y + 56, 96, 18, "input", size=T_SM, color=P["muted"])
    enc = block(108, Y, 82, BH, "DenseNet\nEncoder", size=T_TXT)
    dec = block(222, Y, 126, BH, "Transformer\nDecoder with ARM", size=T_TXT)
    T(290, Y - 20, 58, 18, "×3", size=T_SM, color=P["muted"], align="r")
    fus = block(398, Y, 80, BH, "<b>Fusion\nModule</b>", new=True, size=T_TXT)
    NEW_TAG(450, Y - 9)
    iccm = block(222, 208, 126, 58, "<b>ICCM</b>\nself-attention + FFN", new=True, size=T_TXT)
    NEW_TAG(214, 199)
    flow([(92, Y + BH / 2), (108, Y + BH / 2)])
    flow([(190, Y + BH / 2), (222, Y + BH / 2)])
    flow([(348, Y + BH / 2), (398, Y + BH / 2)])
    T(348, Y + 8, 50, 18, E, size=T_SM)
    flow([(285, Y + BH), (285, 208)])                # E_feature down into the ICCM
    T(290, Y + BH + 10, 60, 18, E, size=T_SM, align="l")
    flow([(348, 237), (496, 237)])                   # ICCM predicts the implicit sequence
    flow([(438, 237), (438, Y + BH)])                # I_feature up into the fusion
    T(442, 186, 50, 18, I, size=T_SM, align="l")
    CX = 500
    T(CX, Y - 28, 210, 18, "<b>prediction</b>   " + L("Fusion"), size=T_SM, align="l")
    chips(CX, Y + 20, PRED, name="prediction")
    flow([(478, Y + BH / 2), (CX - 3, Y + BH / 2)])
    T(CX, 200, 210, 18, "<b>implicit characters</b>   " + L("Implicit"), size=T_SM, align="l")
    chips(CX, 225, IMPL, name="implicit")
    flow([(250, Y), (250, Y - 24)], dash=True, name="training only")   # initial loss on the decoder output
    T(255, Y - 34, 80, 18, L("Initial"), size=T_SM, align="l")
    T(22, 280, 330, 20, "ℒ = " + L("Initial") + " + " + L("Implicit") + " + " + L("Fusion") + "   (Eq. 11)", size=T_SM, align="l")
    T(22, 300, 200, 20, "dashed: training only", size=T_SM, align="l", color=P["muted"])
    legend(330, 290, ("impl", "space"))

# ======================================================================================
if VARIANT == "B":
    H = 392
    box(6, 6, W - 12, 200, fill=P["panel"], line=P["panel_line"], lw=1.0, r=12, name="panel a frame")
    T(22, 14, 680, 24, "<b>(a)</b>  ICAL adds two modules to the encoder–decoder", size=T_HEAD, align="l")
    Y, BH = 58, 60
    add("img", x=20, y=Y + 6, w=82, h=48, path=str(IMG), line=None, lw=0, name="input image")
    enc = block(124, Y, 100, BH, "DenseNet\nEncoder")
    dec = block(254, Y, 140, BH, "Transformer\nDecoder with ARM")
    fus = block(500, Y, 100, BH, "<b>Fusion\nModule</b>", new=True)
    out = box(626, Y + 14, 78, 32, "LaTeX", fill="FFFFFF", line=P["ink"], lw=1.0, r=6, size=T_TXT, color=P["ink"], name="output")
    iccm = block(370, 136, 130, 50, "<b>ICCM</b>", new=True)
    flow([(104, Y + BH / 2), (124, Y + BH / 2)]); flow([(224, Y + BH / 2), (254, Y + BH / 2)])
    flow([(394, Y + BH / 2), (500, Y + BH / 2)]); flow([(600, Y + BH / 2), (626, Y + BH / 2)])
    T(404, Y + 6, 90, 18, E, size=T_SM)
    flow([(324, Y + BH), (324, 161), (370, 161)])
    T(270, 128, 50, 18, E, size=T_SM, align="r")
    flow([(500, 161), (550, 161), (550, Y + BH)])
    T(556, 132, 70, 18, I, size=T_SM, align="l")
    legend(22, 176, ("std", "new"))
    box(6, 216, W - 12, H - 222, fill="FFFFFF", line=P["panel_line"], lw=1.0, r=12, name="panel b frame")
    T(22, 224, 680, 24, "<b>(b)</b>  the ICCM learns only the implicit characters", size=T_HEAD, align="l")
    T(22, 268, 150, 20, "target LaTeX", size=T_TXT, align="l")
    chips(170, 264, PRED, cw=32, ch=28, gap=6, name="target")
    T(22, 316, 150, 20, "implicit sequence", size=T_TXT, align="l")
    chips(170, 312, IMPL, cw=32, ch=28, gap=6, name="implicit target")
    for i in range(7):
        x = 170 + i * 38 + 16
        flow([(x, 293), (x, 311)], color="9AA3AD", name="token map")
    T(450, 258, 256, 84, "keep ^ _ { }, replace every other\ncharacter by " + SP + " (Sec. 3.3); trained\nwith a weighted cross-entropy\n" + L("Implicit") + ": rare tokens weigh more", size=T_SM, align="l")
    legend(170, 356, ("impl", "space"))

# ======================================================================================
if VARIANT == "C":
    H = 340
    cols = [(8, 150, "1  Encode", False), (166, 172, "2  Decode", False), (346, 366, "3  Correct", True)]
    for x, w, t, new in cols:
        box(x, 8, w, 276, fill=P["cream"] if new else P["panel"], line=P["acc_line"] if new else P["panel_line"],
            lw=1.6 if new else 1.0, r=12, name=f"column {t}")
        T(x + 12, 16, w - 24, 22, f"<b>{t}</b>", size=T_HEAD, align="l", color=P["acc_text"] if new else P["ink"])
    NEW_TAG(664, 19)
    add("img", x=33, y=56, w=100, h=59, path=str(IMG), line=None, lw=0, name="input image")
    T(18, 118, 130, 18, "handwritten input", size=T_SM, color=P["muted"])
    enc = block(24, 166, 118, 58, "DenseNet\nEncoder")
    flow([(83, 138), (83, 166)])
    T(16, 230, 134, 20, V + "  (1/16 size)", size=T_SM)
    dec = block(180, 80, 144, 144, "<b>Transformer\nDecoder with ARM</b>\n\nself-attention\ncoverage attention\nFFN", size=T_TXT)
    T(180, 230, 144, 20, "×3 layers  →  " + E, size=T_SM)
    flow([(252, 80), (252, 58)], dash=True, name="training only")
    T(258, 48, 70, 18, L("Initial"), size=T_SM, align="l")
    flow([(142, 195), (180, 195)])
    iccm = block(362, 60, 122, 58, "<b>ICCM</b>\nself-attn + FFN", new=True, size=T_TXT)
    fus = block(362, 180, 122, 58, "<b>Fusion\nModule</b>", new=True, size=T_TXT)
    flow([(324, 152), (342, 152), (342, 89), (362, 89)])
    flow([(342, 152), (342, 209), (362, 209)])
    flow([(423, 118), (423, 180)])
    T(428, 140, 50, 18, I, size=T_SM, align="l")
    T(500, 42, 200, 18, "implicit characters  " + L("Implicit"), size=T_SM, align="l")
    chips(500, 77, IMPL, name="implicit")
    flow([(484, 89), (498, 89)])
    T(500, 162, 200, 18, "<b>prediction</b>  " + L("Fusion"), size=T_SM, align="l")
    chips(500, 197, PRED, name="prediction")
    flow([(484, 209), (498, 209)])
    T(362, 248, 340, 20, FF + " = " + FATT + " ⊙ " + E + " + (1 − " + FATT + ") ⊙ " + I + "   (Eq. 10)", size=T_SM, align="l")
    T(14, 306, 330, 20, "dashed: training only", size=T_SM, align="l", color=P["muted"])
    T(14, 288, 330, 20, "ℒ = " + L("Initial") + " + " + L("Implicit") + " + " + L("Fusion") + "   (Eq. 11)", size=T_SM, align="l")
    legend(346, 296, ("impl", "space"))

if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "build"); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("1", f"ICAL architecture, variant {VARIANT}", kit.FONT, W, H, list(kit.scene))]
    to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
