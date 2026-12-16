"""Measure how a collection of published figures is built, so a theme and layout defaults rest on evidence.
Usage: python figure_survey.py FOLDER_OF_IMAGES [--out survey_out] [--label "medical AI method figures"]

Put figure images (png, jpg, webp) in one folder: for example a few hundred to a thousand method figures from
open-access papers in the user's field, collected where the licence allows it. See references/medical-figures.md
for how to collect them. This script only measures; it downloads nothing and copies no figure into the skill.

It writes survey_report.md, survey.json and survey_theme.json:
  aspect ratio (median, quartiles, share wide/square/tall), background (white, tinted, dark), number of distinct
  colours per figure, how saturated the colours are, which hues dominate, the most common colours across the
  collection, and a theme built from them that theme_gallery.py can preview.
Layout properties that need reading the figure (reading direction, number of panels, where the legend sits)
are not measured here: look at a sample of the figures for those."""
import argparse, colorsys, json, statistics, sys
from pathlib import Path
import numpy as np
from palette_from_image import dominant_colours, roles
from PIL import Image

HUES = ["red", "orange", "yellow", "yellow-green", "green", "teal", "cyan", "sky blue", "blue", "violet", "purple", "pink"]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("folder"); ap.add_argument("--out", default="survey_out"); ap.add_argument("--label", default="figures")
    a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in Path(a.folder).rglob("*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".gif", ".tif", ".tiff"))
    if not files: sys.exit("no images found in " + a.folder)
    rec = []; allcol = []; skipped = 0
    for p in files:
        try:
            with Image.open(p) as im: w, h = im.size
            bg, rows = dominant_colours(p, 10)
        except Exception as e:
            skipped += 1; continue
        v = [int(bg[i:i + 2], 16) for i in (0, 2, 4)]; _, bl, bs = colorsys.rgb_to_hls(*(x / 255 for x in v))
        col = [c for c in rows if c["s"] > 0.20 and 0.14 < c["l"] < 0.86]
        rec.append(dict(file=p.name, aspect=w / h, bg=bg, bg_kind="dark" if bl < 0.35 else ("white" if bl > 0.95 and bs < 0.2 or min(v) > 242 else "tinted"),
                        n_colours=len(col), saturation=(sum(c["s"] * c["share"] for c in col) / max(sum(c["share"] for c in col), 1e-9)) if col else 0.0,
                        colour_share=sum(c["share"] for c in col)))
        for c in col: allcol.append((c, 1.0))          # one vote per figure per colour, so big figures do not dominate
    n = len(rec); asp = sorted(r["aspect"] for r in rec)
    qt = lambda xs, f: xs[min(int(f * (len(xs) - 1) + 0.5), len(xs) - 1)]
    kinds = {k: sum(r["bg_kind"] == k for r in rec) / n for k in ("white", "tinted", "dark")}
    hue_votes = [0.0] * 12
    for c, w_ in allcol: hue_votes[int(((c["h"] * 12) + 0.5) % 12)] += w_
    tot = sum(hue_votes) or 1
    # cluster the colours of the whole collection
    clusters = []
    for c, w_ in allcol:
        rgb = np.array([int(c["hex"][i:i + 2], 16) for i in (0, 2, 4)], dtype=float)
        for cl in clusters:
            if np.abs(cl[1] - rgb).sum() < 60: cl[1] = (cl[1] * cl[0] + rgb * w_) / (cl[0] + w_); cl[0] += w_; break
        else: clusters.append([w_, rgb])
    clusters.sort(key=lambda cl: -cl[0]); top = []
    for wgt, rgb in clusters[:12]:
        r, g, b = (int(round(x)) for x in rgb); h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        top.append(dict(hex=f"{r:02X}{g:02X}{b:02X}", figures=wgt / n, h=h, l=l, s=s, share=wgt / max(len(allcol), 1)))
    theme, _ = roles("FFFFFF", top); theme["label"] = "Survey: " + a.label
    S = dict(label=a.label, figures=n, skipped=skipped,
             aspect=dict(median=statistics.median(asp), q1=qt(asp, .25), q3=qt(asp, .75), wide=sum(x > 1.6 for x in asp) / n, square=sum(0.8 <= x <= 1.6 for x in asp) / n, tall=sum(x < 0.8 for x in asp) / n),
             background=kinds, colours_per_figure=dict(median=statistics.median(r["n_colours"] for r in rec), q1=qt(sorted(r["n_colours"] for r in rec), .25), q3=qt(sorted(r["n_colours"] for r in rec), .75)),
             saturation_median=statistics.median(r["saturation"] for r in rec), coloured_area_median=statistics.median(r["colour_share"] for r in rec),
             hues={HUES[i]: hue_votes[i] / tot for i in range(12)}, top_colours=top, theme=theme)
    json.dump(S, open(out / "survey.json", "w"), indent=2); json.dump(theme, open(out / "survey_theme.json", "w"), indent=2)
    L = [f"# Figure survey: {a.label}", "", f"{n} figures measured" + (f", {skipped} unreadable files skipped" if skipped else "") + ".",
         "", "## Shape", f"- Aspect ratio (width / height): median {S['aspect']['median']:.2f}, middle half {S['aspect']['q1']:.2f} to {S['aspect']['q3']:.2f}",
         f"- Wide (above 1.6): {S['aspect']['wide'] * 100:.0f}%; near square: {S['aspect']['square'] * 100:.0f}%; tall (below 0.8): {S['aspect']['tall'] * 100:.0f}%",
         "", "## Background", f"- White: {kinds['white'] * 100:.0f}%; tinted: {kinds['tinted'] * 100:.0f}%; dark: {kinds['dark'] * 100:.0f}%",
         "", "## Colour", f"- Distinct colours per figure: median {S['colours_per_figure']['median']:.0f}, middle half {S['colours_per_figure']['q1']} to {S['colours_per_figure']['q3']}",
         f"- Median saturation of those colours: {S['saturation_median']:.2f} (0 grey, 1 pure colour)",
         f"- Median share of the non-background area that is coloured: {S['coloured_area_median'] * 100:.0f}%", "", "Hue families, by how often they appear:"]
    for name, v in sorted(S["hues"].items(), key=lambda kv: -kv[1]):
        if v >= 0.03: L.append(f"- {name}: {v * 100:.0f}%")
    L += ["", "Most common colours across the collection:", "", "| Colour | In share of figures | Lightness | Saturation |", "| --- | --- | --- | --- |"]
    L += [f"| #{c['hex']} | {c['figures'] * 100:.0f}% | {c['l']:.2f} | {c['s']:.2f} |" for c in top]
    L += ["", "## Theme proposed from these colours", "", "```json", json.dumps(theme, indent=2), "```", "",
          "Preview it with `python scripts/build.py scripts/theme_gallery.py OUT_DIR survey_theme.json`. It is a starting point for the user to judge, not a rule.",
          "", "## What this does not measure", "Reading direction, number of panels, legend placement, icon use and text density need a person (or a careful look) at a sample of the figures.",
          "Colours are measured on images as published, so JPEG compression and anti-aliasing shift them slightly."]
    open(out / "survey_report.md", "w").write("\n".join(L) + "\n"); print("\n".join(L[:22])); print("...\nwrote", out / "survey_report.md")


if __name__ == "__main__":
    main()
