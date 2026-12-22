"""Teaser (Figure 1) for "Segmenting France Across Four Centuries" (Lopez-Rauhut, Zhou, Aubry, Landrieu; ICDAR 2025;
arXiv:2505.24824; CC BY 4.0), in three layouts of our own. Not the authors' figure; their images, numbers and names.

The one sentence: aligned maps of all of metropolitan France from four centuries, each segmented into the same four
classes.

  A  timeline   four split tiles in a row on a time arrow, legend and counts below        (earth palette)
  B  hero map   the whole-France mosaic beside a 2 x 2 grid of split tiles               (paper's map tones)
  C  numbers    a 2 x 2 grid of split tiles beside three headline counts                  (cool palette)

A split tile is one tile of Fig. 1: its map (top-left) and the paper's segmentation of it (bottom-right), joined on the diagonal
by prep_images.py. Sources of every name and number: notation_table.md.
Usage: python teaser.py OUT_DIR A|B|C"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "skills/paper-figures/scripts"))
import figkit as kit
from figkit import add, arrow, box, text

IMG = HERE / "images"
W = 720                                   # canvas units; 4.8 in wide, so 1 unit = 0.48 pt
H1, H2, LAB, TXT, SM = 22, 18, 16, 14.5, 13.5     # 10.6, 8.6, 7.7, 7.0, 6.5 pt

# the paper's class colours, sampled from the segmentations of Fig. 1 (roads approximate: thin lines)
CLASSES = [("forest", "A1EC53"), ("hydrography", "2AC6EF"), ("roads", "E07B39"), ("buildings", "ED0127")]
# Table 1 (p. 5): collection, period
ERAS = [("18th", "Cassini", "1750–1815"), ("19th", "État-Major", "1820–1866"),
        ("20th", "SCAN50", "1889–1922"), ("21st", "Modern maps", "2019")]

PAL = {
    "A": dict(ink="1B1A17", muted="6B6255", accent="A35709", panel="F7F0E3", line="D9C9AA", pill="FFFFFF",
              source="Color Hunt f0e3caff8303a357091b1a17 (earth)"),
    "B": dict(ink="2B2620", muted="6E6658", accent="8A5A2B", panel="F4EFE6", line="D8CDB8", pill="FFFFFF",
              source="tones of the État-Major map itself"),
    "C": dict(ink="27374D", muted="526D82", accent="27374D", panel="EEF2F6", line="C5D1DC", pill="FFFFFF",
              source="Color Hunt 27374d526d829db2bfdde6ed (cool)"),
}

def tile(x, y, s, era, pill=True, c=None):
    e = next(t for t in ERAS if t[0] == era)
    add("img", x=x, y=y, w=s, h=s, path=str(IMG / f"split_{era}.jpg"), line=c["line"], lw=0.8, name=f"tile {era}")
    if pill:
        pw = 64 + 7.2 * len(e[1])
        box(x + 6, y + 6, pw, 22, f"<b>{era} c.</b>  {e[1]}", fill=c["pill"], line=None, r=11, size=SM, color=c["ink"],
            name=f"era {era}")

def legend(x, y, c, step):
    xs = step if isinstance(step, list) else [i * step for i in range(4)]
    ws = [b - a for a, b in zip(xs, xs[1:])] + [84]
    for dx, w, (t, col) in zip(xs, ws, CLASSES):
        if t == "roads":                                   # roads are lines on the maps: a line swatch, so it differs in greyscale
            box(x + dx, y + 9, 15, 4, fill=col, line=None, name=f"{t} swatch")
        else:
            box(x + dx, y + 4, 14, 14, fill=col, line=None, r=3, name=f"{t} swatch")
        text(x + dx + 20, y, w - 24, 22, t, size=TXT, color=c["ink"], valign="m")

# ---------------------------------------------------------------- A: timeline
def layout_A(c):
    text(14, 4, 690, 28, "<b>Four centuries of France, one segmentation task</b>", size=H1, color=c["ink"])
    text(14, 34, 690, 20, "the same place in four aligned maps (top-left of each tile) and its segmentation (bottom-right)",
         size=TXT, color=c["muted"])
    S, G, X0, Y = 156, 22, 15, 66
    xs = [X0 + i * (S + G) for i in range(4)]
    for x, (era, _, _) in zip(xs, ERAS):
        tile(x, Y, S, era, pill=False, c=c)
    arrow([(X0, Y + S + 16), (W - 12, Y + S + 16)], color=c["accent"], lw=1.6, name="time arrow")
    for x, (era, coll, yrs) in zip(xs, ERAS):
        text(x, Y + S + 26, S, 22, f"<b>{era} century</b>", size=H2, color=c["ink"], align="c")
        text(x, Y + S + 48, S, 20, f"{coll} · {yrs}", size=TXT, color=c["muted"], align="c")
    BY = Y + S + 82
    box(8, BY, W - 16, 46, fill=c["panel"], line=None, r=10, name="legend frame")
    legend(24, BY + 12, c, step=[0, 86, 214, 302])
    text(420, BY + 4, 282, 38, "<b>548,305 km²</b> mapped in every period\n<b>22,878 km²</b> labelled by hand",
         size=SM, color=c["ink"], align="r")
    return BY + 54

# ---------------------------------------------------------------- B: hero map
def layout_B(c):
    box(8, 8, 304, 440, fill=c["panel"], line=None, r=12, name="hero frame")
    text(22, 18, 280, 26, "<b>All of metropolitan France</b>", size=H2, color=c["ink"])
    text(22, 44, 280, 20, "548,305 km², every period aligned", size=TXT, color=c["muted"])
    add("img", x=22, y=82, w=278, h=270, path=str(IMG / "france_etat_major.png"), line=None, lw=0, name="France mosaic")
    text(22, 364, 280, 20, "État-Major mosaic (19th c.)", size=SM, color=c["muted"], align="c")
    text(22, 398, 280, 34, "<b>22,878 km²</b> of the 18th- and\n19th-century maps labelled by hand", size=SM,
         color=c["ink"], align="c")
    text(324, 10, 390, 26, "<b>One tile, four centuries</b>", size=H2, color=c["ink"])
    text(324, 36, 390, 20, "map top-left, its four-class segmentation bottom-right", size=TXT, color=c["muted"])
    S, G = 176, 12
    for i, era in enumerate(("18th", "19th", "20th", "21st")):
        tile(330 + (i % 2) * (S + G), 66 + (i // 2) * (S + G), S, era, c=c)
    legend(330, 432, c, step=[0, 80, 204, 282])
    return 458

# ---------------------------------------------------------------- C: numbers
def layout_C(c):
    S, G = 176, 10
    for i, era in enumerate(("18th", "19th", "20th", "21st")):
        tile(8 + (i % 2) * (S + G), 8 + (i // 2) * (S + G), S, era, c=c)
    X = 392
    text(X, 6, 320, 56, "<b>Segmenting France</b>\n<b>across four centuries</b>", size=H1, color=c["ink"])
    text(X, 66, 320, 38, "map top-left, segmentation bottom-right:\nthe same tile in four aligned maps", size=TXT,
         color=c["muted"])
    stats = [("548,305 km²", "metropolitan France, in every period"),
             ("4 collections", "Cassini, État-Major, SCAN50, modern"),
             ("22,878 km²", "of historical maps labelled by hand")]
    for k, (big, small) in enumerate(stats):
        y = 120 + k * 62
        box(X, y, 4, 50, fill=c["accent"], line=None, name=f"stat {k} bar")
        text(X + 14, y - 2, 300, 30, f"<b>{big}</b>", size=H1, color=c["accent"])
        text(X + 14, y + 28, 300, 20, small, size=TXT, color=c["muted"])
    box(X, 312, 316, 50, fill=c["panel"], line=None, r=10, name="legend frame")
    for i, (t, col) in enumerate(CLASSES):
        xx, yy = X + 14 + (i % 2) * 150, 316 + (i // 2) * 21
        if t == "roads": box(xx, yy + 9, 14, 4, fill=col, line=None, name=f"{t} swatch")
        else: box(xx, yy + 4, 13, 13, fill=col, line=None, r=3, name=f"{t} swatch")
        text(xx + 19, yy, 128, 21, t, size=SM, color=c["ink"], valign="m")
    return 370

LAYOUTS = dict(A=layout_A, B=layout_B, C=layout_C)
NAMES = dict(A="Timeline: four split tiles on a time arrow", B="Hero map + 2 × 2 split tiles", C="2 × 2 split tiles + three counts")

def export(v, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    kit.scene.clear(); kit.FONT = "Arial"; kit.LABEL = False
    H = LAYOUTS[v](PAL[v])
    kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)
    kit.SW, kit.SH = W + 20, H + 20
    F = [("1", f"Teaser {v}", kit.FONT, W, H, list(kit.scene))]
    kit.to_pptx(out / "figure.pptx", F); kit.to_drawio(out / "figure.drawio", F)
    return H

if __name__ == "__main__":
    export(sys.argv[2], sys.argv[1])
