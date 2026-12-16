"""Round-2 options: three layouts (wireframes, one neutral colour) and three palettes for the infographic."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"]})
G, D, L = "#9AA3AB", "#4A535B", "#E4E8EB"
fig = plt.figure(figsize=(14, 9.2), dpi=150)
def frame(ax, title, sub):
    ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 100, 60, fill=False, ec="#C9CED3", lw=1))
    ax.text(0, 63.5, title, fontsize=13, weight="bold", color="#1A1A1A"); ax.text(0, 61, sub, fontsize=9, color="#5F6B73", va="bottom")
def blk(ax, x, y, w, h, t="", fc=L, ec=G, fs=7): 
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2", fc=fc, ec=ec, lw=0.8)); 
    if t: ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=fs, color=D)
def chev(ax, x, y, w, h, t, first=False):
    n = 2.5; pts = [(x, y), (x + w - n, y), (x + w, y + h / 2), (x + w - n, y + h), (x, y + h)] + ([] if first else [(x + n, y + h / 2)])
    ax.add_patch(Polygon(pts, fc="#C9D0D6", ec="none")); ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=7.5, color=D, weight="bold")
def chart(ax, x, y, w, h, kind):
    blk(ax, x, y, w, h, fc="white")
    import numpy as np
    if kind == "bars":
        for i, v in enumerate([.9, .7, .55, .4, .3]): ax.add_patch(Rectangle((x + 2, y + h - 3 - i * (h - 4) / 5), (w - 4) * v, (h - 4) / 5 * .6, fc=G))
    elif kind == "dots":
        for i, (a, b) in enumerate([(.2, .8), (.25, .7), (.3, .5), (.6, .2)]):
            yy = y + 2 + i * (h - 4) / 4 + 1; ax.plot([x + 2 + a * (w - 4), x + 2 + b * (w - 4)], [yy, yy], c=L, lw=2); ax.plot([x + 2 + a * (w - 4)], [yy], "o", c=G, ms=3); ax.plot([x + 2 + b * (w - 4)], [yy], "o", c=D, ms=3)
    elif kind == "waffle":
        for i in range(50): ax.add_patch(Rectangle((x + 2 + (i % 10) * (w - 4) / 10, y + 2 + (i // 10) * (h - 4) / 5), (w - 4) / 10 * .8, (h - 4) / 5 * .8, fc=D if i < 7 else L))
    elif kind == "stack":
        for i, (a, b) in enumerate([(.7, .15), (.3, .1)]): ax.add_patch(Rectangle((x + 2, y + h * .6 - i * h * .35), (w - 4) * a, h * .22, fc=L)); ax.add_patch(Rectangle((x + 2, y + h * .6 - i * h * .35), (w - 4) * b, h * .22, fc=D))
    elif kind == "lolli":
        for i, v in enumerate([.5, .3, .29, .1, .04]): xx = x + 3 + i * (w - 6) / 5; ax.plot([xx, xx], [y + 2, y + 2 + v * (h - 4) * 1.8], c=G, lw=1); ax.plot([xx], [y + 2 + v * (h - 4) * 1.8], "o", c=D, ms=3)
    elif kind == "hist":
        for i, v in enumerate([.4, 1, .45, .14, .02]): ax.add_patch(Rectangle((x + 3 + i * (w - 6) / 5, y + 2), (w - 6) / 5 * .8, v * (h - 5), fc=G))
# A: spine + chart row
ax = fig.add_axes([.03, .53, .45, .40]); frame(ax, "Layout 1 · Chevron spine with a chart under each stage", "four titled columns; each stage carries its own statistic; refine band at the bottom")
for i, t in enumerate(["a Collect", "b Review", "c Classify", "d Teach"]): chev(ax, 2 + i * 24.5, 50, 24, 6, t, i == 0)
for i, k in enumerate(["stack", "waffle", "lolli", "dots"]):
    blk(ax, 3 + i * 24.5, 38, 21, 9, ["1,773 figs\n419 papers", "228 kept\n13%", "4 trees\n44 chart kinds", "rules +\nstyle cards"][i], fc="white"); chart(ax, 3 + i * 24.5, 15, 21, 20, k)
blk(ax, 2, 2, 96, 10, "e  Refine loop: found → fixed (4 cards)")
# B: funnel centre
ax = fig.add_axes([.53, .53, .45, .40]); frame(ax, "Layout 2 · Funnel in the centre, charts around it", "1,773 → 228 drawn as a funnel; four charts as satellites; refine as a cycle at the right")
ax.add_patch(Polygon([(30, 54), (62, 54), (52, 10), (40, 10)], fc=L, ec=G))
for j, t in enumerate(["1,773 reviewed", "1,231 + 542", "228 kept", "skill"]): ax.text(46, 48 - j * 11, t, ha="center", fontsize=7.5, color=D, weight="bold")
for (x, y), k in zip([(2, 33), (2, 6), (66, 33), (66, 6)], ["stack", "bars", "lolli", "dots"]): chart(ax, x, y, 24, 22, k)
ax.add_patch(matplotlib.patches.Circle((94, 30), 4.5, fc="none", ec=G, lw=1.2)); ax.text(94, 30, "refine", ha="center", va="center", fontsize=6.5, color=D)
# C: dashboard
ax = fig.add_axes([.03, .06, .45, .40]); frame(ax, "Layout 3 · Story strip on top, dashboard of charts below", "slim process strip; a 3 × 2 grid of charts; one big headline number")
for i, t in enumerate(["Collect", "Review", "Classify", "Teach", "Refine"]): blk(ax, 2 + i * 19.5, 49, 17.5, 7, t, fc="#C9D0D6")
blk(ax, 2, 25, 30, 20, "228 / 1,773\nkept", fc="white", fs=11)
for (x, y), k in zip([(35, 25), (68, 25), (2, 2), (35, 2), (68, 2)], ["stack", "lolli", "dots", "hist", "bars"]): chart(ax, x, y, 30, 20, k)
# palettes
ax = fig.add_axes([.53, .06, .45, .40]); ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")
ax.text(0, 63.5, "Colour · three palettes from kept figures", fontsize=13, weight="bold"); ax.text(0, 61, "applied to the layout you pick; one accent marks the two results", fontsize=9, color="#5F6B73", va="bottom")
pals = [("A  Teal ramp + orange accent", "stages light → dark teal; greys; orange for kept figures and the skill", ["#B9D9E2", "#7FB5C7", "#3F8DA6", "#1D6B89", "#9AA3AB", "#E07A1F"]),
        ("B  Navy, coral, sand (Nature muted)", "navy for IEEE, coral for Nature, sand for context", ["#1F3A5F", "#3E6A8A", "#E07A5F", "#F2CC8F", "#81B29A", "#5F6B73"]),
        ("C  Pastel stage tints, dark ink", "one soft tint per stage as background; charts in a violet / amber pair", ["#DCEBF5", "#E3F1E6", "#FBEBD8", "#EDE3F4", "#5B4B8A", "#E09F3E"])]
for i, (n, d, cs) in enumerate(pals):
    y = 44 - i * 19; ax.text(0, y + 9, n, fontsize=10, weight="bold"); ax.text(0, y + 6, d, fontsize=8, color="#5F6B73")
    for j, c in enumerate(cs): ax.add_patch(Rectangle((j * 16, y - 4), 14, 8, fc=c, ec="none")); ax.text(j * 16 + 7, y - 6.5, c, ha="center", fontsize=6.5, color="#5F6B73")
fig.savefig("options_round2.png", dpi=150, facecolor="white")
