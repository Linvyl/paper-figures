"""Automatic checks on a built diagram. Reads the .drawio file, because it lists every shape with its geometry and text.
Usage: python lint_figure.py figure.drawio [--width-in 5.5] [--venue nature|ieee|generic] [--min-pt 6] [--out figure_lint.txt]

Checks
  1. smallest text size at the print width (--width-in = the width the figure will have in the paper); with --venue, the
     venue's minimum and maximum from venues.json (Nature 5-7 pt, IEEE about 9-10 pt; panel tags may reach the tag size)
  2. text wider or taller than the box that holds it
  3. two text labels on top of each other
  4. a text label crossing the border of a framed shape, sitting half on a filled shape (bar, swatch, image), or hidden under a later one
  5. an arrowhead that ends underneath a filled shape drawn later, or a line drawn through a text label
  6. anything outside the canvas
Text widths are measured in each label's own font family (Arial/Helvetica or Times) when the font file is found, otherwise estimated, so treat "wider than its box" within a few percent as a prompt to look, not as proof.
The script never fails the build; it prints findings and writes them to a file. Looking at the render is still required."""
import argparse, glob, html, json, re
from pathlib import Path
from lxml import etree

SANS = ("arial", "helvetica", "liberation sans", "dejavu sans", "sans")
def _font_files(family, bold):
    """Font files to try for a family: the sans list for Arial/Helvetica-like faces, the serif list otherwise."""
    B = bold
    if any(k in (family or "").lower() for k in SANS):
        return ["/System/Library/Fonts/Supplemental/Arial%s.ttf" % (" Bold" if B else ""), "/Library/Fonts/Arial%s.ttf" % (" Bold" if B else ""),
                "C:/Windows/Fonts/arial%s.ttf" % ("bd" if B else ""), "/usr/share/fonts/truetype/msttcorefonts/Arial%s.ttf" % ("_Bold" if B else ""),
                "/usr/share/fonts/truetype/liberation*/LiberationSans-%s.ttf" % ("Bold" if B else "Regular"),
                "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if B else "")]
    return ["/usr/share/fonts/truetype/liberation*/LiberationSerif-%s.ttf" % ("Bold" if B else "Regular"),
            "/usr/share/fonts/**/Times*New*Roman*%s*.ttf" % ("Bold" if B else ""), "/Library/Fonts/Times New Roman%s.ttf" % (" Bold" if B else ""),
            "/System/Library/Fonts/Supplemental/Times New Roman%s.ttf" % (" Bold" if B else ""),
            "C:/Windows/Fonts/times%s.ttf" % ("bd" if B else ""), "/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf" % ("-Bold" if B else "")]

def _font(size, bold=False, family="Times New Roman"):
    try:
        from PIL import ImageFont
        for p in _font_files(family, bold):
            for f in glob.glob(p, recursive=True):
                return ImageFont.truetype(f, max(int(round(size * 8)), 8)), 8.0
    except Exception:
        pass
    return None, 1.0

_cache = {}
def text_width(s, size, bold=False, family="Times New Roman"):
    """Width in pt of s in the label's own font family; falls back to 0.5 em per character (0.55 for sans) when no font file is found."""
    key = (round(size, 1), bold, family)
    if key not in _cache: _cache[key] = _font(size, bold, family)
    f, k = _cache[key]
    if f is None: return (0.55 if any(x in family.lower() for x in SANS) else 0.5) * size * len(s)
    return f.getlength(s) / k

TOK = re.compile(r"<[^>]+>|[^<]+")
def measure(value, size, family="Arial"):
    """(width, height, plain text) of an html label in its font family; sub/superscripts count at 70 % size; <font face> spans (math) switch family."""
    lines = re.split(r"<br\s*/?>", value); wmax = 0; plain = []
    for ln in lines:
        w = 0; sub = 0; bold = 0; txt = ""; fam = [family]
        for t in TOK.findall(ln):
            if t.startswith("<"):
                tag = t.strip("</>").split()[0].lower() if t.strip("</>") else ""
                closing = t.startswith("</")
                if tag in ("sub", "sup"): sub = 0 if closing else 1
                if tag == "b": bold = 0 if closing else 1
                if tag == "font":
                    if closing: fam = fam[:-1] or [family]
                    else:
                        m = re.search(r'face="([^"]+)"', t); fam.append(m.group(1) if m else fam[-1])
            else:
                s = html.unescape(t).replace("\xa0", " "); txt += s
                w += text_width(s, size * (0.7 if sub else 1), bool(bold), fam[-1])
        wmax = max(wmax, w); plain.append(txt)
    return wmax, len(lines) * size * 1.2, " ".join(plain).strip()

def style(c): return dict(p.split("=", 1) if "=" in p else (p, "1") for p in (c.get("style") or "").split(";") if p)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("drawio"); ap.add_argument("--width-in", type=float, default=None)
    ap.add_argument("--min-pt", type=float, default=None); ap.add_argument("--out", default=None); ap.add_argument("--page", type=int, default=0)
    ap.add_argument("--venue", default=None, help="name in venues.json: sets the minimum and maximum text size in print")
    a = ap.parse_args()
    ven = json.loads((Path(__file__).parent / "venues.json").read_text())[a.venue] if a.venue else {}
    if a.min_pt is None: a.min_pt = float(ven.get("min_pt") or 6.0)
    max_pt = ven.get("max_pt"); tag_pt = (ven.get("panel_tag") or {}).get("pt") or max_pt
    dg = etree.parse(a.drawio).findall("diagram")[a.page]; model = dg.find(".//mxGraphModel")
    W, H = float(model.get("pageWidth")), float(model.get("pageHeight"))
    cells = list(dg.iter("mxCell")); byid = {c.get("id"): c for c in cells}
    def geo(c):
        g = c.find("mxGeometry"); x, y, w, h = (float(g.get(k, 0)) for k in ("x", "y", "width", "height"))
        p = byid.get(c.get("parent"))
        if p is not None and p.get("vertex"): px, py, _, _ = geo(p); x += px; y += py
        return x, y, w, h
    shapes = []; texts = []; edges = []; paths = []; headed = []; order = {}
    for i, c in enumerate(cells):
        order[c.get("id")] = i; s = style(c)
        if c.get("vertex"):
            if "group" in s: continue
            x, y, w, h = geo(c); filled = s.get("fillColor", "none") != "none" or "image" in s; stroked = s.get("strokeColor", "none") != "none"
            rot = float(s.get("rotation", 0) or 0); v = c.get("value") or ""
            sh = dict(id=c.get("id"), x=x, y=y, w=w, h=h, filled=filled, stroked=stroked, dashed="dashed" in s, i=i, rot=rot)
            shapes.append(sh)
            if v.strip():
                z = float(s.get("fontSize", 12)); tw, thh, plain = measure(v, z, s.get("fontFamily", "Arial")); al = s.get("align", "center")
                if rot: tw, thh = thh, tw
                tx = x + (w - tw) / 2 if al == "center" else (x if al == "left" else x + w - tw)
                texts.append(dict(id=c.get("id"), text=plain, size=z, box=(tx, y + (h - thh) / 2, tx + tw, y + (h + thh) / 2), tw=tw, th=thh, host=sh, plain=not (filled or stroked), rot=rot))
        elif c.get("edge"):
            g = c.find("mxGeometry"); pts = {p.get("as"): (float(p.get("x")), float(p.get("y"))) for p in g.findall("mxPoint")}
            arr = g.find("Array"); via = [(float(p.get("x")), float(p.get("y"))) for p in arr.findall("mxPoint")] if arr is not None else []
            if "sourcePoint" in pts and "targetPoint" in pts: paths.append([pts["sourcePoint"]] + via + [pts["targetPoint"]])
            if "sourcePoint" in pts and "targetPoint" in pts and "endArrow=none" not in (c.get("style") or ""): headed.append([pts["sourcePoint"]] + via + [pts["targetPoint"]])
            if "endArrow=none" not in (c.get("style") or "") and "targetPoint" in pts:
                edges.append(dict(id=c.get("id"), end=pts["targetPoint"], target=c.get("target"), i=i))
    out = []; add = out.append
    # 1. text size at print width
    if texts:
        zmin = min(t["size"] for t in texts)
        if a.width_in:
            k = a.width_in * 72 / W; small = sorted((t for t in texts if t["size"] * k < a.min_pt - 1e-6), key=lambda t: t["size"])
            add(f"[size] canvas {W:.0f} pt wide, printed at {a.width_in} in: scale {k:.3f}; smallest text {zmin:g} pt on canvas = {zmin * k:.1f} pt in print")
            widest = (ven.get("widths_in") or {}).get("double")
            if widest and a.width_in > widest + 0.05:
                add(f"[venue] WARNING printed width {a.width_in} in is wider than the widest {a.venue} figure ({widest} in): build at {widest} in or less")
            if small:
                add(f"[size] WARNING {len(small)} label(s) below {a.min_pt:g} pt in print; to reach {a.min_pt:g} pt a label needs at least {a.min_pt / k:.1f} pt on this canvas")
                for t in small[:12]: add(f"         {t['size'] * k:.1f} pt  '{t['text'][:50]}'")
            else: add(f"[size] ok: every label is at least {a.min_pt:g} pt in print")
            if max_pt:
                is_tag = lambda t: re.fullmatch(r"\(?[A-Za-z]\)?", t["text"] or "") is not None
                big = sorted((t for t in texts if t["size"] * k > (tag_pt if is_tag(t) else max_pt) + 0.05), key=lambda t: -t["size"])
                if big:
                    add(f"[venue] {len(big)} label(s) above the {a.venue} maximum of {max_pt:g} pt in print (panel tags up to {tag_pt:g} pt); "
                        f"if the user asked for larger text, keep it and tell them the cost once")
                    for t in big[:12]: add(f"         {t['size'] * k:.1f} pt  '{t['text'][:50]}'")
                else: add(f"[venue] ok: no label above the {a.venue} maximum of {max_pt:g} pt")
        else:
            add(f"[size] smallest text is {zmin:g} pt on a {W:.0f} pt canvas. Pass --width-in to get the size in print (a 5.5 in text width gives {zmin * 5.5 * 72 / W:.1f} pt)")
    # 2. text vs its own box
    for t in texts:
        h = t["host"]
        if (h["filled"] or h["stroked"]) and not t["rot"]:
            if t["tw"] > h["w"] - 2: add(f"[overflow] text about {t['tw']:.0f} pt wide in a {h['w']:.0f} pt box: '{t['text'][:50]}'")
            if t["th"] > h["h"] + 1: add(f"[overflow] text about {t['th']:.0f} pt tall in a {h['h']:.0f} pt box: '{t['text'][:50]}'")
    # 3. labels on top of each other
    def inter(p, q, m=0.5): return min(p[2], q[2]) - max(p[0], q[0]) > m and min(p[3], q[3]) - max(p[1], q[1]) > m
    def area(p): return max(p[2] - p[0], 0) * max(p[3] - p[1], 0)
    for i, p in enumerate(texts):
        for q in texts[i + 1:]:
            if inter(p["box"], q["box"], 1.5):
                ov = (min(p["box"][2], q["box"][2]) - max(p["box"][0], q["box"][0])) * (min(p["box"][3], q["box"][3]) - max(p["box"][1], q["box"][1]))
                if ov > 0.12 * min(area(p["box"]), area(q["box"])): add(f"[overlap] labels overlap: '{p['text'][:36]}' and '{q['text'][:36]}'")
    # 4. plain label crossing a framed shape's border
    for t in texts:
        if not t["plain"]: continue
        b = t["box"]
        for s in shapes:
            if s["id"] == t["id"] or not s["stroked"] or s["rot"]: continue
            r = (s["x"], s["y"], s["x"] + s["w"], s["y"] + s["h"])
            if inter(b, r, 1.0):
                inside = b[0] >= r[0] - 0.5 and b[1] >= r[1] - 0.5 and b[2] <= r[2] + 0.5 and b[3] <= r[3] + 0.5
                contains = r[0] >= b[0] and r[1] >= b[1] and r[2] <= b[2] and r[3] <= b[3]
                if not inside and not contains: add(f"[border] label '{t['text'][:40]}' crosses the edge of a framed shape at ({s['x']:.0f}, {s['y']:.0f})")
    # 4b. plain label half on a filled shape without a frame (a bar, a swatch, an image), or under a shape drawn after it
    for t in texts:
        if not t["plain"] or t["rot"]: continue
        b = t["box"]
        for s in shapes:
            if s["id"] == t["id"] or not s["filled"] or s["rot"]: continue
            r = (s["x"], s["y"], s["x"] + s["w"], s["y"] + s["h"])
            if not inter(b, r, 1.0): continue
            inside = b[0] >= r[0] - 0.5 and b[1] >= r[1] - 0.5 and b[2] <= r[2] + 0.5 and b[3] <= r[3] + 0.5
            if s["i"] > t["host"]["i"]:
                add(f"[hidden] label '{t['text'][:40]}' lies under a filled shape drawn after it at ({s['x']:.0f}, {s['y']:.0f})")
            elif not inside and not s["stroked"]:
                ov = (min(b[2], r[2]) - max(b[0], r[0])) * (min(b[3], r[3]) - max(b[1], r[1]))
                if ov > 0.08 * area(b): add(f"[edge] label '{t['text'][:40]}' sits half on a filled shape at ({s['x']:.0f}, {s['y']:.0f}): move it fully on or fully off")
    # 5. arrowhead under a later filled shape
    for e in edges:
        x, y = e["end"]
        for s in shapes:
            if s["filled"] and s["i"] > e["i"] and s["id"] != e["target"] and s["x"] + 1.5 < x < s["x"] + s["w"] - 1.5 and s["y"] + 1.5 < y < s["y"] + s["h"] - 1.5:
                add(f"[hidden] an arrowhead at ({x:.0f}, {y:.0f}) ends under a filled shape drawn after it"); break
    # 5b. a line or arrow drawn through a text label
    def seg_hits(p, q, r):
        (x0, y0), (x1, y1) = p, q
        if max(x0, x1) < r[0] or min(x0, x1) > r[2] or max(y0, y1) < r[1] or min(y0, y1) > r[3]: return False
        for k in range(1, 20):
            x = x0 + (x1 - x0) * k / 20; y = y0 + (y1 - y0) * k / 20
            if r[0] < x < r[2] and r[1] < y < r[3]: return True
        return False
    seen = set()
    for pth in paths:
        if len(pth) > 12: continue          # sampled curves and signal traces are not arrows
        for t in texts:
            if not t["plain"] or t["id"] in seen: continue
            b = t["box"]; r = (b[0] + 1, b[1] + 2, b[2] - 1, b[3] - 2)
            if r[2] <= r[0] or r[3] <= r[1]: continue
            if any(seg_hits(pth[k], pth[k + 1], r) for k in range(len(pth) - 1)):
                seen.add(t["id"]); add(f"[cross] a line passes through the label '{t['text'][:40]}'")
    # 5c. connector discipline: arrows run horizontally or vertically (elbows), not on a slant
    nd = 0
    for pth in headed:
        for (x0, y0), (x1, y1) in zip(pth, pth[1:]):
            if abs(x1 - x0) > 2 and abs(y1 - y0) > 2: nd += 1; break
    if nd: add(f"[diagonal] {nd} arrow(s) have a slanted segment; route with right-angle elbows unless the slant carries meaning (a zoom guide, a geometric relation)")
    # 5d. density: a figure with many labelled blocks usually reads better as overview plus detail
    nodes = len({t["text"] for t in texts if not t["plain"]})   # repeated placeholders count once
    if nodes > 14 or len(edges) > 18: add(f"[density] {nodes} labelled blocks and {len(edges)} arrows; above about 14 blocks or 18 arrows consider merging blocks that always travel together, or an overview figure plus a detail figure")
    # 6. off canvas
    for s in shapes:
        if s["x"] < -0.1 or s["y"] < -0.1 or s["x"] + s["w"] > W + 0.1 or s["y"] + s["h"] > H + 0.1: add(f"[canvas] a shape at ({s['x']:.0f}, {s['y']:.0f}) lies outside the {W:.0f} x {H:.0f} canvas")
    for t in texts:
        b = t["box"]
        if t["plain"] and (b[0] < -1 or b[2] > W + 1): add(f"[canvas] label '{t['text'][:40]}' runs past the canvas edge")
    n = sum(1 for l in out if l.startswith("[") and (not (l.startswith("[size]") or l.startswith("[venue] ok")) or "WARNING" in l))
    out.append(f"lint: {len(texts)} labels, {len(shapes)} shapes, {len(edges)} arrows checked; {n} finding(s)")
    rep = "\n".join(out); print(rep)
    if a.out: open(a.out, "w").write(rep + "\n")

if __name__ == "__main__":
    main()
