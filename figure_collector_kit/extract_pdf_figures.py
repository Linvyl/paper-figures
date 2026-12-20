#!/usr/bin/env python3
"""Cut every captioned figure out of conference PDFs and measure it.

    python extract_pdf_figures.py venue_library/iccv

Reads papers.csv and pdf/ in the venue folder; writes images/<fid>.jpg and index.csv.

How a figure is found
  - A caption is a text block whose first line starts with "Fig. N." / "Figure N:" (LNCS and CVF styles).
  - The figure is the graphics (embedded images and clustered vector drawings) between the caption and the nearest
    text block above it that is not part of the figure, within the caption's column (two-column pages) or the full
    width (one-column pages, or a caption centred across both columns). Text inside the graphics (axis labels,
    block names) is added back to the crop.

What is measured (from the PDF itself, so sizes are the printed sizes)
  width_pt, height_pt, width_frac (of the page's text width), font_min/font_med (pt, vector text inside the figure),
  n_text, n_draw, n_img, vec_colours (distinct non-grey fill and stroke colours of vector drawings),
  white_frac, sat_mean, raster_colours (from the rendered crop).

Automatic triage (stage 1, before any human or AI review): crops that are too small, almost blank, or with no
graphics are marked in `auto_drop` and are not reviewed.
"""
import colorsys, csv, re, sys
from collections import Counter
from pathlib import Path
import fitz
from PIL import Image

CAP = re.compile(r"^\s*(Fig\.|Figure|FIGURE|Fig)\s*(\d+)\s*[.:|]")
TARGET_PX = 1400


def rect_union(rs):
    r = fitz.Rect(rs[0])
    for x in rs[1:]: r |= x
    return r


def graphics(page):
    out = []
    for info in page.get_image_info():
        r = fitz.Rect(info["bbox"])
        if r.width > 4 and r.height > 4: out.append(r)
    try:
        for r in page.cluster_drawings(x_tolerance=4, y_tolerance=4):
            r = fitz.Rect(r)
            if r.width > page.rect.width * 0.9 and r.height < 3: continue        # page rules
            if r.width < 2 and r.height < 2: continue
            out.append(r)
    except Exception:
        pass
    return out


def text_blocks(page):
    d = page.get_text("dict")
    out = []
    for b in d["blocks"]:
        if b.get("type") != 0: continue
        spans = [s for ln in b["lines"] for s in ln["spans"] if s["text"].strip()]
        if not spans: continue
        first = "".join(s["text"] for s in b["lines"][0]["spans"]).strip()
        lines = [(fitz.Rect(ln["bbox"]), "".join(sp["text"] for sp in ln["spans"]), max((sp["size"] for sp in ln["spans"]), default=0)) for ln in b["lines"]]
        out.append(dict(rect=fitz.Rect(b["bbox"]), first=first, spans=spans, lines=lines,
                        text=" ".join(" ".join(s["text"] for s in ln["spans"]) for ln in b["lines"])))
    return out


FRONT = re.compile(r"@|universit|institut|laborator|arxiv:|department|school of|college", re.I)


def is_para(b, bsize):
    """Body text: at least two lines of body-size text longer than 40 characters."""
    full = [lr for lr, lt, sz in b["lines"] if len(lt) > 40 and abs(sz - bsize) < 0.6]
    return len(full) >= 2


def body_size(doc):
    c = Counter()
    for pg in doc:
        for b in text_blocks(pg):
            for s in b["spans"]: c[round(s["size"], 1)] += len(s["text"])
    return c.most_common(1)[0][0] if c else 10.0


def text_width(doc):
    """x-extent of body text: 5th and 95th percentile of block edges over the document."""
    xs0, xs1 = [], []
    for pg in doc:
        for b in text_blocks(pg):
            if len(b["text"]) > 200: xs0.append(b["rect"].x0); xs1.append(b["rect"].x1)
    if not xs0: return 0, doc[0].rect.width
    xs0.sort(); xs1.sort()
    return xs0[len(xs0) // 20], xs1[-len(xs1) // 20 - 1]


def header_line(doc):
    """Bottom of the running head (page number, authors, short title) if most pages have one, else 0."""
    ys = []
    for pg in doc:
        bl = sorted(text_blocks(pg), key=lambda b: b["rect"].y0)
        if bl and len(bl[0]["text"]) < 120 and bl[0]["rect"].y1 < pg.rect.height * 0.2: ys.append(bl[0]["rect"].y1)
    ys.sort()
    return ys[len(ys) // 2] if len(ys) >= max(2, doc.page_count // 2) else 0.0


def is_table(g, blocks, images):
    """A drawn table: one long text block fills the cluster and there is no raster image in it."""
    if any(g.intersects(i) for i in images): return False
    for b in blocks:
        r = b["rect"]
        x = r & g
        if len(b["text"]) > 80 and not x.is_empty and x.width * x.height >= 0.6 * g.width * g.height: return True
    return False


def raster_stats(img):
    s = img.convert("RGB"); s.thumbnail((240, 240))
    px = list(s.getdata()); n = len(px) or 1
    white = sum(1 for r, g, b in px if r > 242 and g > 242 and b > 242)
    sats, q = [], Counter()
    for r, g, b in px:
        if r > 242 and g > 242 and b > 242: continue
        h, l, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        sats.append(sat if 0.08 < l < 0.92 else 0)
        if sat > 0.18 and 0.12 < l < 0.9: q[(int(h * 12), int(l * 3))] += 1
    nonwhite = max(1, n - white)
    colours = sum(1 for v in q.values() if v / nonwhite > 0.01)
    return round(white / n, 3), round(sum(sats) / max(1, len(sats)), 3), colours


def vec_colours(page, region):
    seen = set()
    for d in page.get_drawings():
        if not fitz.Rect(d["rect"]).intersects(region): continue
        for c in (d.get("fill"), d.get("color")):
            if not c or len(c) != 3: continue
            r, g, b = c
            if max(c) - min(c) < 0.06: continue                                    # greys
            seen.add((round(r * 8), round(g * 8), round(b * 8)))
    return len(seen)


def extract(pdf, pid, venue, year, out_img):
    doc = fitz.open(pdf)
    if doc.page_count > 40: return []
    bsize = body_size(doc); tx0, tx1 = text_width(doc); tw = max(1.0, tx1 - tx0)
    rows, seen_nums = [], set()
    head_y = header_line(doc)
    for pno, page in enumerate(doc):
        mid = (tx0 + tx1) / 2
        blocks = text_blocks(page); gr = graphics(page)
        images = [fitz.Rect(i["bbox"]) for i in page.get_image_info()]
        tables = [g for g in gr if is_table(g, blocks, images)]
        gr = [g for g in gr if g not in tables]
        two_col = sum(1 for b in blocks if len(b["text"]) > 200 and b["rect"].width < tw * 0.6) >= 2
        for cb in blocks:
            m = CAP.match(cb["first"])
            if not m: continue
            num = int(m.group(2))
            if num in seen_nums: continue
            cap = cb["rect"]
            centred = abs((cap.x0 + cap.x1) / 2 - mid) < tw * 0.08
            side = cap.width < tw * 0.6 and not centred and any(                      # side-by-side figures (minipages)
                b is not cb and CAP.match(b["first"]) and abs(b["rect"].y0 - cap.y0) < 30 and b["rect"].width < tw * 0.6 for b in blocks)
            if side:
                span = (tx0 - 6, mid) if (cap.x0 + cap.x1) / 2 < mid else (mid, tx1 + 6)
            elif not two_col or cap.width > tw * 0.6 or (centred and cap.width < tw * 0.45 and any(g.width > tw * 0.6 and g.y1 <= cap.y0 + 4 for g in gr)):
                span = (tx0 - 6, tx1 + 6)
            elif (cap.x0 + cap.x1) / 2 < mid:
                span = (tx0 - 6, mid)
            else:
                span = (mid, tx1 + 6)
            if side: inside = lambda r, span=span: span[0] <= (r.x0 + r.x1) / 2 <= span[1]
            else: inside = lambda r, span=span: r.x1 > span[0] and r.x0 < span[1]
            # graphics above the caption; a cluster that runs past the caption is clipped at it
            gin = [fitz.Rect(g.x0, g.y0, g.x1, min(g.y1, cap.y0 - 1)) for g in gr
                   if inside(g) and g.y0 < cap.y0 - 4 and (g.y1 <= cap.y0 + 4 or g.y0 < cap.y0 - 20)]
            # top bound: nearest text block above the caption, in the span, that no graphic touches
            top = 0.0
            for b in blocks:
                r = b["rect"]
                if b is cb or not inside(r) or r.y1 > cap.y0 + 1: continue
                if head_y and r.y1 <= head_y + 1 and len(b["text"]) < 120:
                    top = max(top, r.y1); continue                                   # running head
                if CAP.match(b["first"]) or b["first"].startswith("Table"):
                    top = max(top, r.y1); continue                                   # another caption
                if any(r.intersects(g + (-2, -2, 2, 2)) for g in gin): continue
                if (CAP.match(b["first"]) or is_para(b, bsize) or FRONT.search(b["text"])
                        or max(s["size"] for s in b["spans"]) > bsize + 0.6 and len(b["text"]) > 3):
                    top = max(top, r.y1)
            for t in tables:                                                          # a drawn table above
                if inside(t) and t.y1 <= cap.y0: top = max(top, t.y1)
            gin = [fitz.Rect(g.x0, max(g.y0, top + 1), g.x1, g.y1) for g in gin if g.y1 > top + 6]
            # a table between a "Table N" caption and this figure: the table ends at the first vertical gap > 8 pt
            tcap = [b["rect"] for b in blocks if b["first"].startswith("Table") and inside(b["rect"]) and b["rect"].y1 < cap.y0]
            if tcap:
                ty = max(r.y1 for r in tcap)
                if ty >= top - 1:
                    els = sorted([g for g in gr if inside(g) and g.y0 >= ty - 1 and g.y0 < cap.y0]
                                 + [b["rect"] for b in blocks if inside(b["rect"]) and b["rect"].y0 >= ty - 1 and b["rect"].y1 <= cap.y0], key=lambda r: r.y0)
                    end, seen = ty, False
                    for e in els:
                        if seen and e.y0 - end > 8: break
                        end = max(end, e.y1); seen = True
                    top = max(top, end)
                    gin = [fitz.Rect(g.x0, max(g.y0, top + 1), g.x1, g.y1) for g in gin if g.y1 > top + 6]
            if not gin: continue
            reg = rect_union(gin)
            for b in blocks:                                                          # labels around the graphics
                r = b["rect"]
                if b is cb or r.y0 < top - 1 or r.y1 > cap.y0 + 1 or not inside(r): continue
                if is_para(b, bsize) or FRONT.search(b["text"]) or r.x1 < tx0 - 2 or r.x0 > tx1 + 2: continue   # paragraphs, emails, margin stamps
                if r.intersects(reg + (-14, -14, 14, 14)) and len(b["text"]) < 400: reg |= r
            reg = (reg + (-2, -2, 2, 2)) & page.rect
            reg.y1 = min(reg.y1, cap.y0 - 0.5)
            if reg.width < 60 or reg.height < 30: continue
            seen_nums.add(num)
            fid = f"{venue[:2].upper()}{pid.replace('.', '').replace('/', '')}_{num:02d}"
            zoom = max(1.0, min(5.0, TARGET_PX / reg.width))
            pix = page.get_pixmap(clip=reg, matrix=fitz.Matrix(zoom, zoom), alpha=False)
            fn = out_img / f"{fid}.jpg"
            img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            bb = Image.eval(img.convert("L"), lambda v: 255 if v < 245 else 0).getbbox()   # trim white margins
            if bb:
                m = int(3 * zoom); bb = (max(0, bb[0] - m), max(0, bb[1] - m), min(img.width, bb[2] + m), min(img.height, bb[3] + m))
                img = img.crop(bb)
                reg = fitz.Rect(reg.x0 + bb[0] / zoom, reg.y0 + bb[1] / zoom, reg.x0 + bb[2] / zoom, reg.y0 + bb[3] / zoom)
            img.save(fn, quality=88)
            sizes = [s["size"] for b in blocks for s in b["spans"] if b is not cb and fitz.Rect(s["bbox"]).intersects(reg)
                     and fitz.Rect(s["bbox"]).y1 <= cap.y0 + 1]
            sizes.sort()
            white, sat, rcols = raster_stats(img)
            n_draw = sum(1 for g in gin if g.width * g.height < reg.width * reg.height)
            auto = ""
            if white > 0.985: auto = "blank"
            elif reg.width < tw * 0.2: auto = "tiny"
            elif sum(1 for b in blocks if b is not cb and not CAP.match(b["first"]) for lr, lt, lsz in b["lines"]
                     if len(lt) > 40 and abs(lsz - bsize) < 0.6 and lr.width * lr.height > 0
                     and (lr & reg).width * (lr & reg).height > 0.6 * lr.width * lr.height) >= 2: auto = "body_text"
            for prev in rows:                                                         # two captions, one crop
                pr = fitz.Rect(prev["_reg"]) if prev["page"] == pno + 1 else None
                if pr is not None and (pr & reg).width * (pr & reg).height > 0.6 * min(pr.width * pr.height, reg.width * reg.height):
                    auto = "duplicate"; prev["auto_drop"] = prev["auto_drop"] or "duplicate"
            rows.append(dict(fid=fid, file=fn.name, pid=pid, venue=venue, year=year, label=f"Fig. {num}", page=pno + 1,
                             caption=" ".join(cb["text"].split())[:400],
                             width_pt=round(reg.width, 1), height_pt=round(reg.height, 1), width_frac=round(reg.width / tw, 2),
                             two_col_page=int(two_col),
                             font_min=round(sizes[0], 1) if sizes else "", font_med=round(sizes[len(sizes) // 2], 1) if sizes else "",
                             n_text=len(sizes), n_draw=n_draw, n_img=sum(1 for g in gin if g in [fitz.Rect(i["bbox"]) for i in page.get_image_info()]),
                             vec_colours=vec_colours(page, reg), white_frac=white, sat_mean=sat, raster_colours=rcols,
                             body_pt=bsize, auto_drop=auto, _reg=tuple(reg)))
    for r in rows: r.pop("_reg")
    return rows


def main():
    base = Path(sys.argv[1]); (base / "images").mkdir(exist_ok=True)
    papers = list(csv.DictReader(open(base / "papers.csv", encoding="utf-8")))
    allrows = []
    for i, p in enumerate(papers):
        try:
            rows = extract(base / "pdf" / p["pdf"], p["pid"], p["venue"], p["year"], base / "images")
        except Exception as e:
            print("  failed:", p["pid"], e); rows = []
        for r in rows: r["licence"] = p["licence"]; r["title"] = p["title"]; r["track"] = p.get("track") or "main"
        allrows += rows
        if i % 20 == 0: print(f"  {i + 1}/{len(papers)} papers, {len(allrows)} figures", flush=True)
    if allrows:
        with open(base / "index.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(allrows[0])); w.writeheader(); w.writerows(allrows)
    ok = sum(1 for r in allrows if not r["auto_drop"])
    print(f"{len(allrows)} figures from {len(papers)} papers; {ok} pass the automatic triage")


if __name__ == "__main__":
    main()
