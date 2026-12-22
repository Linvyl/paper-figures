"""Dataset / study-flow demo: the data of "Imaging-Based Mortality Prediction in Patients with Systemic Sclerosis"
(Peltekian et al., MICCAI 2025, arXiv:2509.23530, CC BY 4.0), drawn with the paper-figures skill.
Every count and step comes from the paper (see notation_table.md); the CT crops are the paper's own Fig. 1 images.
Three variants:  A  vertical flow (CONSORT-style spine)   B  story bands (patient strip, flow, labels, split)
                 C  compact two columns (headline number, labels, split)
Usage: python ssc_data.py A OUT_DIR      (then lint at --width-in 4.8 --venue miccai)"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "skills/paper-figures/scripts"))
import figkit as kit
from figkit import *

IMG = HERE / "images"
W = 720
N_TOTAL = 2125                                     # Sec. 3.1 and abstract
HORIZONS = [("1 year", 181, "8.5%"), ("3 years", 326, "15.3%"), ("5 years", 428, "20.1%")]   # Sec. 3.3
P3 = [("baseline", "p3_y0.png"), ("year 1", "p3_y1.png"), ("year 2", "p3_y2.png"), ("year 3", "p3_y3.png")]  # Fig. 1, P3
T_BIG, T_HEAD, T_LAB, T_TXT, T_SM = 30, 16, 14.5, 13.5, 13     # at 4.8 in (x0.48): 14.4, 7.7, 7.0, 6.5, 6.2 pt

PAL = {  # Color Hunt palettes (colorhunt.co/palette/<code>); roles assigned by hand
    "A": dict(code="f5f5f5f0545430475e121212", ink="121212", muted="5E6670", struct="30475E", struct_soft="E3E8EE",
              accent="E04848", accent_soft="FBE3E3", rest="DCE1E7", panel="F5F5F5", line="B9C3CE",
              train="DCE1E7", val="8FA3B8", test="30475E"),
    "B": dict(code="eee2deea906cb313122b2a4c", ink="2B2A4C", muted="6B6A80", struct="2B2A4C", struct_soft="EEE2DE",
              accent="B31312", accent_soft="F6DCD8", rest="EEE2DE", panel="F8F2EF", line="D9C6BF",
              train="EEE2DE", val="EA906C", test="2B2A4C"),
    "C": dict(code="753422b05b3bd79771ffebc9", ink="3A2418", muted="7A6355", struct="753422", struct_soft="FFEBC9",
              accent="B05B3B", accent_soft="FBE0CF", rest="F3E4D3", panel="FFF7EA", line="E0C9AE",
              train="FFEBC9", val="D79771", test="753422"),
}

def T(x, y, w, h, t, size=T_TXT, color=None, align="l", name=None):
    return text(x, y, w, h, t, size=size, color=color or C["ink"], align=align, name=name)

def picture(x, y, w, h, f, frame=None, name="CT"):
    return add("img", x=x, y=y, w=w, h=h, path=str(IMG / f), line=frame, lw=2.4 if frame else 0, name=name)

def flow(pts, head=True):
    arrow(pts, color=C["muted"], lw=1.8, head=head, name="flow")

def stacked(x, y, w, h, parts, name):
    """parts: [(fraction, fill)], drawn left to right."""
    cx = x
    for i, (f, fill) in enumerate(parts):
        ww = w * f if i < len(parts) - 1 else x + w - cx
        box(cx, y, ww, h, fill=fill, line=None, name=f"{name} {i}"); cx += ww

def horizon_bars(x, y, label_w, bar_w, gap=26, h=16):
    for i, (lab, n, pct) in enumerate(HORIZONS):
        yy = y + i * gap
        T(x, yy - 3, label_w, 20, f"<b>{lab}</b>", size=T_LAB)
        stacked(x + label_w, yy, bar_w, h, [(n / N_TOTAL, C["accent"]), (1, C["rest"])], f"bar {lab}")
        T(x + label_w + bar_w + 10, yy - 3, 110, 20, f"<b>{n}</b>  ({pct})", size=T_LAB, color=C["accent"])

def legend(x, y, items, size=T_SM):
    for _i, (fill, t, w) in enumerate(items):
        box(x, y + 4, 12, 12, fill=fill, line=C["line"] if fill in (C["rest"], C["train"]) else None, lw=0.8, name=t + " key")
        T(x + 17, y, w, 20, t, size=size, color=C["muted"]); x += w + 30

def fold_grid(x, y, cell=24, ch=12, gap=5, label=True):
    """GroupKFold as the paper describes it (Sec. 2.3): each fold holds out a different 20% of patients,
    half for validation and half for test. Which tenth of the patients goes where is schematic."""
    for k in range(5):
        yy = y + k * (ch + gap)
        if label: T(x, yy - 4, 52, 18, f"fold {k + 1}", size=T_SM, color=C["muted"])
        for j in range(10):
            fill = C["val"] if j == 2 * k else C["test"] if j == 2 * k + 1 else C["train"]
            box(x + 56 + j * cell, yy, cell - 3, ch, fill=fill, line=C["line"] if fill == C["train"] else None, lw=0.6, name=f"f{k}c{j}")
    return x + 56 + 10 * cell

# ------------------------------------------------------------------ variant A
def draw_A():
    sx, sw = 30, 300; cx = sx + sw / 2
    s1 = box(sx, 10, sw, 58, "<b>Northwestern Scleroderma Registry</b>\nchest CT scans, 2001–2023", fill=C["struct_soft"],
             line=C["line"], lw=1.0, r=8, size=T_TXT, color=C["ink"])
    box(400, 82, 300, 58, "<b>Excluded</b>  low-resolution scans,\ninsufficient slices  (n not reported)", fill="FFFFFF",
             line=C["line"], lw=1.0, r=8, size=T_SM, color=C["ink"], dash=True)
    s2 = box(sx, 160, sw, 72, f"<b>{N_TOTAL:,} CT scans analysed</b>\n1 mm isotropic · lung mask (LungMask R231)", fill=C["struct"],
             line=None, r=8, size=T_TXT, color="FFFFFF", name="analysed")
    flow([mid(s1, "b"), mid(s2, "t")]); flow([(cx, 111), (400, 111)])
    # one patient from the registry, at the right of the analysed box
    T(400, 154, 300, 18, "<b>one patient</b>, rapidly worsening ILD (paper, Fig. 1)", size=T_SM, color=C["muted"])
    for i, (lab, f) in enumerate(P3):
        x = 400 + i * 76
        picture(x, 176, 70, 55, f, frame=C["accent"] if i == 3 else None, name=f"P3 {lab}")
        T(x - 6, 233, 82, 18, lab, size=T_SM, color=C["accent"] if i == 3 else C["muted"], align="c")
    # labels
    LY = 278
    flow([mid(s2, "b"), (cx, LY)])
    box(10, LY, W - 20, 150, fill=C["panel"], line=C["line"], lw=1.0, r=10, name="labels frame")
    T(28, LY + 10, 660, 20, "<b>Label per scan</b>   death or lung transplant within 1, 3 or 5 years, confirmed by physicians",
      size=T_TXT)
    horizon_bars(28, LY + 44, 74, 440)
    legend(102, LY + 120, [(C["accent"], "died or transplanted in the window", 220), (C["rest"], f"other scans, of {N_TOTAL:,}", 150)])
    # split
    SY = 448
    box(10, SY, W - 20, 156, fill="FFFFFF", line=C["line"], lw=1.0, r=10, name="split frame")
    T(28, SY + 10, 500, 20, "<b>Split by patient</b>   no patient in both training and test", size=T_TXT)
    T(28, SY + 38, 360, 18, "deep learning: 5-fold GroupKFold, 80 / 10 / 10 % per fold", size=T_SM, color=C["muted"])
    gx = fold_grid(28, SY + 66)
    legend(gx + 20, SY + 64, [(C["train"], "train", 50)]); legend(gx + 20, SY + 84, [(C["val"], "validation", 80)])
    legend(gx + 20, SY + 104, [(C["test"], "test", 50)])
    rx = 520
    T(rx, SY + 38, 180, 18, "radiomics: one split", size=T_SM, color=C["muted"])
    stacked(rx, SY + 66, 172, 16, [(0.64, C["train"]), (0.16, C["val"]), (1, C["test"])], "radiomics split")
    box(rx, SY + 66, 172, 16, fill=None, line=C["line"], lw=0.6, name="radiomics outline")
    T(rx - 6, SY + 86, 186, 18, "64 / 16 / 20 %", size=T_SM, color=C["muted"], align="c")
    return 614

# ------------------------------------------------------------------ variant B
def draw_B():
    T(10, 6, 700, 22, "<b>Study data</b>   Northwestern Scleroderma Registry, chest CT, 2001–2023", size=T_HEAD)
    # band 1: one patient over time
    PY = 38
    box(10, PY, W - 20, 160, fill=C["panel"], line=None, r=10, name="patient band")
    T(26, PY + 16, 150, 40, "<b>One registry patient</b>\n(paper, Fig. 1, P3)", size=T_TXT)
    T(26, PY + 66, 150, 60, "pre-existing ILD\nthat rapidly worsened:\nfibrosis, honeycombing", size=T_SM, color=C["muted"])
    for i, (lab, f) in enumerate(P3):
        x = 190 + i * 130
        picture(x, PY + 14, 122, 96, f, frame=C["accent"] if i == 3 else None, name=f"P3 {lab}")
        T(x, PY + 114, 122, 20, f"<b>{lab}</b>" if i == 3 else lab, size=T_LAB, color=C["accent"] if i == 3 else C["muted"], align="c")
    flow([(190, PY + 144), (700, PY + 144)])
    # band 2: from registry to the analysed set
    FY = 214
    b1 = box(10, FY, 196, 66, "<b>Registry CT scans</b>\nDICOM, 2001–2023", fill="FFFFFF", line=C["line"], lw=1.0, r=8,
             size=T_TXT, color=C["ink"])
    b2 = box(240, FY, 210, 66, "<b>Quality check</b>\nexcluded: low resolution,\ntoo few slices (n not reported)",
             fill="FFFFFF", line=C["line"], lw=1.0, r=8, size=T_SM, color=C["ink"], dash=True)
    b3 = box(484, FY, 226, 66, f"<b>{N_TOTAL:,} CT scans analysed</b>\n1 mm isotropic, lung mask", fill=C["struct"], line=None,
             r=8, size=T_LAB, color="FFFFFF", name="analysed")
    flow([mid(b1, "r"), mid(b2, "l")]); flow([mid(b2, "r"), mid(b3, "l")])
    # band 3: labels
    LY = 298
    box(10, LY, W - 20, 168, fill="FFFFFF", line=C["line"], lw=1.0, r=10, name="labels frame")
    T(26, LY + 12, 670, 40, "<b>Label per scan</b>   death or lung transplant within the window after the scan,\n"
      "confirmed by expert physicians", size=T_TXT)
    horizon_bars(26, LY + 62, 76, 450)
    legend(102, LY + 136, [(C["accent"], "died or transplanted in the window", 220), (C["rest"], f"other scans, of {N_TOTAL:,}", 150)])
    # band 4: split
    SY = 482
    box(10, SY, W - 20, 128, fill=C["panel"], line=None, r=10, name="split band")
    T(26, SY + 10, 680, 20, "<b>Split by patient</b>   no patient appears in both training and test", size=T_TXT)
    gx = fold_grid(26, SY + 40)
    T(gx + 18, SY + 38, 180, 18, "<b>deep learning</b>", size=T_SM)
    T(gx + 18, SY + 56, 190, 36, "5-fold GroupKFold\n80 / 10 / 10 % per fold", size=T_SM, color=C["muted"])
    legend(gx + 18, SY + 98, [(C["train"], "train", 40), (C["val"], "val.", 34), (C["test"], "test", 36)])
    rx = 560
    T(rx, SY + 38, 150, 18, "<b>radiomics</b>", size=T_SM)
    stacked(rx, SY + 62, 140, 16, [(0.64, C["train"]), (0.16, C["val"]), (1, C["test"])], "radiomics split")
    box(rx, SY + 62, 140, 16, fill=None, line=C["line"], lw=0.6, name="radiomics outline")
    T(rx - 10, SY + 82, 160, 18, "64 / 16 / 20 %", size=T_SM, color=C["muted"], align="c")
    return 618

# ------------------------------------------------------------------ variant C
def draw_C():
    # left: headline number and two patients
    box(10, 10, 300, 392, fill=C["panel"], line=None, r=12, name="left card")
    T(30, 22, 260, 40, f"<b>{N_TOTAL:,}</b>", size=T_BIG, color=C["struct"])
    T(30, 62, 260, 40, "<b>chest CT scans analysed</b>\nNorthwestern Scleroderma Registry", size=T_TXT)
    T(30, 102, 260, 20, "2001–2023 · 1 mm isotropic · lung mask", size=T_SM, color=C["muted"])
    for i, (f, lab, col) in enumerate((("p1_a.png", "P1  stayed ILD-negative", C["muted"]),
                                       ("p3_y3.png", "P3  ILD worsened, year 3", C["accent"]))):
        y = 140 + i * 128
        picture(30, y, 128, 100, f, frame=C["accent"] if i else None, name=lab)
        T(168, y + 30, 130, 40, lab.replace("  ", "\n"), size=T_SM, color=col)
    T(30, 378, 270, 18, "CT crops: paper, Fig. 1", size=T_SM, color=C["muted"])
    # right top: labels as three columns
    RX = 330
    box(RX, 10, 380, 218, fill="FFFFFF", line=C["line"], lw=1.0, r=12, name="labels card")
    T(RX + 18, 20, 350, 40, "<b>Label per scan</b>\ndeath or lung transplant within the window", size=T_TXT)
    base, top = 196, 76
    for i, (lab, n, pct) in enumerate(HORIZONS):
        x = RX + 30 + i * 118
        hh = (base - top) * n / HORIZONS[-1][1]
        box(x + 22, base - hh, 48, hh, fill=C["accent"], line=None, name=f"col {lab}")
        T(x - 4, base - hh - 22, 100, 20, f"<b>{n}</b>", size=T_LAB, color=C["accent"], align="c")
        T(x - 4, base + 4, 100, 18, f"{lab} · {pct}", size=T_SM, color=C["muted"], align="c")
    polyline([(RX + 30, base), (RX + 360, base)], color=C["line"], lw=1.0, name="baseline")
    # right bottom: split
    box(RX, 242, 380, 160, fill="FFFFFF", line=C["line"], lw=1.0, r=12, name="split card")
    T(RX + 18, 252, 350, 20, "<b>Split by patient</b>  (5-fold GroupKFold)", size=T_TXT)
    fold_grid(RX + 18, 284, cell=22)
    legend(RX + 18, 372, [(C["train"], "train 80%", 70), (C["val"], "val. 10%", 64), (C["test"], "test 10%", 64)])
    return 412

def draw(v):
    global C
    C = PAL[v]; kit.scene.clear(); kit.FONT = "Arial"; kit.LABEL = False
    return {"A": draw_A, "B": draw_B, "C": draw_C}[v]()

def export(v, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    H = draw(v); kit.SW, kit.SH = W + 20, H + 20
    F = [("1", f"SSc study data, variant {v}", kit.FONT, W, H, list(kit.scene))]
    kit.to_pptx(out / "figure.pptx", F); kit.to_drawio(out / "figure.drawio", F)

if __name__ == "__main__":
    export(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else f"out_{sys.argv[1]}")
