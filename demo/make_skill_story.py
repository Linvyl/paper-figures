"""Demo figure: how the paper-figures skill was made and refined, drawn with the skill's own toolkit.
Every number comes from data/figure_library*/labels.csv, docs/ROADMAP.vi.md or the fixes listed in it (see notation_table.md).
Style follows what the style library kept most: titled columns under chevron stage banners (flow.chevron, comp.columns),
one hue from light to dark for the ordered stages, greys plus one accent on the two results (neutral.accent).
Usage: python make_skill_story.py OUT_DIR    then: python ../paper-figures/scripts/build.py make_skill_story.py OUT_DIR --width-in 7.2 --venue nature"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "paper-figures" / "scripts"))
import figkit as kit
from figkit import *
import themes

th = themes.custom("crest-print", font="Arial", accent="E07A1F", accent_fill="FBE3CF", block_line="AEB6BD", dash_frames=False)
kit.scene.clear(); kit.FONT = "Arial"; kit.LABEL = False
INK, MUTED, PANEL = "1A1A1A", "5F6B73", "F2F4F5"
STAGE = ["B9D9E2", "7FB5C7", "3F8DA6", "1D6B89"]          # one hue, light to dark: the stages are ordered
S = 12.5                                                  # 12.5 pt on a 1000 pt canvas = 6.5 pt at 7.2 in (Nature: 5-7 pt)

W, H = 1000, 502
CW, GAP, X0 = 226, 22, 13
cols = [X0 + i * (CW + GAP) for i in range(4)]

def chevron(x, y, w, h, fill, first=False, notch=14):
    pts = [(x, y), (x + w - notch, y), (x + w, y + h / 2), (x + w - notch, y + h), (x, y + h)] + ([] if first else [(x + notch, y + h / 2)])
    return add("poly", pts=pts, fill=fill, line=None, lw=0, name="stage banner frame")

def block(x, y, t, w=CW - 20, h=76, accent=False):
    return box(x, y, w, h, t, fill=th.accent_fill if accent else "FFFFFF", line=th.accent if accent else th.block_line,
               lw=1.6 if accent else 1.0, r=6, size=S, color=INK)

def down(a, b):
    return arrow([mid(a, "b"), mid(b, "t")], src=a, dst=b, color="4D4D4D", lw=1.3, name="data flow")

stages = [("a", "Collect"), ("b", "Review"), ("c", "Classify"), ("d", "Teach the skill")]
content = [
    ["Europe PMC search:\nmedical AI, open access, CC BY",
     "Figure files and article XML\nfrom PMC open access (AWS)",
     "1,773 figures from 419 papers\nNature Portfolio 1,270 · IEEE 503"],
    ["Contact sheets,\n8 figures per sheet",
     "AI reviewers: quality 1–5,\nkeep or drop, with reasons",
     "Kept 228 (13%)\nNature Portfolio 185 · IEEE 43"],
    ["Four trees: type, design,\nlayout, colour (group.subgroup)",
     "Charts only: 44 chart kinds,\n21 style features",
     "Keep rate for every code,\nper journal tier"],
    ["Rules with counts: colour,\nlayout, chart defaults",
     "Style cards and a lookup tool\nfor users with no reference",
     "paper-figures.skill\n(Claude app, web and Code)"],
]
ACCENT = {(1, 2), (3, 2)}
last = []
for i, ((tag, name), x) in enumerate(zip(stages, cols)):
    box(x, 50, CW, 318, fill=PANEL, line=None, r=8, name="column frame")
    chevron(x, 8, CW + (0 if i == 3 else 14), 34, STAGE[i], first=(i == 0))
    text(x + (12 if i == 0 else 22), 8, CW - 30, 34, f"<b>{tag}</b>  <b>{name}</b>", size=13.5, color=themes.text_on(STAGE[i], th))
    bl = [block(x + 10, y, t, accent=(i, j) in ACCENT) for j, (y, t) in enumerate(zip((66, 170, 274), content[i]))]
    for p, q in zip(bl, bl[1:]): down(p, q)
    last.append(bl)

# e: the refine loop under the columns
box(X0, 384, 4 * CW + 3 * GAP, 114, fill=PANEL, line=None, r=8, name="refine frame")
text(X0 + 12, 390, 760, 26, "<b>e</b>  <b>Refine</b>: check the skill against its own code, the Nature and IEEE guides, and the data", size=13.5, color=INK)
fixes = [("IEEE text 8–10 pt", "9–10 pt, per IEEE's guide"),
         ("lint sized Arial as Times", "each label's own font"),
         ("JTEHM filed as Transactions", "Transactions keep rate 23%"),
         ("~20 questions first", "≤ 2 rounds, 3–5 options")]
cards = [box(x + 10, 424, CW - 20, 62, f"<b>Found:</b> {f}\n<b>Fixed:</b> {g}", fill="FFFFFF", line=th.block_line, lw=1.0, r=6,
             size=S - 1, color=INK) for x, (f, g) in zip(cols, fixes)]
sk = last[3][2]
x_dn, x_up = mid(sk, "b")[0] - 30, mid(sk, "b")[0] + 30
arrow([(x_dn, sk["y"] + sk["h"]), (x_dn, 384)], color="4D4D4D", lw=1.3, dash=True, name="check")
arrow([(x_up, 384), (x_up, sk["y"] + sk["h"])], color=th.accent, lw=1.6, name="fix")
text(x_dn - 64, 360, 56, 16, "check", size=S - 1, color=MUTED, align="r")
text(x_up + 8, 360, 40, 16, "fix", size=S - 1, color=MUTED, align="l")

kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)
if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("1", "How the paper-figures skill was made", kit.FONT, W, H, list(kit.scene))]
    to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
