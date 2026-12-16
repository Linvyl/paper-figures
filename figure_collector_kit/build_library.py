#!/usr/bin/env python3
"""Merge the visual-review labels with index.csv and build the curated, hierarchical figure library.

    python build_library.py figure_library

Reads figure_library/index.csv and review/labels_part*.jsonl (see review/TAXONOMY.md), then writes
  labels.csv                  every figure with its review labels
  REPORT.md                   hierarchical counts for type, design, layout and colour, keep rates, drop reasons
  kept/<dimension>/<group>/<subgroup>/  links to the kept figures (symlinks, so nothing is duplicated)
  kept_sheets/<dimension>__<code>.jpg   contact sheet of the best kept figures in each subgroup"""
import csv, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

DIMS = ["type", "design", "layout", "colour"]


def codes(tax):
    """Valid codes per dimension, read from TAXONOMY.md sections 2-5."""
    out, cur = {}, None
    sec = {"## 2.": "type", "## 3.": "design", "## 4.": "layout", "## 5.": "colour", "## 6.": "chart"}
    for line in tax.splitlines():
        for k, v in sec.items():
            if line.startswith(k): cur = v
        if line.startswith("## Output"): cur = None
        if cur: out.setdefault(cur, set()).update(re.findall(r"`([a-zA-Z]+\.[a-z_0-9]+|hybrid)`", line))
    out.pop("chart", None) if not out.get("chart") else None
    return out


def main():
    lib = Path(sys.argv[1] if len(sys.argv) > 1 else "figure_library")
    valid = codes((lib / "review/TAXONOMY.md").read_text())
    idx = {r["fid"]: r for r in csv.DictReader(open(lib / "index.csv", encoding="utf-8"))}
    lab = {}
    for p in sorted((lib / "review").glob("labels_part*.jsonl")):
        for ln in p.read_text().splitlines():
            ln = ln.strip()
            if not ln: continue
            try: j = json.loads(ln)
            except Exception: print("bad json in", p.name, ln[:80]); continue
            lab[j["fid"]] = j
    missing = sorted(set(idx) - set(lab)); bad = Counter()
    for j in lab.values():
        for d in DIMS:
            if j.get(d) not in valid[d]: bad[f"{d}:{j.get(d)}"] += 1
        for c in (j.get("chart_kinds") or []) + (j.get("chart_style") or []):
            if "chart" in valid and c not in valid["chart"]: bad[f"chart:{c}"] += 1
    print(f"{len(lab)} labelled of {len(idx)}; missing {len(missing)}; invalid codes {sum(bad.values())}")
    if bad: print("  invalid:", bad.most_common(15))
    rows = []
    for fid, r in idx.items():
        j = lab.get(fid)
        if not j: continue
        rows.append({**{k: r[k] for k in ("fid", "file", "pmcid", "group", "journal", "tier", "year", "label", "title", "source")},
                     "quality": j.get("quality"), "keep": bool(j.get("keep")), "drop_reasons": ";".join(j.get("drop_reasons") or []),
                     "lesson": j.get("lesson", ""), "type": j.get("type"), "type_secondary": ";".join(j.get("type_secondary") or []),
                     "design": j.get("design"), "layout": j.get("layout"), "layout_secondary": j.get("layout_secondary") or "",
                     "colour": j.get("colour"), "temperature": j.get("temperature"), "palette_note": j.get("palette_note", ""),
                     "chart_kinds": ";".join(j.get("chart_kinds") or []), "chart_style": ";".join(j.get("chart_style") or []),
                     "bg": r["bg"], "n_colours": r["n_colours"], "saturation": r["saturation"], "palette": r["palette"]})
    with open(lib / "labels.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    kept = [r for r in rows if r["keep"]]; n, k = len(rows), len(kept)

    # report
    L = [f"# Figure library: medical AI, Nature-family and IEEE (open access)", "",
         f"{n} figures reviewed by eye, {k} kept ({k / n * 100:.0f}%). Labels follow review/TAXONOMY.md.", "",
         "## Keep rate by journal tier", "", "| Tier | Reviewed | Kept | Keep rate | Mean quality |", "| --- | --- | --- | --- | --- |"]
    for t in ["nature-flagship", "nature-portfolio", "ieee-transactions", "ieee-other", "sci-rep"]:
        tr = [r for r in rows if r["tier"] == t]
        if tr: L.append(f"| {t} | {len(tr)} | {sum(r['keep'] for r in tr)} | {sum(r['keep'] for r in tr) / len(tr) * 100:.0f}% | {sum(int(r['quality'] or 0) for r in tr) / len(tr):.1f} |")
    L += ["", "## Why figures were dropped", ""]
    dr = Counter(x for r in rows if not r["keep"] for x in r["drop_reasons"].split(";") if x)
    L += [f"- {x}: {c}" for x, c in dr.most_common()]
    for d in DIMS:
        L += ["", f"## {d.capitalize()} (hierarchical)", "", "| Group | Subgroup | All | Kept | Keep rate |", "| --- | --- | --- | --- | --- |"]
        allc = Counter(r[d] for r in rows); kc = Counter(r[d] for r in kept); groups = defaultdict(list)
        for c in allc: groups[c.split(".")[0]].append(c)
        for g in sorted(groups, key=lambda g: -sum(allc[c] for c in groups[g])):
            ga, gk = sum(allc[c] for c in groups[g]), sum(kc[c] for c in groups[g])
            L.append(f"| **{g}** | | **{ga}** | **{gk}** | {gk / ga * 100:.0f}% |")
            for c in sorted(groups[g], key=lambda c: -allc[c]):
                L.append(f"| | {c} | {allc[c]} | {kc[c]} | {kc[c] / allc[c] * 100:.0f}% |")
    for fld, title in (("chart_kinds", "Chart kinds"), ("chart_style", "Chart style")):
        allc = Counter(c for r in rows for c in r[fld].split(";") if c)
        if not allc: continue
        kc = Counter(c for r in kept for c in r[fld].split(";") if c); groups = defaultdict(list)
        L += ["", f"## {title} (hierarchical, a figure counts once per code it has)", "", "| Group | Subgroup | All | Kept | Keep rate |", "| --- | --- | --- | --- | --- |"]
        for c in allc: groups[c.split(".")[0]].append(c)
        for g in sorted(groups, key=lambda g: -sum(allc[c] for c in groups[g])):
            ga, gk = sum(allc[c] for c in groups[g]), sum(kc[c] for c in groups[g])
            L.append(f"| **{g}** | | **{ga}** | **{gk}** | {gk / ga * 100:.0f}% |")
            for c in sorted(groups[g], key=lambda c: -allc[c]):
                L.append(f"| | {c} | {allc[c]} | {kc[c]} | {kc[c] / allc[c] * 100:.0f}% |")
    if any(r["chart_style"] for r in rows):
        L += ["", "## Chart style: share of kept vs dropped chart figures that use each feature", "", "| Feature | Kept | Dropped |", "| --- | --- | --- |"]
        kr = [r for r in rows if r["chart_kinds"] and r["keep"]]; dr2 = [r for r in rows if r["chart_kinds"] and not r["keep"]]
        feats = sorted({c for r in rows for c in r["chart_style"].split(";") if c})
        for c in sorted(feats, key=lambda c: -(sum(c in r["chart_style"].split(";") for r in kr) / max(len(kr), 1))):
            L.append(f"| {c} | {sum(c in r['chart_style'].split(';') for r in kr) / max(len(kr), 1) * 100:.0f}% | {sum(c in r['chart_style'].split(';') for r in dr2) / max(len(dr2), 1) * 100:.0f}% |")
    L += ["", "## Kept figures: type x layout (most common pairs)", ""]
    L += [f"- {a} + {b}: {c}" for (a, b), c in Counter((r["type"], r["layout"]) for r in kept).most_common(20)]
    L += ["", "## Kept figures: design x colour (most common pairs)", ""]
    L += [f"- {a} + {b}: {c}" for (a, b), c in Counter((r["design"], r["colour"]) for r in kept).most_common(20)]
    L += ["", "## Exemplars (quality 5)", ""]
    for r in sorted((r for r in kept if str(r["quality"]) == "5"), key=lambda r: r["type"]):
        L.append(f"- {r['fid']} {r['journal']} {r['label']} | {r['type']} / {r['design']} / {r['layout']} / {r['colour']} | {r['lesson']}")
    (lib / "REPORT.md").write_text("\n".join(L) + "\n")

    # folders of symlinks and contact sheets
    try: font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 20)
    except Exception: font = None
    for d in DIMS + ["chart_kinds"]:
        by = defaultdict(list)
        for r in kept:
            for c in (r[d].split(";") if d == "chart_kinds" else [r[d]]):
                if c: by[c].append(r)
        for code, rs in by.items():
            g = code.split(".")[0]; folder = lib / "kept" / d / g / code; folder.mkdir(parents=True, exist_ok=True)
            for r in rs:
                link = folder / r["file"]
                if not link.exists(): link.symlink_to((lib / "images" / r["file"]).resolve())
            rs = sorted(rs, key=lambda r: -int(r["quality"] or 0))[:12]; cols = 4; W, H = 900, 600
            sh = Image.new("RGB", (W * cols, H * ((len(rs) + cols - 1) // cols)), "white"); dr_ = ImageDraw.Draw(sh)
            for i, r in enumerate(rs):
                im = Image.open(lib / "images" / r["file"]).convert("RGB"); im.thumbnail((W - 16, H - 44))
                ox, oy = (i % cols) * W, (i // cols) * H; sh.paste(im, (ox + 8, oy + 36))
                dr_.text((ox + 8, oy + 8), f"{r['fid']} q{r['quality']} {r['journal']} {r['label']}", fill="black", font=font)
            (lib / "kept_sheets").mkdir(exist_ok=True); sh.save(lib / "kept_sheets" / f"{d}__{code}.jpg", quality=82)
    print(f"wrote {lib / 'REPORT.md'}, labels.csv, kept/ and kept_sheets/")


if __name__ == "__main__":
    main()
