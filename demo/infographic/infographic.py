"""Infographic: how the paper-figures skill was made. Layout 1 (chevron spine, a chart under each stage), palette B.
Charts come from charts.py (run it first: python charts.py charts). Every number: notation_table.md.
Usage: python infographic.py OUT_DIR    or    python ../../skills/paper-figures/scripts/build.py infographic.py OUT_DIR --width-in 7.2 --venue nature"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skills/paper-figures/scripts"))
import figkit as kit
from figkit import *

kit.scene.clear(); kit.FONT = "Arial"; kit.LABEL = False
INK, MUTED, LINE = "1A1A1A", "4F5A62", "C9CFD4"
NAT, IEE, SAGE, SAND, PANEL = "E07A5F", "1F3A5F", "5E9E7E", "F2CC8F", "FAF4EA"
STAGE = ["A3ACB4", "7F8A94", "5F6B73", "3B444B"]            # light to dark: the stages are ordered
TXT = 12.5                                                  # 12.5 pt on the 1000 pt canvas = 6.5 pt at 7.2 in
W, H = 1000, 556
CW, GAP, X0 = 226, 22, 13
cols = [X0 + i * (CW + GAP) for i in range(4)]
CH = HERE / "charts"

def chevron(x, y, w, h, fill, first=False, notch=14):
    pts = [(x, y), (x + w - notch, y), (x + w, y + h / 2), (x + w - notch, y + h), (x, y + h)] + ([] if first else [(x + notch, y + h / 2)])
    return add("poly", pts=pts, fill=fill, line=None, lw=0, name="stage banner frame")

def white_on(c): return int(c[:2], 16) * .299 + int(c[2:4], 16) * .587 + int(c[4:], 16) * .114 < 150

stages = [("a", "Collect"), ("b", "Review"), ("c", "Classify"), ("d", "Teach the skill")]
head = [("1,773 figures", "419 papers · 2022–2026"),
        ("228 kept (13%)", "Nature Portfolio 185 · IEEE 43"),
        ("4 label trees", "28 figure types · 44 chart kinds"),
        ("paper-figures.skill", "rules, style cards, a lookup tool")]
how = ["Europe PMC: medical AI, CC BY;\nfigure files from PMC (AWS)",
       "8 figures per contact sheet;\nAI reviewers score 1–5",
       "type · design · layout · colour,\nplus chart kind and style",
       "keep rates become the\nskill's default rules"]
charts = ["a_years.png", "b_tiers.png", "c_colour.png", "d_features.png"]
take = ["Nature Portfolio 1,270 · IEEE 503",
        "IEEE Transactions: highest keep rate",
        "Few hues win; rainbow 0% kept",
        "Kept vs dropped, 542 result charts"]
FOCUS = {1, 3}                                              # the two results carry the sand fill

for i, ((tag, name), x) in enumerate(zip(stages, cols)):
    box(x, 50, CW, 356, fill=PANEL, line=None, r=8, name="column frame")
    chevron(x, 8, CW + (0 if i == 3 else 14), 34, STAGE[i], first=(i == 0))
    text(x + (12 if i == 0 else 22), 8, CW - 30, 34, f"<b>{tag}</b>  <b>{name}</b>", size=13.5, color="FFFFFF" if white_on(STAGE[i]) else INK)
    h1, h2 = head[i]
    box(x + 10, 60, CW - 20, 56, f"<b>{h1}</b>\n{h2}", fill=SAND if i in FOCUS else "FFFFFF", line=None if i in FOCUS else LINE,
        lw=1.0, r=6, size=13.5 if False else TXT, color=INK)
    text(x + 10, 122, CW - 20, 40, how[i], size=TXT - 1, color=MUTED, align="c")
    add("img", x=x + 10, y=168, w=206, h=200, path=str(CH / charts[i]), line=None, lw=0, name=f"chart {tag}")
    text(x + 10, 376, CW - 20, 22, f"<b>{take[i]}</b>", size=TXT - 1, color=INK, align="c")
    if i < 3:
        pass

# e: refine loop
box(X0, 416, 4 * CW + 3 * GAP, 106, fill=PANEL, line=None, r=8, name="refine frame")
text(X0 + 12, 420, 800, 24, "<b>e</b>  <b>Refine</b>: the skill checked against its own code, the Nature and IEEE guides, and the data", size=13.5, color=INK)
fixes = [("IEEE text 8–10 pt", "9–10 pt, per IEEE's guide"),
         ("lint sized Arial as Times", "each label's own font"),
         ("JTEHM filed as Transactions", "Transactions keep rate 23%"),
         ("13 questions up front", "≤ 2 rounds, 3–5 options")]
for x, (f, g) in zip(cols, fixes):
    box(x + 10, 450, CW - 20, 60, f"<b>Found:</b> {f}\n<b>Fixed:</b> {g}", fill="FFFFFF", line=LINE, lw=1.0, r=6, size=TXT - 1, color=INK)
xd = cols[3] + CW / 2
arrow([(xd - 26, 406), (xd - 26, 450)], color="4D4D4D", lw=1.2, dash=True, name="check")
arrow([(xd + 26, 450), (xd + 26, 406)], color=INK, lw=1.4, name="fix")
text(xd - 84, 424, 52, 18, "check", size=TXT - 1.5, color=MUTED, align="r")   # placed in the gap above the band, beside the arrows
text(xd + 34, 424, 40, 18, "fix", size=TXT - 1.5, color=MUTED, align="l")

# shared key
kx = X0 + 4
def key(x, fill, label, w=150):
    box(x, 532, 12, 12, fill=fill, line=None, name="key swatch"); text(x + 16, 528, w, 20, label, size=TXT - 1.5, color=INK)
key(kx, NAT, "Nature Portfolio (incl. Sci Rep)", 170)
key(kx + 196, IEE, "IEEE")
text(kx + 250, 528, 220, 20, "dark = kept, light = reviewed or dropped", size=TXT - 1.5, color=MUTED)
key(kx + 488, SAGE, "above the overall keep rate / kept charts", 230)
key(kx + 744, "B9C0C6", "below it / dropped charts", 200)

kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)
if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("1", "How the paper-figures skill was made", kit.FONT, W, H, list(kit.scene))]
    to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
