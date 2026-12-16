"""The four charts of the infographic, computed from the library labels and drawn at their print size.
Colour roles (palette B): coral = Nature Portfolio, navy = IEEE (dark = kept, light = dropped or reviewed),
sage = what the skill learned, slate = neutral. Usage: python charts.py OUT_DIR"""
import csv, collections, json, sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skills/paper-figures/scripts"))
import research_figures as rf
rf.apply_paper_style(); rf.apply_venue("nature")
plt.rcParams.update({"axes.edgecolor": "#5F6B73", "axes.labelcolor": "#1A1A1A", "xtick.color": "#3A3F44", "ytick.color": "#3A3F44",
                     "axes.linewidth": 0.5, "xtick.major.width": 0.5, "ytick.major.width": 0.5, "xtick.major.size": 2, "ytick.major.size": 2})
NAT, NAT_L, IEE, IEE_L = "#E07A5F", "#F6CDBF", "#1F3A5F", "#AEBBCC"
SAGE, GREY, SLATE = "#5E9E7E", "#B9C0C6", "#5F6B73"
SLOT = 0.0072          # inches per canvas pt: the infographic canvas is 1000 pt printed at 7.2 in
W_IN, H_IN = 206 * SLOT, 200 * SLOT

R = []
for lib in ("figure_library", "figure_library_charts"):
    R += list(csv.DictReader(open(ROOT / "data" / lib / "labels.csv")))
kept = lambda r: r["keep"] in ("True", "true", "1")
fam = lambda r: "IEEE" if r["group"] == "ieee" else "Nature"
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "charts"); OUT.mkdir(parents=True, exist_ok=True)
DATA = {}

def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=600); fig.savefig(OUT / f"{name}.pdf"); plt.close(fig)

def clean(ax, left=True):
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    if not left: ax.spines["left"].set_visible(False); ax.tick_params(left=False)

# a: figures per year, Nature and IEEE stacked
years = ["2022", "2023", "2024", "2025", "2026"]
cnt = collections.Counter((r["year"], fam(r)) for r in R)
n = [cnt[(y, "Nature")] for y in years]; i = [cnt[(y, "IEEE")] for y in years]
DATA["a_by_year"] = {y: {"Nature": a, "IEEE": b} for y, a, b in zip(years, n, i)}
fig, ax = plt.subplots(figsize=(W_IN, H_IN)); fig.subplots_adjust(left=0.2, right=0.97, bottom=0.14, top=0.93)
ax.bar(years, n, color=NAT, width=0.66, label="Nature Portfolio"); ax.bar(years, i, bottom=n, color=IEE, width=0.66, label="IEEE")
for x, a, b in zip(years, n, i): ax.text(x, a + b + 15, f"{a + b:,}", ha="center", va="bottom", fontsize=6)
ax.set_ylabel("Figures reviewed"); ax.set_ylim(0, 1060); ax.set_yticks([0, 500, 1000]); clean(ax)
save(fig, "a_years")

# b: reviewed and kept per journal tier
tiers = [("nature-flagship", "Nature flagship", NAT, NAT_L), ("nature-portfolio", "Nature portfolio", NAT, NAT_L), ("sci-rep", "Sci Rep", NAT, NAT_L),
         ("ieee-transactions", "IEEE Trans.", IEE, IEE_L), ("ieee-other", "Other IEEE", IEE, IEE_L)]
rv = collections.Counter(r["tier"] for r in R); kp = collections.Counter(r["tier"] for r in R if kept(r))
DATA["b_by_tier"] = {t: {"reviewed": rv[t], "kept": kp[t]} for t, *_ in tiers}
fig, ax = plt.subplots(figsize=(W_IN, H_IN)); fig.subplots_adjust(left=0.36, right=0.88, bottom=0.14, top=0.97)
for y, (t, _lab, dk, lt) in enumerate(tiers[::-1]):
    ax.barh(y, rv[t], color=lt, height=0.62); ax.barh(y, kp[t], color=dk, height=0.62)
    ax.text(rv[t] + 12, y, f"{100 * kp[t] / rv[t]:.0f}%", va="center", fontsize=6.5, weight="bold" if t == "ieee-transactions" else "normal")
ax.set_yticks(range(len(tiers))); ax.set_yticklabels([t[1] for t in tiers[::-1]]); ax.set_xlabel("Figures (dark = kept)")
ax.set_xlim(0, 700); ax.set_xticks([0, 300, 600]); clean(ax, left=False)
save(fig, "b_tiers")

# c: keep rate by colour scheme, overall rate as a reference line
schemes = [("tint.sections", "Tinted sections"), ("limited.trio", "Three hues"), ("neutral.accent", "Greys + 1 accent"), ("multi.muted", "Many, muted"),
           ("limited.duo", "Two hues"), ("neutral.grayscale", "Greys only"), ("multi.bold", "Many, saturated"), ("multi.rainbow", "Rainbow")]
ca = collections.Counter(r["colour"] for r in R); ck = collections.Counter(r["colour"] for r in R if kept(r))
overall = 100 * sum(map(kept, R)) / len(R)
rates = [100 * ck[c] / ca[c] for c, _ in schemes]; DATA["c_colour"] = {c: {"reviewed": ca[c], "kept": ck[c]} for c, _ in schemes}; DATA["overall_keep_pct"] = round(overall, 1)
fig, ax = plt.subplots(figsize=(W_IN, H_IN)); fig.subplots_adjust(left=0.40, right=0.95, bottom=0.14, top=0.97)
ys = list(range(len(schemes)))[::-1]
for y, v in zip(ys, rates):
    col = SAGE if v > overall else GREY
    ax.plot([0, v], [y, y], color=col, lw=1.1, solid_capstyle="butt"); ax.plot(v, y, "o", color=col, ms=3.6, mec="white", mew=0.4)
    ax.text(v + 1.6, y, f"{v:.0f}%", va="center", fontsize=6)
ax.axvline(overall, color=SLATE, lw=0.5, ls=(0, (2, 2))); ax.text(overall + 0.8, len(schemes) - 0.35, f"all {overall:.0f}%", fontsize=6, color=SLATE)
ax.set_yticks(ys); ax.set_yticklabels([s[1] for s in schemes]); ax.set_xlim(0, 40); ax.set_xticks([0, 20, 40]); ax.set_xlabel("Kept (%)")
ax.set_ylim(-0.6, len(schemes) - 0.1); clean(ax, left=False)
save(fig, "c_colour")

# d: chart features, share of kept against share of dropped charts (chart collection only)
st = json.load(open(ROOT / "skills/paper-figures/assets/library/stats.json"))["counts"]
cs = st["CH|ALL|chart_style"]; na, nk = st["CH|ALL|all"]["all"]
feats = [("dens.balanced", "Balanced density"), ("axes.despined", "Top/right spines off"), ("annot.direct_labels", "Direct labels"),
         ("enc.sequential_shade", "Light-to-dark order"), ("axes.boxed", "Full box frame"), ("dens.packed", "Many tiny panels")]
pk = [100 * cs[f][1] / nk for f, _ in feats]; pd = [100 * (cs[f][0] - cs[f][1]) / (na - nk) for f, _ in feats]
DATA["d_chart_features"] = {f: {"kept_pct": round(a, 1), "dropped_pct": round(b, 1)} for (f, _), a, b in zip(feats, pk, pd)}
DATA["d_chart_collection"] = {"charts": na, "kept": nk}
fig, ax = plt.subplots(figsize=(W_IN, H_IN)); fig.subplots_adjust(left=0.43, right=0.95, bottom=0.14, top=0.88)
ys = list(range(len(feats)))[::-1]
for y, a, b in zip(ys, pk, pd):
    ax.plot([b, a], [y, y], color="#DDE2E6", lw=2.2, solid_capstyle="round", zorder=1)
    ax.plot(b, y, "o", color=GREY, ms=3.6, zorder=2); ax.plot(a, y, "o", color=SAGE, ms=3.8, zorder=3)
ax.set_yticks(ys); ax.set_yticklabels([f[1] for f in feats]); ax.set_xlim(0, 75); ax.set_xticks([0, 25, 50, 75]); ax.set_xlabel("Share of charts (%)")
ax.text(pk[0], len(feats) - 0.25, "kept", color="#1A1A1A", fontsize=6, ha="center", va="bottom", weight="bold")
ax.text(pd[0], len(feats) - 0.25, "dropped", color=SLATE, fontsize=6, ha="center", va="bottom")
ax.set_ylim(-0.6, len(feats) - 0.2); clean(ax, left=False)
save(fig, "d_features")

json.dump(DATA, open(OUT / "chart_data.json", "w"), indent=1)
print("charts written to", OUT)
