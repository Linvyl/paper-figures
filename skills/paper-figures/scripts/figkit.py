"""figkit: one scene description, two native exports (.pptx and .drawio). Units are points."""
import re, html
from lxml import etree
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

INK, MUTE, HAIR = "22262D", "667080", "C3CAD3"
FONT = "Arial"
SW, SH = 1280, 720
LABEL = True

scene = []
_id = [0]
def add(kind, **k):
    _id[0] += 1
    k.update(kind=kind, id=f"n{_id[0]}")
    if kind in ("line", "curve"):   # add("line", pts=...) without the arrow() helper: same defaults as arrow()
        for key, val in (("src", None), ("dst", None), ("color", "4D4D4D"), ("lw", 1.3), ("dash", False), ("head", True)):
            k.setdefault(key, val)
    k.setdefault("name", k["id"]); k["font"] = FONT; scene.append(k); return k
def box(x, y, w, h, t="", fill=None, line=None, lw=.9, r=0, size=15, color=INK, align="c",
        valign="m", dash=False, name=None, shape="rect", pad=0):
    return add("box", x=x, y=y, w=w, h=h, t=t, fill=fill, line=line, lw=lw, r=r, size=size, color=color,
               align=align, valign=valign, dash=dash, shape=shape, pad=pad, name=name or (re.sub("<.*?>", "", t)[:40] or "shape"))
def text(x, y, w, h, t, **k):
    k.setdefault("align", "l"); return box(x, y, w, h, t, **k)
def arrow(pts, src=None, dst=None, color="4D4D4D", lw=1.3, dash=False, head=True, name="arrow"):
    return add("line", pts=pts, src=src, dst=dst, color=color, lw=lw, dash=dash, head=head, name=name)
def group(x, y, w, h, parts, name):
    return add("group", x=x, y=y, w=w, h=h, parts=parts, name=name)

def polyline(pts, color="4D4D4D", lw=1.3, dash=False, name="polyline"):
    """Open path through many points (signal traces, curves sampled as points); no arrowhead."""
    return arrow([(round(a, 2), round(b, 2)) for a, b in pts], color=color, lw=lw, dash=dash, head=False, name=name)
_ACC = {"hat": "̂", "bar": "̄", "tilde": "̃", "dot": "̇", "vec": "⃗"}
def accent(sym, kind="hat"):
    """Math accent on a symbol, e.g. accent("z") gives z with a hat. Uses a precomposed character when one exists."""
    import unicodedata
    return unicodedata.normalize("NFC", sym[0] + _ACC[kind]) + sym[1:]
def hat(sym): return accent(sym, "hat")
def bar(sym): return accent(sym, "bar")
def tilde(sym): return accent(sym, "tilde")
def row(x, y, widths, h, gap=24):
    """Left-to-right slots: returns [(x, y, w, h), ...] for boxes of the given widths separated by gap."""
    out = []
    for w in widths: out.append((x, y, w, h)); x += w + gap
    return out
def col(x, y, w, heights, gap=16):
    """Top-to-bottom slots: returns [(x, y, w, h), ...]."""
    out = []
    for h in heights: out.append((x, y, w, h)); y += h + gap
    return out
def spread(x0, x1, n, w):
    """x positions of n boxes of width w spread evenly between x0 and x1."""
    return [x0 + (x1 - x0 - w) * i / max(n - 1, 1) for i in range(n)]
def mid(b, side="r"):
    """Connection point on a box dict: r, l, t, b (middle of that side) or c (centre)."""
    x, y, w, h = b["x"], b["y"], b["w"], b["h"]
    return {"r": (x + w, y + h / 2), "l": (x, y + h / 2), "t": (x + w / 2, y), "b": (x + w / 2, y + h), "c": (x + w / 2, y + h / 2)}[side]
def connect(a, b, sides="rl", **k):
    """Arrow from the middle of one side of box a to the middle of one side of box b, glued at both ends."""
    return arrow([mid(a, sides[0]), mid(b, sides[1])], src=a, dst=b, **k)
def shift(k, dx, dy):
    k = dict(k)
    if "pts" in k: k["pts"] = [(a + dx, b + dy) for a, b in k["pts"]]
    else: k["x"] += dx; k["y"] += dy
    for e in ("src", "dst"):
        if k.get(e): k[e] = shift({q: w for q, w in k[e].items() if q not in ("src", "dst")}, dx, dy)
    return k
def label_scene(num, name):
    return [dict(kind="box", id=f"lab{num}", x=28, y=18, w=700, h=26, t=f"<b>{num}</b>  {name}", fill=None, line=None, lw=1, r=0, size=18, color="8A93A0",
                 align="l", valign="m", dash=False, shape="rect", pad=0, name="style label (delete before use)", font="Arial")]
# ---------------- markup ----------------
TAG = re.compile(r"(</?(?:b|i|m|r|sub|sup)>)")  # <m> serif italic, <r> serif upright
def runs(s):
    st = dict(b=0, i=0, m=0, r=0, sub=0, sup=0)
    for p in TAG.split(s):
        m = re.fullmatch(r"<(/?)(\w+)>", p)
        if m: st[m[2]] = 0 if m[1] else 1
        elif p: yield p, dict(st)

# ---------------- pptx ----------------
def to_pptx(path, figs):
    prs = Presentation(); prs.slide_width, prs.slide_height = Pt(SW), Pt(SH)
    rgb = RGBColor.from_string
    def style(s, fill, line, lw, dash=False):
        st = s._element.find(qn("p:style"))
        if st is not None: s._element.remove(st)
        if hasattr(s, "fill"):
            if fill: s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
            else: s.fill.background()
        if line: s.line.color.rgb = rgb(line); s.line.width = Pt(lw)
        else: s.line.fill.background()
        if dash: s.line._get_or_add_ln().append(etree.Element(qn("a:prstDash"), val="dash"))
    def put(c, n, x, y, w, h):
        return c.add_shape(n, Pt(x), Pt(y), Pt(w), Pt(h))
    for num, name, _font, W, H, scene in figs:
        sl = prs.slides.add_slide(prs.slide_layouts[6]); sh = {}
        ox, oy = (SW - W) / 2, (SH - H) / 2 + (12 if LABEL else 0)
        scene = (label_scene(num, name) if LABEL else []) + [shift(k, ox, oy) for k in scene]
        for k in scene:
            if k["kind"] == "box":
                plain = k["t"] and not k["fill"] and not k["line"]
                if plain: s = sl.shapes.add_textbox(Pt(k["x"]), Pt(k["y"]), Pt(k["w"]), Pt(k["h"]))
                else:
                    t = MSO_SHAPE.OVAL if k["shape"] == "ellipse" else MSO_SHAPE.ROUNDED_RECTANGLE if k["r"] else MSO_SHAPE.RECTANGLE
                    s = put(sl.shapes, t, k["x"], k["y"], k["w"], k["h"])
                    if k["r"]: s.adjustments[0] = k["r"] / min(k["w"], k["h"])
                    style(s, k["fill"], k["line"], k["lw"], k["dash"])
                if k["t"]:
                    tf = s.text_frame; tf.word_wrap = k["align"] != "c"
                    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                    tf.vertical_anchor = MSO_ANCHOR.TOP if k["valign"] == "t" else MSO_ANCHOR.MIDDLE
                    for j, ln in enumerate(k["t"].split("\n")):
                        p = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
                        p.alignment = dict(l=PP_ALIGN.LEFT, c=PP_ALIGN.CENTER, r=PP_ALIGN.RIGHT)[k["align"]]
                        for tx_, st in runs(ln):
                            r = p.add_run(); r.text = html.unescape(tx_); f = r.font
                            f.name = "Times New Roman" if st["m"] or st["r"] else k.get("font", FONT); f.size = Pt(k["size"]); f.bold = bool(st["b"]); f.italic = bool(st["i"] or st["m"]); f.color.rgb = rgb(k["color"])
                            if st["sub"]: r._r.get_or_add_rPr().set("baseline", "-25000")
                            if st["sup"]: r._r.get_or_add_rPr().set("baseline", "30000")
                if k.get("rot"): s.rotation = k["rot"]
            elif k["kind"] == "img":
                s = sl.shapes.add_picture(k["path"], Pt(k["x"]), Pt(k["y"]), Pt(k["w"]), Pt(k["h"]))
                if k["line"]: s.line.color.rgb = rgb(k["line"]); s.line.width = Pt(k["lw"])
            elif k["kind"] == "poly":
                P = k["pts"]; fb = sl.shapes.build_freeform(Pt(P[0][0]), Pt(P[0][1]))
                fb.add_line_segments([(Pt(a), Pt(b)) for a, b in P[1:]], close=True); s = fb.convert_to_shape()
                style(s, k["fill"], k["line"], k["lw"])
            elif k["kind"] == "group":
                s = sl.shapes.add_group_shape()
                for x, y, w, h, c in k["parts"]:
                    style(put(s.shapes, MSO_SHAPE.RECTANGLE, k["x"] + x, k["y"] + y, w, h), c, None, 0)
            else:
                pts = k["pts"]
                if k["kind"] == "curve":
                    (a, b), (c, d) = pts; y0, hh = min(b, d), max(abs(d - b), 1)
                    fb = sl.shapes.build_freeform(Pt(a), Pt(y0)); fb.add_line_segments([(Pt(c), Pt(y0 + hh))], close=False); s = fb.convert_to_shape()
                    pth = s._element.find(".//" + qn("a:path")); w_, h_ = int(pth.get("w")), int(pth.get("h"))
                    for ch in list(pth): pth.remove(ch)
                    ya, yb = (0, h_) if d >= b else (h_, 0)
                    if abs(d - b) < .5: ya = yb = 0
                    mv = etree.SubElement(pth, qn("a:moveTo")); etree.SubElement(mv, qn("a:pt"), x="0", y=str(ya))
                    cb = etree.SubElement(pth, qn("a:cubicBezTo"))
                    for X_, Y_ in ((w_ // 2, ya), (w_ // 2, yb), (w_, yb)): etree.SubElement(cb, qn("a:pt"), x=str(X_), y=str(Y_))
                elif len(pts) == 2:
                    (a, b), (c, d) = pts
                    s = sl.shapes.add_connector(MSO_CONNECTOR.CURVE if k["kind"] == "curve" else MSO_CONNECTOR.STRAIGHT, Pt(a), Pt(b), Pt(c), Pt(d))
                    for e, fn, (u, v) in ((k["src"], s.begin_connect, pts[0]), (k["dst"], s.end_connect, pts[1])):
                        if not e: continue  # glue only where the line meets a real connection site
                        X, Y, w, h = e["x"], e["y"], e["w"], e["h"]
                        for idx, (m, n_) in enumerate(((X + w / 2, Y), (X, Y + h / 2), (X + w / 2, Y + h), (X + w, Y + h / 2))):
                            if abs(m - u) < .6 and abs(n_ - v) < .6 and e["id"] in sh and hasattr(sh[e["id"]], "shape_id"): fn(sh[e["id"]], idx)
                else:
                    fb = sl.shapes.build_freeform(Pt(pts[0][0]), Pt(pts[0][1]))
                    fb.add_line_segments([(Pt(a), Pt(b)) for a, b in pts[1:]], close=False); s = fb.convert_to_shape()
                style(s, None, k["color"], k["lw"], k["dash"])
                if k["head"]: s.line._get_or_add_ln().append(etree.Element(qn("a:tailEnd"), type="triangle", w="med", len="med"))
            s.name = k["name"]; sh[k["id"]] = s
    prs.core_properties.title = figs[0][1] if figs else "figure"; prs.core_properties.author = ""
    prs.save(path)

# ---------------- draw.io ----------------
def to_drawio(path, figs):
    mx = etree.Element("mxfile", host="app.diagrams.net")
    for num, name, font, W, H, scene in figs:
        dg = etree.SubElement(mx, "diagram", id=f"m{num}", name=f"{num} {name}")
        md = etree.SubElement(dg, "mxGraphModel", dx="1200", dy="900", grid="0", gridSize="5", guides="1", tooltips="1", connect="1", arrows="1",
                              fold="1", page="1", pageScale="1", pageWidth=str(W), pageHeight=str(H), background="#FFFFFF", math="0", shadow="0")
        rt = etree.SubElement(md, "root"); etree.SubElement(rt, "mxCell", id="0"); etree.SubElement(rt, "mxCell", id="1", parent="0")
        f = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
        def vert(i, x, y, w, h, st, val="", par="1"):
            c = etree.SubElement(rt, "mxCell", id=i, value=val, style=st, vertex="1", parent=par)
            etree.SubElement(c, "mxGeometry", x=f(x), y=f(y), width=f(w), height=f(h)).set("as", "geometry")
        for k in scene:
            if k["kind"] == "box":
                st = ("ellipse;" if k["shape"] == "ellipse" else "") + f"html=1;whiteSpace=nowrap;fontFamily={k.get('font', font)};fontSize={k['size']};fontColor=#{k['color']};"
                st += f"align={dict(l='left', c='center', r='right')[k['align']]};verticalAlign={'top' if k['valign'] == 't' else 'middle'};spacing=0;spacingTop=0;spacingLeft=0;spacingRight=0;"
                st += f"fillColor={'#' + k['fill'] if k['fill'] else 'none'};strokeColor={'#' + k['line'] if k['line'] else 'none'};strokeWidth={k['lw']};"
                if k["r"]: st += f"rounded=1;absoluteArcSize=1;arcSize={k['r'] * 2};"
                if k["dash"]: st += "dashed=1;dashPattern=4 3;"
                if k.get("rot"): st += f"rotation={k['rot']};"
                v = "".join(p_ if TAG.fullmatch(p_) else html.escape(html.unescape(p_), quote=False) for p_ in TAG.split(k["t"]))
                v = v.replace("  ", "&nbsp; ").replace("\n", "<br>").replace("<m>", '<i><font face="Times New Roman">').replace("</m>", "</font></i>").replace("<r>", '<font face="Times New Roman">').replace("</r>", "</font>")
                vert(k["id"], k["x"], k["y"], k["w"], k["h"], st, v)
            elif k["kind"] == "img":
                import base64
                b64 = base64.b64encode(open(k["path"], "rb").read()).decode()
                vert(k["id"], k["x"], k["y"], k["w"], k["h"], f"shape=image;imageAspect=0;image=data:image/{_mime(k['path'])},{b64};" + (f"imageBorder=#{k['line']};strokeWidth={k['lw']};" if k["line"] else ""))
            elif k["kind"] == "poly":
                xs, ys = [a for a, _ in k["pts"]], [b for _, b in k["pts"]]; x, y, w, h = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
                pc = ",".join(f"[{f4((a - x) / w)},{f4((b - y) / h)}]" for a, b in k["pts"])
                vert(k["id"], x, y, w, h, f"html=1;shape=mxgraph.basic.polygon;polyCoords=[{pc}];polyline=0;fillColor=#{k['fill']};strokeColor={'#' + k['line'] if k['line'] else 'none'};strokeWidth={k['lw']};")
            elif k["kind"] == "group":
                vert(k["id"], k["x"], k["y"], k["w"], k["h"], "group;connectable=0;")
                for j, (x, y, w, h, c) in enumerate(k["parts"]): vert(f"{k['id']}_{j}", x, y, w, h, f"fillColor=#{c};strokeColor=none;", par=k["id"])
            else:
                p = k["pts"]
                if k["kind"] == "curve":
                    m = (p[0][0] + p[1][0]) / 2; p = [p[0], (m, p[0][1]), (m, p[1][1]), p[1]]
                st = f"html=1;rounded=0;edgeStyle=none;{'curved=1;' if k['kind'] == 'curve' else ''}strokeColor=#{k['color']};strokeWidth={k['lw']};endArrow={'block' if k['head'] else 'none'};endFill=1;endSize=5;"
                if k["dash"]: st += "dashed=1;dashPattern=4 3;"
                at = dict(id=k["id"], value="", edge="1", parent="1")
                for e, pre, (u, v) in ((k["src"], "exit", p[0]), (k["dst"], "entry", p[-1])):
                    if e:
                        st += f"{pre}X={f4((u - e['x']) / e['w'])};{pre}Y={f4((v - e['y']) / e['h'])};{pre}Dx=0;{pre}Dy=0;{pre}Perimeter=0;"
                        at["source" if pre == "exit" else "target"] = e["id"]
                c = etree.SubElement(rt, "mxCell", style=st, **at)
                g = etree.SubElement(c, "mxGeometry", relative="1"); g.set("as", "geometry")
                for (u, v), nm in ((p[0], "sourcePoint"), (p[-1], "targetPoint")): etree.SubElement(g, "mxPoint", x=f(u), y=f(v)).set("as", nm)
                if len(p) > 2:
                    ar = etree.SubElement(g, "Array"); ar.set("as", "points")
                    for u, v in p[1:-1]: etree.SubElement(ar, "mxPoint", x=f(u), y=f(v))
    etree.ElementTree(mx).write(path, encoding="utf-8", xml_declaration=True, pretty_print=True)
def _mime(p): return {"png": "png", "jpg": "jpeg", "jpeg": "jpeg", "gif": "gif", "svg": "svg+xml"}.get(str(p).rsplit(".", 1)[-1].lower(), "png")
def f4(v): return f"{v:.4f}".rstrip("0").rstrip(".")

