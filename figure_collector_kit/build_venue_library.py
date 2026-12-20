#!/usr/bin/env python3
"""Merge the review labels of the venue collections and compute every number the skill uses, with its sample size.

    python build_venue_library.py venue_library  [--skill skills/paper-figures]

For each venue folder (miccai, iccv, icdar) reads index.csv, review/labels_*.jsonl and review/calib_labels_*.jsonl,
then writes
  <venue>/labels.csv              every reviewed figure: measurements + labels
  venue_stats.json                all counts, keep rates with 95% Wilson intervals, measured features, agreement
  REPORT.md                       the same as tables (generated; do not edit by hand)
  <venue>/kept_sheets/<category>.jpg   contact sheets of kept figures per category (local only)
With --skill, also writes assets/library/venue_figures.csv (kept figures: labels, lessons and links, no images)
and assets/library/venue_stats.json into the skill.

Rules for numbers: a rate is reported with n and its 95% interval; the skill states a rule only when n >= 20.
"""
import argparse, csv, json, math, re
from collections import Counter
from pathlib import Path

VENUES = ["miccai", "iccv", "icdar"]
CATEGORIES = {  # the categories users ask for, mapped to taxonomy codes
    "teaser": ["C.teaser"],
    "motivation": ["C.motivation", "C.comparison"],
    "method": ["M.overview", "M.module", "M.training", "M.data_pipeline"],
    "architecture": ["M.architecture"],
    "qualitative": ["Q.comparison", "Q.examples", "Q.explain", "Q.generated"],
    "chart": ["D.performance", "D.curves", "D.distribution", "D.relationship", "D.survival", "D.matrix", "D.embedding",
              "D.importance", "D.composite"],
    "dataset": ["S.design", "S.flow", "S.dataset", "S.setup", "S.deployment"],
    "other": ["C.taxonomy", "T.table", "T.photo"],
}
DIAGRAM = ["teaser", "motivation", "method", "architecture"]   # "diagram" = schematic categories together
DIMS = ["design", "layout", "colour"]
MIN_N = 20


def category(t):
    for c, codes in CATEGORIES.items():
        if t in codes: return c
    return "other"


def wilson(k, n, z=1.96):
    if n == 0: return (0.0, 0.0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(max(0, c - h) * 100, 1), round(min(1, c + h) * 100, 1))


def rate(k, n):
    lo, hi = wilson(k, n)
    return {"kept": k, "n": n, "rate": round(100 * k / n, 1) if n else 0.0, "ci95": [lo, hi], "rule_ok": n >= MIN_N}


def kappa(a, b):
    """Cohen's kappa for two equal-length label lists."""
    n = len(a)
    if n == 0: return None
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(a) | set(b)) / (n * n)
    return round((po - pe) / (1 - pe), 3) if pe < 1 else 1.0


def read_jsonl(paths):
    out = {}
    for p in paths:
        for ln in p.read_text(encoding="utf-8").splitlines():
            ln = ln.strip().rstrip(",")
            if not ln.startswith("{"): continue
            try:
                d = json.loads(ln)
            except json.JSONDecodeError:
                continue
            if d.get("fid"): out[d["fid"]] = d
    return out


def valid_codes(tax):
    out, cur = {}, None
    sec = {"## 2.": "type", "## 3.": "design", "## 4.": "layout", "## 5.": "colour", "## 6.": "chart"}
    for line in tax.splitlines():
        for k, v in sec.items():
            if line.startswith(k): cur = v
        if line.startswith("## Output"): cur = None
        if cur: out.setdefault(cur, set()).update(re.findall(r"`([a-zA-Z]+\.[a-z_0-9]+|hybrid)`", line))
    return out


def fnum(x):
    try: return float(x)
    except (TypeError, ValueError): return None


def pct(vals, q):
    vals = sorted(v for v in vals if v is not None)
    if not vals: return None
    return round(vals[min(len(vals) - 1, int(q * (len(vals) - 1) + 0.5))], 2)


def measured(rows):
    out = {}
    for key in ["font_min", "font_med", "width_frac", "vec_colours", "raster_colours", "white_frac", "n_text"]:
        for grp, sel in (("kept", [r for r in rows if r["keep"]]), ("dropped", [r for r in rows if not r["keep"]])):
            vals = [fnum(r.get(key)) for r in sel]
            vals = [v for v in vals if v is not None and not (key.startswith("font") and v <= 0)]
            out.setdefault(key, {})[grp] = {"n": len(vals), "p10": pct(vals, .1), "median": pct(vals, .5), "p90": pct(vals, .9)}
    return out


def build_venue(base, valid):
    idx = {r["fid"]: r for r in csv.DictReader(open(base / "index.csv", encoding="utf-8"))}
    lab = read_jsonl(sorted((base / "review").glob("labels_*.jsonl")))
    cal = read_jsonl(sorted((base / "review").glob("calib_labels_*.jsonl")))
    rows = []
    for fid, l in lab.items():
        if fid not in idx or idx[fid].get("auto_drop"): continue          # gone, or dropped by the automatic triage
        r = dict(idx[fid])
        for k in ["quality", "craft", "teaches", "keep", "drop_reasons", "lesson", "type", "type_secondary", "design", "layout",
                  "layout_secondary", "colour", "temperature", "palette_note", "chart_kinds", "chart_style"]:
            v = l.get(k, "")
            r[k] = ";".join(v) if isinstance(v, list) else v
        for dim, key in (("type", "type"), ("design", "design"), ("layout", "layout"), ("colour", "colour")):
            if r[key] and r[key] not in valid.get(dim, set()): r[key] = "unknown"
        r["keep"] = l.get("keep") in (True, "true", "True", 1)
        r["teaches"] = l.get("teaches") in (True, "true", "True", 1)
        r["category"] = category(r["type"])
        rows.append(r)
    return rows, cal


def stats_for(rows):
    s = {"reviewed": len(rows), "kept": sum(r["keep"] for r in rows)}
    s["overall"] = rate(s["kept"], s["reviewed"])
    cats = {}
    for c in list(CATEGORIES) + ["diagram"]:
        sel = [r for r in rows if (r["category"] in DIAGRAM if c == "diagram" else r["category"] == c)]
        cats[c] = rate(sum(r["keep"] for r in sel), len(sel))
        cats[c]["good_target_50"] = cats[c]["kept"] >= 50
    s["by_category"] = cats
    dims = {}
    for dim in DIMS:
        for c in ["all"] + list(CATEGORIES):
            sel = rows if c == "all" else [r for r in rows if r["category"] == c]
            cnt = Counter(r[dim] for r in sel if r[dim])
            dims.setdefault(dim, {})[c] = {code: rate(sum(1 for r in sel if r[dim] == code and r["keep"]), n)
                                           for code, n in cnt.most_common() if n >= 3}
    s["by_dim"] = dims
    ch = [r for r in rows if r["chart_style"] or r["category"] == "chart"]
    feat = Counter(); fk = Counter()
    for r in ch:
        for f in filter(None, r["chart_style"].split(";")):
            feat[f] += 1; fk[f] += r["keep"]
    nk = sum(r["keep"] for r in ch); nd = len(ch) - nk
    s["chart_features"] = {f: {"kept_share": round(100 * fk[f] / nk, 1) if nk else 0, "dropped_share": round(100 * (feat[f] - fk[f]) / nd, 1) if nd else 0,
                               "n_kept": nk, "n_dropped": nd} for f in feat if feat[f] >= 5}
    s["drop_reasons"] = Counter(x for r in rows if not r["keep"] for x in r["drop_reasons"].split(";") if x).most_common()
    s["craft_vs_teaches"] = {"craft>=4": sum(1 for r in rows if (fnum(r["craft"]) or 0) >= 4), "teaches": sum(r["teaches"] for r in rows),
                             "craft>=4_and_teaches": sum(1 for r in rows if (fnum(r["craft"]) or 0) >= 4 and r["teaches"])}
    s["measured"] = measured(rows)
    s["measured_by_category"] = {c: {k: g["kept"] for k, g in measured([r for r in rows if r["category"] == c]).items()
                                     if k in ("font_min", "font_med", "width_frac", "vec_colours")} for c in CATEGORIES}
    s["years"] = dict(sorted(Counter(r["year"] for r in rows).items()))
    s["papers"] = len({r["pid"] for r in rows})
    s["tracks"] = dict(Counter(r.get("track") or "main" for r in rows))
    s["licences"] = dict(Counter("CC" if "creativecommons" in r.get("licence", "") else "arXiv default" for r in rows))
    return s


def agreement(rows, cal):
    by = {r["fid"]: r for r in rows}
    pairs = [(by[f], c) for f, c in cal.items() if f in by]
    if not pairs: return {"n": 0}
    k1 = [p[0]["keep"] for p in pairs]; k2 = [c.get("keep") in (True, "true", "True", 1) for _, c in pairs]
    t1 = [p[0]["type"].split(".")[0] for p in pairs]; t2 = [str(c.get("type", "")).split(".")[0] for _, c in pairs]
    c1 = [p[0]["category"] for p in pairs]; c2 = [category(c.get("type", "")) for _, c in pairs]
    q = [abs((fnum(r["quality"]) or 0) - (fnum(c.get("quality")) or 0)) for r, c in pairs]
    return {"n": len(pairs), "keep_agree_pct": round(100 * sum(a == b for a, b in zip(k1, k2)) / len(pairs), 1), "keep_kappa": kappa(k1, k2),
            "type_group_agree_pct": round(100 * sum(a == b for a, b in zip(t1, t2)) / len(pairs), 1), "type_group_kappa": kappa(t1, t2),
            "category_kappa": kappa(c1, c2), "quality_within_1_pct": round(100 * sum(d <= 1 for d in q) / len(q), 1)}


def kept_sheets(base, rows):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return
    d = base / "kept_sheets"; d.mkdir(exist_ok=True)
    for c in CATEGORIES:
        sel = sorted([r for r in rows if r["keep"] and r["category"] == c], key=lambda r: -(fnum(r["quality"]) or 0))[:12]
        if not sel: continue
        S = Image.new("RGB", (3 * 520, 4 * 380), "white")
        for i, r in enumerate(sel):
            im = Image.open(base / "images" / r["file"]).convert("RGB"); im.thumbnail((500, 340))
            S.paste(im, ((i % 3) * 520 + 10, (i // 3) * 380 + 30))
            ImageDraw.Draw(S).text(((i % 3) * 520 + 10, (i // 3) * 380 + 8), r["fid"], fill="black")
        S.save(d / f"{c}.jpg", quality=82)


def report(all_stats):
    L = ["# Venue figure library: MICCAI, ICCV, ICDAR", "",
         "Generated by `build_venue_library.py` from the review labels; every rate has its sample size and 95% Wilson interval.",
         f"A rate becomes a rule in the skill only when n >= {MIN_N}.", ""]
    L += ["| Venue | Papers | Figures reviewed | Kept | Keep rate (95% CI) | Licences of reviewed figures |", "| --- | --- | --- | --- | --- | --- |"]
    for v, s in all_stats["venues"].items():
        o = s["overall"]
        L.append(f"| {v.upper()} | {s['papers']} | {s['reviewed']} | {s['kept']} | {o['rate']}% ({o['ci95'][0]}–{o['ci95'][1]}) | "
                 + ", ".join(f"{k} {n}" for k, n in s["licences"].items()) + " |")
    L += ["", "## Kept figures per category (target: at least 50 per venue)", "",
          "| Category | " + " | ".join(v.upper() for v in all_stats["venues"]) + " |", "| --- |" + " --- |" * len(all_stats["venues"])]
    for c in list(CATEGORIES) + ["diagram"]:
        cells = []
        for s in all_stats["venues"].values():
            x = s["by_category"][c]; cells.append(f"{x['kept']} of {x['n']}" + (" ✓" if x["kept"] >= 50 else ""))
        L.append(f"| {c} | " + " | ".join(cells) + " |")
    L += ["", "## Agreement between two independent reviewers (calibration subset)", "",
          "| Venue | n | Keep agreement | Keep kappa | Type group agreement | Type group kappa | Category kappa | Quality within 1 |", "| --- |" + " --- |" * 7]
    for v, a in all_stats["agreement"].items():
        if a.get("n"):
            L.append(f"| {v.upper()} | {a['n']} | {a['keep_agree_pct']}% | {a['keep_kappa']} | {a['type_group_agree_pct']}% | {a['type_group_kappa']} | {a['category_kappa']} | {a['quality_within_1_pct']}% |")
    for v, s in all_stats["venues"].items():
        L += ["", f"## {v.upper()}", "", f"Years: {s['years']}. Craft ≥ 4: {s['craft_vs_teaches']['craft>=4']}; teaches: {s['craft_vs_teaches']['teaches']}; both: {s['craft_vs_teaches']['craft>=4_and_teaches']}.", "",
              "**Measured from the PDFs (printed sizes), kept vs dropped:**", "", "| Measure | Kept p10 / median / p90 | Dropped p10 / median / p90 |", "| --- | --- | --- |"]
        for k, g in s["measured"].items():
            L.append(f"| {k} | {g['kept']['p10']} / {g['kept']['median']} / {g['kept']['p90']} (n {g['kept']['n']}) | {g['dropped']['p10']} / {g['dropped']['median']} / {g['dropped']['p90']} (n {g['dropped']['n']}) |")
        for dim in DIMS:
            L += ["", f"**{dim} (all categories), codes with n ≥ 3:**", "", "| Code | Kept / n | Rate | 95% CI | Rule? |", "| --- | --- | --- | --- | --- |"]
            for code, x in sorted(s["by_dim"][dim]["all"].items(), key=lambda kv: -kv[1]["n"]):
                L.append(f"| `{code}` | {x['kept']} / {x['n']} | {x['rate']}% | {x['ci95'][0]}–{x['ci95'][1]} | {'yes' if x['rule_ok'] else 'n < 20'} |")
        if s["chart_features"]:
            L += ["", "**Chart features, share of kept vs dropped charts:**", "", "| Feature | Kept | Dropped |", "| --- | --- | --- |"]
            for f, x in sorted(s["chart_features"].items(), key=lambda kv: -(kv[1]["kept_share"] - kv[1]["dropped_share"])):
                L.append(f"| `{f}` | {x['kept_share']}% | {x['dropped_share']}% |")
        L += ["", "**Drop reasons:** " + ", ".join(f"{k} {n}" for k, n in s["drop_reasons"])]
    return "\n".join(L) + "\n"


def findings(all_stats, notes=""):
    """references/venue-findings.md for the skill: per venue and category, what was kept, with n and intervals."""
    def code_line(d, top=4):
        xs = sorted(d.items(), key=lambda kv: (-kv[1]["kept"], -kv[1]["n"]))[:top]
        return "; ".join(f"`{k}` {x['kept']}/{x['n']} kept ({x['rate']:.0f}%, CI {x['ci95'][0]:.0f}–{x['ci95'][1]:.0f}{'' if x['rule_ok'] else ', n < 20: hint'})" for k, x in xs) or "none with n ≥ 3"
    L = ["# Venue findings: MICCAI, ICCV, ICDAR", "",
         "Generated by `figure_collector_kit/build_venue_library.py` from the review labels (do not edit by hand; edit the notes file and rebuild).",
         "Query it with `python scripts/style_library.py venue --venue miccai --category method`.", "",
         "How to read it: each line says how many figures of that venue and kind used a choice and how many of those a reviewer kept as worth "
         "learning from, with a 95% Wilson interval. A choice is a rule only when n ≥ 20; below that it is a hint. Labels come from AI "
         "reviewers (agreement on the calibration subset is given below), not from people, and the keep verdict is a judgement of craft and "
         "of what a figure teaches, not of the paper. Text sizes are measured in the PDFs at printed size. The look is still the user's "
         "choice: offer these findings as options and evidence, never apply them silently.", ""]
    if notes: L += [notes.strip(), ""]
    ag = all_stats["agreement"]
    L += ["## The libraries", "", "| Venue | Papers | Years | Figures reviewed | Kept | Keep rate (95% CI) | Second-reviewer agreement on keep (kappa, n) |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for v, st in all_stats["venues"].items():
        o = st["overall"]; a = ag.get(v, {})
        L.append(f"| {v.upper()} | {st['papers']} | {', '.join(map(str, st['years']))} | {st['reviewed']} | {st['kept']} | {o['rate']}% ({o['ci95'][0]}–{o['ci95'][1]}) | "
                 + (f"{a['keep_agree_pct']}% (κ {a['keep_kappa']}, n {a['n']})" if a.get("n") else "not measured") + " |")
    L += ["", "Kept figures per kind (target 50):", "", "| Kind | " + " | ".join(v.upper() for v in all_stats["venues"]) + " |", "| --- |" + " --- |" * len(all_stats["venues"])]
    for c in list(CATEGORIES) + ["diagram"]:
        L.append(f"| {c} | " + " | ".join(f"{s['by_category'][c]['kept']} of {s['by_category'][c]['n']}" for s in all_stats["venues"].values()) + " |")
    for v, st in list(all_stats["venues"].items()) + ([("all three pooled", all_stats["pooled"])] if "pooled" in all_stats else []):
        L += ["", f"## {v.upper() if v != 'all three pooled' else 'All three venues pooled (for any other venue)'}", ""]
        m = st["measured"]
        L.append(f"Printed text inside kept figures: typical size median {m['font_med']['kept']['median']} pt (p10 {m['font_med']['kept']['p10']}, p90 {m['font_med']['kept']['p90']}); "
                 f"smallest text median {m['font_min']['kept']['median']} pt (p10 {m['font_min']['kept']['p10']}); dropped figures: smallest text median {m['font_min']['dropped']['median']} pt. "
                 f"Width: median {m['width_frac']['kept']['median']} of the text width.")
        L.append("Why figures were dropped: " + ", ".join(f"{k} {n}" for k, n in st["drop_reasons"][:6]) + ".")
        for c in CATEGORIES:
            x = st["by_category"][c]
            if not x["n"]: continue
            mc = st["measured_by_category"][c]
            L += ["", f"**{c}**: {x['kept']} kept of {x['n']} ({x['rate']}%, CI {x['ci95'][0]}–{x['ci95'][1]}); typical text {mc['font_med']['median']} pt, "
                  f"smallest {mc['font_min']['median']} pt, width {mc['width_frac']['median']} of the text width (kept, n {mc['font_med']['n']})."]
            for dim in DIMS:
                L.append(f"- {dim}: " + code_line(st["by_dim"][dim][c]))
        if st.get("chart_features"):
            feats = sorted(st["chart_features"].items(), key=lambda kv: -(kv[1]["kept_share"] - kv[1]["dropped_share"]))
            n0 = next(iter(st["chart_features"].values()))
            L += ["", f"Chart features, share of kept ({n0['n_kept']}) vs dropped ({n0['n_dropped']}) figures with charts: "
                  + "; ".join(f"`{k}` {x['kept_share']:.0f}% vs {x['dropped_share']:.0f}%" for k, x in feats) + "."]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("root"); ap.add_argument("--skill")
    ap.add_argument("--data", help="also write <data>/venue_library/<venue>/labels.csv (every reviewed figure, no captions) and the stats")
    a = ap.parse_args(); root = Path(a.root)
    valid = valid_codes((root / "review" / "TAXONOMY.md").read_text(encoding="utf-8"))
    all_stats = {"min_n_for_rule": MIN_N, "categories": CATEGORIES, "venues": {}, "agreement": {}}
    kept_rows, pooled = [], []
    for v in VENUES:
        base = root / v
        if not (base / "index.csv").exists(): continue
        rows, cal = build_venue(base, valid)
        if not rows: continue
        fields = list(rows[0])
        with open(base / "labels.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
        all_stats["venues"][v] = stats_for(rows)
        all_stats["agreement"][v] = agreement(rows, cal)
        kept_sheets(base, rows)
        kept_rows += [r for r in rows if r["keep"]]
        pooled += rows
    if pooled: all_stats["pooled"] = stats_for(pooled)    # all three venues together: the fallback for other venues
    (root / "venue_stats.json").write_text(json.dumps(all_stats, indent=1, ensure_ascii=False), encoding="utf-8")
    (root / "REPORT.md").write_text(report(all_stats), encoding="utf-8")
    if a.skill:
        lib = Path(a.skill) / "assets" / "library"; lib.mkdir(parents=True, exist_ok=True)
        cols = ["fid", "venue", "year", "pid", "label", "title", "licence", "category", "type", "type_secondary", "quality", "craft", "teaches",
                "lesson", "design", "layout", "layout_secondary", "colour", "temperature", "palette_note", "chart_kinds", "chart_style",
                "width_frac", "font_min", "font_med", "vec_colours"]
        with open(lib / "venue_figures.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols + ["source"], extrasaction="ignore"); w.writeheader()
            for r in kept_rows: w.writerow(dict(r, source=f"https://arxiv.org/abs/{r['pid']}"))
        (lib / "venue_stats.json").write_text(json.dumps(all_stats, indent=1, ensure_ascii=False), encoding="utf-8")
        notes = (root / "FINDINGS_NOTES.md").read_text(encoding="utf-8") if (root / "FINDINGS_NOTES.md").exists() else ""
        (Path(a.skill) / "references" / "venue-findings.md").write_text(findings(all_stats, notes), encoding="utf-8")
    if a.data:
        out = Path(a.data) / "venue_library"; out.mkdir(parents=True, exist_ok=True)
        drop = {"caption", "file", "lesson_raw"}                    # captions are the papers' text: not redistributed
        for v in all_stats["venues"]:
            rows = list(csv.DictReader(open(root / v / "labels.csv", encoding="utf-8")))
            fields = [k for k in rows[0] if k not in drop] + ["source"]
            (out / v).mkdir(exist_ok=True)
            with open(out / v / "labels.csv", "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore"); w.writeheader()
                for r in rows: w.writerow(dict(r, source=f"https://arxiv.org/abs/{r['pid']}"))
        (out / "venue_stats.json").write_text(json.dumps(all_stats, indent=1, ensure_ascii=False), encoding="utf-8")
        (out / "REPORT.md").write_text(report(all_stats), encoding="utf-8")
    print((root / "REPORT.md").read_text()[:1500])


if __name__ == "__main__":
    main()
