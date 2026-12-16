"""Round-2 options for the method figure: four layouts (wireframes, neutral, the focus in one accent) and three palettes.
Keep rates of method-figure layouts and colours: python scripts/style_library.py rates --type M --dim layout|colour"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"]})
G, D, L, ACC, PAN = "#9AA3AB", "#3B444B", "#E4E8EB", "#E07A5F", "#F4F1EC"
fig = plt.figure(figsize=(14, 13.2), dpi=150)

def frame(ax, title, sub):
    ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 100, 60, fill=False, ec="#C9CED3", lw=1))
    ax.text(0, 64.5, title, fontsize=13, weight="bold", color="#1A1A1A"); ax.text(0, 61.2, sub, fontsize=9, color="#5F6B73", va="bottom")
def blk(ax, x, y, w, h, t="", fc=L, ec=G, fs=7, bold=False, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2", fc=fc, ec=ec, lw=0.8, ls=ls))
    if t: ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=fs, color=D, weight="bold" if bold else "normal")
def arr(ax, p, q, ls="-", c=D):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=7, color=c, lw=0.9, ls=ls))

# 1: titled columns (the current draft)
ax = fig.add_axes([.03, .55, .45, .37]); frame(ax, "Layout 1 · Titled columns (28% kept)", "the current draft: five stage columns a–e, inputs on top, built-in knowledge and output below")
blk(ax, 2, 52, 17, 6, "You", fc=ACC, ec="none"); blk(ax, 22, 52, 17, 6, "Paper, code", fc="white")
for i, t in enumerate(["a Ask", "b Facts", "c Branch", "d Build", "e Review"]):
    x = 2 + i * 19.6; ax.add_patch(Rectangle((x, 15), 17, 34, fc=PAN, ec="none")); ax.text(x + 1, 46, t, fontsize=7.5, weight="bold", color=D)
    for j in range(3): blk(ax, x + 1.5, 36 - j * 9, 14, 6.5, fc=ACC if (i == 0 and j == 2) else "white")
    if i < 4: arr(ax, (x + 17, 30), (x + 19.6, 30))
blk(ax, 2, 3, 37, 9, "style library", fc="#E9DFC8", ec="none"); blk(ax, 41, 3, 37, 9, "venue rules", fc="#E9DFC8", ec="none"); blk(ax, 80.4, 3, 17, 9, "deliver", fc=D, ec="none")
ax.texts[-1].set_color("white")

# 2: overview + zoomed inset
ax = fig.add_axes([.53, .55, .45, .37]); frame(ax, "Layout 2 · Overview with a zoomed inset (30% kept)", "a slim row of the five steps; the gate opens below in detail: the questions, the options, the yes")
for i, t in enumerate(["a Ask first", "b Facts", "c Branch", "d Build", "e Review"]):
    x = 2 + i * 19.6; blk(ax, x, 49, 17, 7, t, fc=ACC if i == 0 else "white", bold=i == 0)
    if i < 4: arr(ax, (x + 17, 52.5), (x + 19.6, 52.5))
ax.plot([2, 1], [49, 40], c=G, lw=0.8, ls=":"); ax.plot([19, 99], [49, 40], c=G, lw=0.8, ls=":")
ax.add_patch(Rectangle((1, 2), 98, 38, fc=PAN, ec="none"))
ax.text(3, 36.5, "Round 1 · ≤ 4 questions", fontsize=7.5, weight="bold", color=D)
for j, q in enumerate(["figure +\nmessage", "content", "taste", "venue +\nimages"]): blk(ax, 3 + j * 9.2, 22, 8.4, 11, q, fc="white", fs=6)
ax.text(42, 36.5, "Round 2 · 3–5 options", fontsize=7.5, weight="bold", color=D)
for j in range(4): blk(ax, 42 + j * 8, 22, 7, 11, fc="white"); ax.add_patch(Rectangle((43 + j * 8, 24), 5, 3 + j, fc=L))
ax.text(77, 36.5, "Plan", fontsize=7.5, weight="bold", color=D); blk(ax, 77, 22, 20, 11, "wait for\nyour yes", fc=ACC, ec="none", fs=7, bold=True)
arr(ax, (40, 27.5), (41.8, 27.5)); arr(ax, (74.5, 27.5), (76.8, 27.5))
ax.text(50, 10, "style cards from the library feed round 2 · nothing is drawn before the yes", ha="center", fontsize=7, color="#5F6B73")

# 3: cycle
ax = fig.add_axes([.03, .08, .45, .37]); frame(ax, "Layout 3 · A loop (29% kept)", "the session as a cycle: ask, ground, build, review, show you; your remark goes round again")
import math
steps = ["a Ask first", "b Facts", "c+d Build", "e Review", "Show you"]
cxy = [(50 + 26 * math.cos(math.radians(90 - k * 72)), 30 + 22 * math.sin(math.radians(90 - k * 72))) for k in range(5)]
for k, ((x, y), t) in enumerate(zip(cxy, steps)): blk(ax, x - 9, y - 4, 18, 8, t, fc=ACC if k == 0 else "white", ec="none" if k == 0 else G, bold=k == 0)
for k in range(5):
    (x1, y1), (x2, y2) = cxy[k], cxy[(k + 1) % 5]; f = .32
    arr(ax, (x1 + (x2 - x1) * f, y1 + (y2 - y1) * f), (x2 - (x2 - x1) * f, y2 - (y2 - y1) * f), ls="--" if k == 4 else "-")
blk(ax, 2, 46, 16, 8, "You · paper\n· code", fc="white", fs=6.5); blk(ax, 82, 6, 16, 8, "deliver", fc=D, ec="none"); ax.texts[-1].set_color("white")
ax.text(50, 30, "one change\nper request", ha="center", va="center", fontsize=7, color="#5F6B73")

# 4: a/b/c panels
ax = fig.add_axes([.53, .08, .45, .37]); frame(ax, "Layout 4 · Panels a / b / c (29% kept)", "a, large: the gate in detail · b: from the yes to the files · c: the three review rounds")
ax.add_patch(Rectangle((1, 2), 44, 56, fc=PAN, ec="none")); ax.text(3, 54.5, "a  Ask first", fontsize=8, weight="bold", color=D)
for j, t in enumerate(["Round 1 · ≤ 4 questions", "Round 2 · 3–5 options", "Plan · wait for your yes"]):
    blk(ax, 5, 40 - j * 15, 36, 10, t, fc=ACC if j == 2 else "white", ec="none" if j == 2 else G, fs=7, bold=j == 2)
    if j < 2: arr(ax, (23, 40 - j * 15), (23, 35.2 - j * 15))
ax.add_patch(Rectangle((48, 31), 51, 27, fc=PAN, ec="none")); ax.text(50, 54.5, "b  After the yes", fontsize=8, weight="bold", color=D)
for j, t in enumerate(["facts", "branch", "build", "files"]):
    blk(ax, 50 + j * 12.3, 38, 10.5, 9, t, fc=D if j == 3 else "white", ec="none" if j == 3 else G)
    if j < 3: arr(ax, (60.5 + j * 12.3, 42.5), (62.3 + j * 12.3, 42.5))
ax.texts[-1].set_color("white")
ax.add_patch(Rectangle((48, 2), 51, 26, fc=PAN, ec="none")); ax.text(50, 24.5, "c  Review, 3 rounds", fontsize=8, weight="bold", color=D)
for j, t in enumerate(["correct?", "readable?", "as asked?"]): blk(ax, 50 + j * 16.3, 8, 14.5, 10, t, fc="white")

# palettes
ax = fig.add_axes([.03, -0.02, .95, .08]); ax.set_xlim(0, 100); ax.set_ylim(0, 14); ax.axis("off")
pals = [("A  Navy, coral, sand: three hues (50% kept)", "same as the infographic, so the two sit side by side", ["#E07A5F", "#F2CC8F", "#1F3A5F", "#FAF4EA", "#5F6B73"]),
        ("B  Muted Nature (41% kept)", "slate blue, sage and dusty rose on warm grey", ["#C97B84", "#8FB3A0", "#4E6E8E", "#F3F1ED", "#5F6B73"]),
        ("C  Greys plus one accent (26% kept)", "everything grey; coral only on the gate", ["#E07A5F", "#D5DADF", "#9AA3AB", "#F4F5F6", "#3B444B"])]
for i, (n, d, cs) in enumerate(pals):
    x0 = i * 34; ax.text(x0, 12.5, n, fontsize=10, weight="bold"); ax.text(x0, 10, d, fontsize=8, color="#5F6B73")
    for j, c in enumerate(cs): ax.add_patch(Rectangle((x0 + j * 6, 2), 5.4, 6, fc=c, ec="#D5DADF", lw=.5))
fig.savefig("options_round2.png", dpi=150, facecolor="white", bbox_inches="tight")
