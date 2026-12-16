"""Method figure: how one paper-figures session runs. Layout 2 (overview row with a zoomed inset of the gate), palette A.
Companion to demo/infographic (same palette and venue): the infographic tells a story with data, this figure explains a
procedure with blocks and labelled arrows. Every label comes from skills/paper-figures/SKILL.md (see build/notation_table.md).
Usage: python ../../skills/paper-figures/scripts/build.py method_figure.py OUT_DIR --width-in 7.2 --venue nature"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skills/paper-figures/scripts"))
import figkit as kit
from figkit import *

kit.scene.clear(); kit.FONT = "Arial"; kit.LABEL = False
INK, MUTED, LINE, ARROW = "1A1A1A", "4F5A62", "C9CFD4", "3B444B"
GATE, SAND, NAVY, PANEL = "E07A5F", "F2CC8F", "1F3A5F", "FAF4EA"   # roles: the gate and your decisions, built into the skill, what you receive
TXT, SMALL, FLOW = 12, 11, 10.5                                   # at 7.2 in: 6.2, 5.7 and 5.4 pt
W, H = 1000, 424
CW, GAP, X0 = 160, 37, 26
cx = [X0 + i * (CW + GAP) for i in range(5)]
RY, RH = 66, 50                                                   # the overview row

# inputs
you = box(cx[0], 8, CW, 36, "<b>You</b>: figure, taste, venue", fill="FFFFFF", line=GATE, lw=1.5, r=6, size=TXT, color=INK)
src = box(cx[1], 8, CW, 36, "<b>Paper</b>, then <b>code</b> if silent", fill="FFFFFF", line=LINE, lw=1.0, r=6, size=TXT, color=INK)

# overview row a-e
steps = [("a  Ask first", "2 rounds, then a plan"), ("b  Ground the facts", "notation table"), ("c  Pick the branch", "one of 7 procedures"),
         ("d  Build", ".pptx, .drawio, PDF"), ("e  Review", "2–3 rounds, then show you")]
cards = []
for i, (t, s) in enumerate(steps):
    cards.append(box(cx[i], RY, CW, RH, f"<b>{t}</b>\n{s}", fill=GATE if i == 0 else "FFFFFF", line=None if i == 0 else LINE,
                     lw=1.0, r=6, size=TXT, color=INK))
for a, b in ((you, cards[0]), (src, cards[1])):
    connect(a, b, "bt", color=ARROW, lw=1.2)
for i, lab in enumerate(["plan", "table", "branch", "draft"]):
    x1 = cx[i] + CW
    arrow([(x1, RY + 30), (x1 + GAP, RY + 30)], color=ARROW, lw=1.4, name=f"flow {lab}")
    text(x1 + 1, RY + 6, GAP - 2, 16, lab, size=FLOW, color=MUTED, align="c")
# fix loop above d and e
xd, xe = cx[3] + CW / 2, cx[4] + CW / 2
arrow([(xe, RY), (xe, 52), (xd, 52), (xd, RY)], color=ARROW, lw=1.2, dash=True, name="fix loop")
text((xd + xe) / 2 - 20, 36, 40, 16, "fix", size=FLOW, color=MUTED, align="c")

# deliver, under e
dlv = box(cx[4], 150, CW, 70, "<b>Deliver</b>\nfigure files, notation\ntable, review log,\nimage sources", fill=NAVY, line=None, r=6, size=TXT, color="FFFFFF")
arrow([(xe, RY + RH), (xe, 150)], color=ARROW, lw=1.4, name="to deliver")
text(cx[4], 230, CW, 62, "after delivery:\none change per request,\nrebuilt and re-checked", size=SMALL, color=MUTED, align="c")

# zoomed inset of a
IX, IY, IW, IH = X0, 150, cx[3] + CW - X0, 266
box(IX, IY, IW, IH, fill=PANEL, line=GATE, lw=1.0, r=8, name="inset frame")
polyline([(cx[0], RY + RH), (IX, IY)], color=GATE, lw=0.9, dash=True, name="zoom guide")
polyline([(cx[0] + CW, RY + RH), (IX + IW, IY)], color=GATE, lw=0.9, dash=True, name="zoom guide")
text(IX + 12, IY + 6, 400, 22, "<b>a</b>  <b>Ask first</b>, in detail", size=13.5, color=INK)

C1, C2, C3 = IX + 14, IX + 276, IX + 516                          # round 1, round 2, plan
text(C1, 184, 230, 18, "<b>Round 1</b> · at most 4 questions", size=TXT, color=INK)
qs = ["1  the figure and its one message", "2  content: paper, description, code", "3  look: references or style cards", "4  venue, width, real images"]
for j, q in enumerate(qs):
    box(C1, 208 + j * 29, 230, 24, q, fill="FFFFFF", line=LINE, lw=1.0, r=5, size=SMALL, color=INK)
text(C2, 184, 210, 18, "<b>Round 2</b> · 3–5 options", size=TXT, color=INK)
for k in range(4):                                                # four wireframe thumbnails, no text
    tx = C2 + k * 52
    box(tx, 208, 44, 60, fill="FFFFFF", line=LINE, lw=1.0, r=4, name="option thumb")
    box(tx + 5, 214, 34, 8, fill="D5DADF", line=None, name="option thumb part")
    box(tx + 5, 228 + (k % 2) * 6, 15, 30 - (k % 2) * 6, fill="E4E8EB", line=None, name="option thumb part")
    box(tx + 24, 228, 15, 30, fill=GATE if k == 1 else "E4E8EB", line=None, name="option thumb part")
text(C2, 274, 210, 32, "layout first, then colour;\nevery option lint-clean", size=SMALL, color=MUTED, align="l")
text(C3, 184, 230, 18, "<b>Plan</b> · then wait", size=TXT, color=INK)
plan = box(C3, 208, 222, 82, "kind of figure, layout, theme\nfont, size, width, images\nwhat is left out\nnotation table, your criteria",
           fill=GATE, line=None, r=6, size=SMALL, color=INK)
text(C3, 294, 222, 18, "<b>nothing is drawn before your yes</b>", size=SMALL, color=INK, align="c")
arrow([(C1 + 230, 250), (C2 - 8, 250)], color=ARROW, lw=1.2, name="r1 to r2")
arrow([(C2 + 208, 250), (C3 - 8, 250)], color=ARROW, lw=1.2, name="r2 to plan")

# built into the skill, feeding round 2 and the plan
box(C2, 340, 208, 56, "<b>Style library</b>\n1,773 figures, 228 kept\n→ style cards, ranked options", fill=SAND, line=None, r=6, size=SMALL, color=INK)
box(C3, 340, 222, 56, "<b>Venue rules</b> (venues.json)\nNature 5–7 pt · IEEE 9–10 pt\n→ the sizes in the plan", fill=SAND, line=None, r=6, size=SMALL, color=INK)
arrow([(C2 + 104, 340), (C2 + 104, 310)], color=ARROW, lw=1.2, name="cards up")
arrow([(C3 + 111, 340), (C3 + 111, 314)], color=ARROW, lw=1.2, name="sizes up")
text(C1, 340, 230, 56, "new kind of figure → ask again\nnobody can answer → defaults,\nlisted at the top of the result", size=SMALL, color=MUTED, align="l")

# key, right column
def key(y, fill, label):
    box(cx[4], y + 3, 12, 12, fill=fill, line=None, name="key swatch"); text(cx[4] + 18, y, CW - 18, 18, label, size=SMALL, color=INK)
key(330, GATE, "the gate, your decisions")
key(352, SAND, "built into the skill")
key(374, NAVY, "what you receive")

kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)
if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("1", "How a paper-figures session runs", kit.FONT, W, H, list(kit.scene))]
    to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
