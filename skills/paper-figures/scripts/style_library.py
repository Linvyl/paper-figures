"""Look up the style library: what published medical-AI figures of a given kind look like, and which choices were kept.
The library is 1,773 CC BY figures from Nature-family and IEEE journals, reviewed and labelled by figure type, design,
layout, colour, chart kind and chart style (references/figure-taxonomy.md); 228 were kept as worth learning from.
Only the labels ship with the skill (assets/library). The images stay outside; pass --images DIR to point at them.

  python style_library.py cards  --type M [--tier nature-flagship] [--n 6]   style cards for a kind of figure
  python style_library.py rates  --type M --dim colour [--tier ...]            keep rate of every code in one dimension
  python style_library.py charts [--dim chart_style|chart_kinds]               chart collection: share of kept vs dropped
  python style_library.py show   F0120 [F0007 ...] [--images DIR]              one figure: labels, lesson, source, credit line
  python style_library.py venue  --venue miccai --category method [--examples 4]   a venue's own findings (MICCAI, ICCV,
                                 ICDAR, or all three pooled for any other venue): rules, measured sizes, keep rates, cards
DIR is the folder that holds figure_library/ and figure_library_charts/ (the collector kit's output), if the user has it.

Types: M method, S study, C concept/teaser, Q qualitative, D data chart, ALL. Tiers: nature-flagship, nature-portfolio,
ieee-transactions, ieee-other, sci-rep, ALL. Dimensions: type, design, layout, colour, chart_kinds, chart_style.

Use the cards when the user has no reference of their own (references/intake-ask-first.md): they are offered, never
applied silently. Learn traits, never copy a figure: do not redraw a library figure or reuse its layout as a template."""
import argparse, collections, csv, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIB = HERE.parent / "assets" / "library"
TAX = HERE.parent / "references" / "figure-taxonomy.md"


def descriptions():
    d = {}
    for line in TAX.read_text().splitlines():
        m = re.match(r"\s*- `([a-z]+\.[a-z_]+|[A-Z]\.[a-z_]+|hybrid)` (.+)", line)
        if m: d[m.group(1)] = m.group(2).strip()
        for code, text in re.findall(r"`([a-z]+\.[a-z_]+)` \(([^)]+)\)", line):
            d.setdefault(code, text)
    d.update({"dens.sparse": "few marks, lots of air", "dens.balanced": "balanced density", "dens.packed": "many small panels, tiny text",
              "axes.grid_light": "light background grid", "enc.categorical": "one colour per category", "enc.hatching": "hatching patterns",
              "enc.marker_shape": "marker shape carries a category"})
    return d


def kept():
    return list(csv.DictReader(open(LIB / "kept_figures.csv", newline="")))


def stats():
    return json.loads((LIB / "stats.json").read_text())


def rate(st, tg, tier, dim, code):
    a, k = st["counts"].get(f"{tg}|{tier}|{dim}", {}).get(code, [0, 0])
    return a, k


def cmd_cards(a):
    st, D, rows = stats(), descriptions(), kept()
    rows = [r for r in rows if (a.type == "ALL" or r["type"].startswith(a.type + ".")) and (a.tier == "ALL" or r["tier"] == a.tier)]
    if not rows: sys.exit("no kept figures for this type and tier; try --tier ALL")
    allr, allk = rate(st, a.type, a.tier, "all", "all")
    print(f"{a.type} figures, tier {a.tier}: {allk} kept of {allr} reviewed ({100 * allk / max(allr, 1):.0f}%).\n")
    combos = collections.Counter((r["design"], r["colour"]) for r in rows)
    def score(item):   # kept figures, weighted by how often that design and that colour scheme were kept at all
        (des, col), n = item
        da, dk = rate(st, a.type, a.tier, "design", des); ca, ck = rate(st, a.type, a.tier, "colour", col)
        return n * (dk / max(da, 1) + ck / max(ca, 1)) / 2 + 0.01 * n
    for i, ((des, col), n) in enumerate(sorted(combos.items(), key=score, reverse=True)[:a.n], 1):
        ex = sorted((r for r in rows if r["design"] == des and r["colour"] == col), key=lambda r: -int(r["quality"]))
        lay = collections.Counter(r["layout"] for r in ex).most_common(2)
        da, dk = rate(st, a.type, a.tier, "design", des); ca, ck = rate(st, a.type, a.tier, "colour", col)
        print(f"Card {i}: {des} + {col}   ({n} kept figures)")
        print(f"  look:    {D.get(des, des)}; {D.get(col, col)}")
        print("  layouts: " + ", ".join(f"{l} ({c})" for l, c in lay))
        print(f"  evidence: design kept {dk}/{da} ({100 * dk / max(da, 1):.0f}%), colour kept {ck}/{ca} ({100 * ck / max(ca, 1):.0f}%)")
        for r in ex[:3]:
            print(f"  e.g. {r['fid']} (q{r['quality']}, {r['journal']} {r['label']}): {r['lesson']}")
        print()
    print("Show a card's examples with: python style_library.py show FID ... --images DIR (credit line included).")


def cmd_rates(a):
    st, D = stats(), descriptions()
    c = st["counts"].get(f"{a.type}|{a.tier}|{a.dim}", {})
    print(f"| {a.dim} | meaning | reviewed | kept | keep rate |\n| --- | --- | --- | --- | --- |")
    for code, (n, k) in sorted(c.items(), key=lambda kv: -kv[1][0]):
        if n >= a.min: print(f"| `{code}` | {D.get(code, code.split('.')[-1].replace('_', ' '))[:60]} | {n} | {k} | {100 * k / n:.0f}% |")
    print(f"\nCodes seen fewer than {a.min} times are left out. Rates rest on AI labels, not yet checked by a person.")


def cmd_charts(a):
    st, D = stats(), descriptions()
    c = st["counts"].get(f"CH|{a.tier}|{a.dim}", {}); allr, allk = rate(st, "CH", a.tier, "all", "all")
    if not allr: sys.exit("the chart collection has Nat Med and Nat Biomed Eng only: use --tier ALL or nature-flagship")
    print(f"Chart collection (Nat Med, Nat Biomed Eng), tier {a.tier}: {allk} kept, {allr - allk} dropped.\n\n| feature | meaning | share of kept | share of dropped |\n| --- | --- | --- | --- |")
    for code, (n, k) in sorted(c.items(), key=lambda kv: -(kv[1][1] / max(allk, 1) - (kv[1][0] - kv[1][1]) / max(allr - allk, 1))):
        print(f"| `{code}` | {D.get(code, code.split('.')[-1].replace('_', ' '))[:50]} | {100 * k / max(allk, 1):.0f}% | {100 * (n - k) / max(allr - allk, 1):.0f}% |")


def short(text, n=42):
    """A description cut at a word boundary."""
    text = re.split(r"[;(]", text)[0].strip()
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + "..."


VCATS = ["teaser", "motivation", "method", "architecture", "qualitative", "chart", "dataset", "other", "diagram"]
VDIAGRAM = ["teaser", "motivation", "method", "architecture"]


def cmd_venue(a):
    """Findings from the venue libraries (assets/library/venue_stats.json and venue_figures.csv)."""
    vs = json.loads((LIB / "venue_stats.json").read_text())
    D = descriptions(); D.update(vs.get("descriptions", {}))
    pooled = a.venue == "all"
    st = vs.get("pooled") if pooled else vs["venues"].get(a.venue)
    if not st: sys.exit(f"no library for {a.venue}; libraries: {', '.join(vs['venues'])}; use --venue all for any other venue")
    cats = VDIAGRAM if a.category == "diagram" else [a.category] if a.category != "all" else VCATS[:-1]
    rows = [r for r in csv.DictReader(open(LIB / "venue_figures.csv", newline="", encoding="utf-8"))
            if (pooled or r["venue"] == a.venue) and r["category"] in cats]
    name = "MICCAI + ICCV + ICDAR pooled (use for venues without a library of their own)" if pooled else a.venue.upper()
    ven = json.loads((HERE / "venues.json").read_text()).get(a.venue, {})
    print(f"# {name}: {a.category} figures\n")
    if ven:
        print(f"Rules ({ven.get('checked', '')}): {ven['notes']}\n")
    c = st["by_category"].get(a.category) or st["overall"]
    print(f"Reviewed {c['n']}, kept {c['kept']} ({c['rate']}%, 95% CI {c['ci95'][0]}-{c['ci95'][1]})."
          + ("" if c["n"] >= vs["min_n_for_rule"] else f" Fewer than {vs['min_n_for_rule']} figures: treat everything below as hints, not rules."))
    mbc = st.get("measured_by_category", {})
    m = mbc[a.category] if a.category in mbc else {k: g["kept"] for k, g in st["measured"].items()}
    if m:
        f = m.get("font_med") or {}; fm = m.get("font_min") or {}; w = m.get("width_frac") or {}
        print(f"Kept figures, measured in the PDFs (printed size): typical text {f.get('median')} pt (p10 {f.get('p10')}, p90 {f.get('p90')}); "
              f"smallest text median {fm.get('median')} pt (p10 {fm.get('p10')}); width {w.get('median')} of the text width (n {f.get('n')}).")
    key = a.category if a.category in st["by_dim"]["design"] else "all"
    print()
    for dim in ("design", "layout", "colour"):
        codes = sorted(st["by_dim"][dim][key].items(), key=lambda kv: (-kv[1]["kept"], -kv[1]["n"]))[:5]
        if not codes: continue
        print(f"{dim}: " + "; ".join(f"`{k}` ({short(D.get(k, k))}) kept {x['kept']}/{x['n']} ({x['rate']:.0f}%, CI {x['ci95'][0]:.0f}-{x['ci95'][1]:.0f}"
                                     + ("" if x["rule_ok"] else ", hint") + ")" for k, x in codes))
    if a.category in ("chart", "all") and st.get("chart_features"):
        feats = sorted(st["chart_features"].items(), key=lambda kv: -(kv[1]["kept_share"] - kv[1]["dropped_share"]))
        print("\nchart features, share of kept vs dropped charts: " + "; ".join(f"`{k}` {x['kept_share']:.0f}% vs {x['dropped_share']:.0f}%" for k, x in feats[:4])
              + " ... " + "; ".join(f"`{k}` {x['kept_share']:.0f}% vs {x['dropped_share']:.0f}%" for k, x in feats[-3:]))
    if st.get("drop_reasons"):
        print("\nwhy figures were dropped (all categories): " + ", ".join(f"{k} {n}" for k, n in st["drop_reasons"][:6]))
    if len(rows) < 20:
        allrows = list(csv.DictReader(open(LIB / "venue_figures.csv", newline="", encoding="utf-8")))
        wider = ([r for r in allrows if (pooled or r["venue"] == a.venue) and r["category"] in VDIAGRAM] if a.category in VDIAGRAM
                 else [r for r in allrows if r["category"] in cats])
        if len(wider) > len(rows):
            print(f"\nOnly {len(rows)} kept figures of this kind here: the cards below also use "
                  + ("every diagram kind of this venue" if a.category in VDIAGRAM else "this kind in all three venues") + f" ({len(wider)} kept). Say so when you offer them.")
            rows = wider
    if not rows:
        print("\nNo kept figures in this category."); return
    combos = collections.Counter((r["design"], r["colour"]) for r in rows)
    print(f"\n## Style cards ({len(rows)} kept figures)\n")
    for i, ((des, col), n) in enumerate(combos.most_common(a.n), 1):
        ex = sorted((r for r in rows if r["design"] == des and r["colour"] == col), key=lambda r: (-int(r["craft"] or 0), -int(r["quality"] or 0)))
        lay = collections.Counter(r["layout"] for r in ex).most_common(2)
        print(f"Card {i}: {D.get(des, des)}; {D.get(col, col)}  ({n} kept)")
        print("  layouts: " + ", ".join(f"{short(D.get(l, l))} ({k})" for l, k in lay))
        for r in ex[:2]:
            print(f"  e.g. {r['fid']} ({r['venue'].upper()} {r['year']} {r['label']}, craft {r['craft']}): {r['lesson']}")
    if a.examples:
        print("\n## Best examples (look at them on arXiv; learn the traits, do not copy)\n")
        for r in sorted(rows, key=lambda r: (-int(r["craft"] or 0), -int(r["quality"] or 0)))[:a.examples]:
            print(f"- {r['fid']}: {r['label']} of \"{r['title']}\" ({r['venue'].upper()} {r['year']}), {r['source']}. {r['lesson']}")


def cmd_show(a):
    rows = {r["fid"]: r for r in kept()}
    for fid in a.fids:
        r = rows.get(fid)
        if not r: print(f"{fid}: not among the kept figures"); continue
        print(f"{fid}  q{r['quality']}  {r['journal']} {r['year']} {r['label']}  [{r['tier']}]")
        for k in ("type", "design", "layout", "colour", "chart_kinds", "chart_style"):
            if r[k]: print(f"  {k}: {r[k]}")
        print(f"  lesson: {r['lesson']}\n  palette: {r['palette']}  ({r['palette_note']})")
        print(f"  credit: Figure from \"{r['title']}\", {r['journal']} {r['year']}, {r['source']}, licensed {r['licence']}.")
        if r["third_party"]: print("  note: the caption says part of this figure comes from another source; do not show it as a thumbnail")
        if a.images:
            img = Path(a.images) / r["library"] / "images" / r["file"]
            print("  image: " + (str(img) if img.exists() else f"not found: {img}"))
        print()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("cards"); p.add_argument("--type", default="M"); p.add_argument("--tier", default="ALL"); p.add_argument("--n", type=int, default=6)
    p = sp.add_parser("rates"); p.add_argument("--type", default="ALL"); p.add_argument("--tier", default="ALL"); p.add_argument("--dim", default="colour"); p.add_argument("--min", type=int, default=5)
    p = sp.add_parser("charts"); p.add_argument("--tier", default="ALL"); p.add_argument("--dim", default="chart_style", choices=["chart_style", "chart_kinds"])
    p = sp.add_parser("show"); p.add_argument("fids", nargs="+"); p.add_argument("--images", default=None)
    p = sp.add_parser("venue"); p.add_argument("--venue", default="all", choices=["miccai", "iccv", "icdar", "all"])
    p.add_argument("--category", default="all", choices=VCATS + ["all"]); p.add_argument("--n", type=int, default=5); p.add_argument("--examples", type=int, default=0)
    a = ap.parse_args()
    {"cards": cmd_cards, "rates": cmd_rates, "charts": cmd_charts, "show": cmd_show, "venue": cmd_venue}[a.cmd](a)


if __name__ == "__main__":
    main()
