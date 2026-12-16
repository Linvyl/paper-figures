#!/usr/bin/env python3
"""First-pass figure-type classification from captions, plus measured colour features, for one or more collections.

    python classify_figures.py figs_medical_ai figs_medical_ai_all --out figure_library

Writes figure_library/index.csv: one row per unique figure (same article + label counted once) with
  types          every type the caption mentions (a Nature figure with panels a-f usually has several)
  primary_type   the type the figure is mainly about (first match in PRIORITY)
  chart_kinds    chart sub-kinds named in the caption (roc, bar, box, km, heatmap, ...)
  tier           nature-flagship / nature-portfolio / sci-rep / ieee-transactions / ieee-other
  measured colour: background, number of distinct colours, saturation, dominant hue family, palette hexes
These labels are a first guess for the visual review, which confirms or corrects them."""
import argparse, colorsys, csv, re, shutil, sys
from pathlib import Path
from palette_from_image import dominant_colours

# figure types, most specific first; each is matched on the caption (case-insensitive)
TYPES = {
    "prisma_consort": r"prisma|consort|flow ?chart of (the )?(study|patient|participant|record)|records (identified|screened)|inclusion and exclusion|exclusion criteria|patient (selection|enrol)|study selection",
    "architecture": r"architecture|network structure|model structure|encoder[- ]decoder|backbone|transformer (block|layer|encoder)|layers?\b.*\b(conv|pool)|u-?net|attention module|block diagram of the (model|network)|detailed structure",
    "method_overview": r"overview|framework|pipeline|workflow|schematic|proposed (method|model|approach|system)|illustration of (the|our)|graphical abstract|concept|outline of",
    "study_design": r"study design|cohort|data collection|study population|trial design|experimental design|participants? (were|recruit)|dataset (composition|overview|description|statistics)",
    "hardware_setup": r"device|prototype|hardware|sensor|setup|wearable|electrode|apparatus|experimental platform|photograph of",
    "ui_deployment": r"user interface|\binterface\b|screenshot|app(lication)? (screen|interface)|deploy|dashboard|software tool|web ?(page|tool|server)",
    "qualitative": r"qualitative|visual(i[sz]ation)? (of|results|comparison|examples)|example(s)? of|representative|segmentation (results|examples|masks)|reconstruct(ed|ion) (images|results)|generated (images|samples|reports)|case(s)? (study|studies|examples)|comparison of .*(images|results)|original (image|and)",
    "explainability": r"grad-?cam|saliency|attention (map|weights|heat)|shap|feature importance|attribution|interpretab|explainab|heat ?map(s)? (of|highlight|overlaid)",
    "embedding": r"t-?sne|umap|latent space|embedding (space|visuali)|pca (plot|projection)|principal component",
    "chart": r"roc|auroc|auc\b|precision[- ]recall|bar (plot|chart|graph)|box ?plot|violin|scatter|line (plot|graph)|kaplan|survival curve|calibration|confusion matri|forest plot|bland[- ]altman|histogram|distribution of|correlation|performance (of|comparison|across|on)|accuracy|dice|sensitivity|specificity|f1|radar|learning curve|loss curve|decision curve|heatmap|curves?\b",
}
PRIORITY = ["prisma_consort", "architecture", "method_overview", "study_design", "hardware_setup", "ui_deployment",
            "explainability", "qualitative", "embedding", "chart"]
CHARTS = {"roc_pr": r"\broc\b|auroc|precision[- ]recall|\bpr curve", "bar": r"\bbar", "box_violin": r"box ?plot|violin",
          "scatter": r"scatter|bland[- ]altman|correlation between", "line": r"line (plot|graph)|learning curve|loss curve|over time|trend",
          "survival": r"kaplan|survival curve|hazard", "calibration_dca": r"calibration|decision curve", "confusion": r"confusion matri",
          "heatmap": r"heat ?map|correlation matri", "forest": r"forest plot|odds ratio", "radar": r"radar|spider",
          "histogram_density": r"histogram|density|distribution of"}
FLAGSHIP = {"Nat Med", "Nat Biomed Eng", "Nat Mach Intell", "Nat Methods"}
PORTFOLIO = {"Nat Commun", "NPJ Digit Med", "Commun Med (Lond)"}
HUES = ["red", "orange", "yellow", "yellow-green", "green", "teal", "cyan", "sky blue", "blue", "violet", "purple", "pink"]


def tier(j):
    if j in FLAGSHIP: return "nature-flagship"
    if j in PORTFOLIO: return "nature-portfolio"
    if j == "Sci Rep": return "sci-rep"
    if j.startswith("IEEE Trans "): return "ieee-transactions"   # not "IEEE J Transl Eng Health Med"
    return "ieee-other"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("folders", nargs="+"); ap.add_argument("--out", default="figure_library")
    a = ap.parse_args(); out = Path(a.out); (out / "images").mkdir(parents=True, exist_ok=True)
    seen, rows = set(), []
    for d in map(Path, a.folders):
        for r in csv.DictReader(open(d / "metadata.csv", encoding="utf-8")):
            key = (r["pmcid"], r["label"])
            if key in seen: continue
            seen.add(key); src = d / "images" / r["file"]
            if not src.exists(): continue
            dst = out / "images" / r["file"]
            if not dst.exists(): shutil.copy2(src, dst)
            cap = r["caption"]; types = [t for t in PRIORITY if re.search(TYPES[t], cap, re.I)]
            # a caption saying "overview of the results" is a chart, not a method overview: judge by the first sentence
            first = re.split(r"(?<=[.|])\s", cap, maxsplit=2)[:2]; head = " ".join(first)
            prim = next((t for t in PRIORITY if re.search(TYPES[t], head, re.I)), types[0] if types else "other")
            try:
                bg, cols = dominant_colours(dst, 10)
            except Exception:
                bg, cols = "FFFFFF", []
            col = [c for c in cols if c["s"] > 0.20 and 0.14 < c["l"] < 0.86]
            sat = (sum(c["s"] * c["share"] for c in col) / max(sum(c["share"] for c in col), 1e-9)) if col else 0.0
            hue = HUES[int(((max(col, key=lambda c: c["share"])["h"] * 12) + 0.5) % 12)] if col else "none"
            rows.append(dict(file=r["file"], pmcid=r["pmcid"], group=r["group"], journal=r["journal"], tier=tier(r["journal"]), year=r["year"],
                             label=r["label"], primary_type=prim, types=";".join(types) or "other",
                             chart_kinds=";".join(k for k, rx in CHARTS.items() if re.search(rx, cap, re.I)),
                             bg=bg, n_colours=len(col), saturation=round(sat, 2), main_hue=hue,
                             palette=" ".join(c["hex"] for c in col[:6]), title=r["title"][:150], caption=cap[:600], source=r["source"]))
    with open(out / "index.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    from collections import Counter
    print(len(rows), "unique figures")
    print("primary types:", Counter(r["primary_type"] for r in rows).most_common())
    print("tiers:", Counter(r["tier"] for r in rows).most_common())


if __name__ == "__main__":
    main()
