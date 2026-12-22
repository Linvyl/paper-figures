"""Motivation figure for SDT (Lin, Wei, Gupta, Liu, Sun, Pfister, "Structure-Preserving Instance Segmentation via
Skeleton-Aware Distance Transform", MICCAI 2023, arXiv:2310.05262, CC BY 4.0), drawn with the paper-figures skill.

Problem (paper, Sec. 1): for objects with thin parts, the distance transform (DT) has several local optima, so thresholding
breaks the object (over-segmentation); boundary maps merge touching objects after a small error at the contact.
Idea: SDT puts a single maximum of 1 on the whole skeleton (Eq. 1-2), so one seed per object.
The maps are computed by toy.py with the paper's definitions on a synthetic shape (illustration); the numbers are Table 1.

Usage: python sdt_motivation.py VARIANT OUT_DIR    (VARIANT = A, B or C)"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "skills/paper-figures/scripts"))
sys.path.insert(0, str(HERE))
import figkit as kit
from figkit import *
import toy

W = 720
AR = (toy.CROP[1] - toy.CROP[0]) / (toy.CROP[3] - toy.CROP[2])   # height / width of the rendered maps

PAL = {
    # A: the authors' own Fig. 1 colours (sky-blue and peach instances, grey energy, red marks)
    "A": dict(ink="222831", muted="5E6670", lo="F1F2F3", hi="2E3238", inst=["8ECFEE", "FACB86"], cut="E0533D",
              skel="F5B700", shadow="ECEDEE", accent="D1432F", good="1F6FB2", panel_bad="FBF1EF", panel_good="EEF5FB",
              line_bad="EBC3BC", line_good="BCD6EC", edge="B4B9BF"),
    # B: Color Hunt cool palette 1b262c0f4c753282b8bbe1fa, accent from its complement
    "B": dict(ink="1B262C", muted="56636B", lo="E6F2FB", hi="0F4C75", inst=["3282B8", "BBE1FA"], cut="E8743B",
              skel="F2B134", shadow="EEF1F3", accent="D9622B", good="0F4C75", panel_bad="FDF3EC", panel_good="EAF4FC",
              line_bad="F0C9AF", line_good="A9CDE8", edge="9DC3E0"),
    # C: Color Hunt warm palette eee2deea906cb313122b2a4c
    "C": dict(ink="2B2A4C", muted="66657E", lo="F4ECE9", hi="2B2A4C", inst=["EA906C", "6F6D9E"], cut="B31312",
              skel="F4C430", shadow="F1ECEA", accent="B31312", good="2B2A4C", panel_bad="FBF3F0", panel_good="F3F2F8",
              line_bad="E7C3B8", line_good="CBCADF", edge="D2BDB6"),
}
# Table 1 (p. 8): Hausdorff distance, lower is better; DCAN predicts a boundary map (Sec. 1.1); DT and SDT share training settings.
HD = {"DCAN": ("45.42", "160.35"), "DT": ("41.84", "90.86"), "SDT": ("32.29", "82.40")}

def T(x, y, w, t, size=14, align="c", color=None, h=20):
    return text(x, y, w, h, t, size=size, align=align, color=color or P["ink"])

def pic(x, y, w, key, name, frame=None):
    h = round(w * AR)
    add("img", x=x, y=y, w=w, h=h, path=str(IMGS[key]), line=frame, lw=1.6 if frame else 0, name=name)
    return dict(x=x, y=y, w=w, h=h)

def flow(x0, x1, y, label=None):
    arrow([(x0, y), (x1, y)], color=P["muted"], lw=1.6, name="flow")
    if label: T(x0 - 14, y - 22, x1 - x0 + 28, label, size=13, color=P["muted"])

def ring(cx, cy, r, color, name="mark"):
    box(cx - r, cy - r, 2 * r, 2 * r, fill=None, line=color, lw=2.0, r=r, name=name)

def at(p, x, y):
    """Canvas position of a toy-pixel position (x, y) inside a rendered map p."""
    y0, y1, x0, x1 = toy.CROP
    return p["x"] + p["w"] * (x - x0) / (x1 - x0), p["y"] + p["h"] * (y - y0) / (y1 - y0)
def contact(p): return at(p, 401, 131)
def neck_xy(p): return at(p, 238, 124)
def tags(p, items, color=None):
    """Instance names on a result map: items = [(toy x, toy y, text)]."""
    for x, y, t in items:
        cx, cy = at(p, x, y); T(cx - 22, cy - 10, 44, f"<b>{t}</b>", size=13.5, color=color or P["ink"])

# ------------------------------------------------------------------------------------------------ variant A
def variant_A():
    """Two rows with the same geometry: DT on top, SDT below; energy -> seeds -> instances."""
    S = 160; h = round(S * AR)
    xs = [150, 150 + S + 36, 150 + 2 * (S + 36)]
    rows = [("a", "Distance transform (DT)", "<i>E</i>(<i>x</i>) = <i>d</i>(<i>x</i>, Γ<sub>b</sub>)", "dt", P["panel_bad"], P["line_bad"]),
            ("b", "Skeleton-aware DT (SDT)", "<i>E</i> = 1 on Γ<sub>s</sub>", "sdt", P["panel_good"], P["line_good"])]
    y0 = 34
    for c, t in zip(xs, ("energy <i>E</i>", "seeds: <i>E</i> above θ = 0.7", "instances (watershed)")):
        T(c - 10, 8, S + 20, f"<b>{t}</b>", size=14)
    RH = h + 62
    for i, (tag, name, formula, key, fill, line) in enumerate(rows):
        y = y0 + i * (RH + 12)
        box(6, y, W - 12, RH, fill=fill, line=line, lw=1.0, r=10, name=f"row {tag} panel")
        T(18, y + 14, 126, f"<b>({tag})</b>", size=14, align="l")
        T(18, y + 34, 126, f"<b>{name.split(' (')[0]}</b>\n<b>({name.split(' (')[1]}</b>", size=14, align="l", h=40)
        T(18, y + 78, 126, formula, size=13, align="l", color=P["muted"], h=20)
        m = pic(xs[0], y + 12, S, ("sdt_skel" if key == "sdt" else "dt_map"), f"{key} energy")
        pic(xs[1], y + 12, S, key + "_seeds", f"{key} seeds")
        pic(xs[2], y + 12, S, key + "_seg", f"{key} instances")
        ym = y + 12 + h / 2
        flow(xs[0] + S + 6, xs[1] - 6, ym); flow(xs[1] + S + 6, xs[2] - 6, ym)
        if key == "dt":
            cx, cy = neck_xy(m); ring(cx, cy, 14, P["accent"], "neck mark")
            T(xs[0] - 4, y + 18 + h, S + 8, "thin neck: low energy", size=13, color=P["accent"])
            T(xs[1] - 10, y + 18 + h, S + 20, "3 seeds for 2 objects", size=13, color=P["accent"])
            T(xs[2] - 10, y + 18 + h, S + 20, "<b>A split in two</b>", size=13.5, color=P["accent"])
        else:
            T(xs[0] - 4, y + 18 + h, S + 8, "skeleton (gold) at the maximum", size=13, color=P["good"])
            T(xs[1] - 10, y + 18 + h, S + 20, "one seed per object", size=13, color=P["good"])
            T(xs[2] - 10, y + 18 + h, S + 20, "<b>A whole, B separate</b>", size=13.5, color=P["good"])
    y = y0 + 2 * (RH + 12) + 2
    T(12, y, W - 24, f"Gland segmentation, Hausdorff ↓ (Table 1, Part A / Part B):  DT <b>{HD['DT'][0]} / {HD['DT'][1]}</b>   →   "
                     f"SDT <b>{HD['SDT'][0]} / {HD['SDT'][1]}</b>", size=13.5, align="l", h=20)
    T(12, y + 20, W - 24, "Maps computed with Eq. 2 (α = 0.8) on a synthetic shape; illustration, not model output.", size=13, align="l", color=P["muted"])
    return y + 44

# ------------------------------------------------------------------------------------------------ variant B
def variant_B():
    """Profile hero: the energy along the skeleton of A, where DT drops below θ and SDT does not."""
    import numpy as np
    S = 236; h = round(S * AR)
    # left: the instances and the path we follow
    T(14, 8, S + 10, "<b>Two touching glands</b>", size=14.5, align="l")
    g = pic(14, 34, S, "gt", "instances")
    T(g["x"] + g["w"] * 0.17 - 10, g["y"] + g["h"] * 0.5 - 10, 20, "<b>A</b>", size=14, color=P["ink"])
    T(g["x"] + g["w"] * 0.79 - 10, g["y"] + g["h"] * 0.5 - 10, 20, "<b>B</b>", size=14, color=P["ink"])
    T(14, 34 + h + 6, S, "A has a thin neck; B touches A", size=13, align="l", color=P["muted"])
    s = pic(14, 34 + h + 36, S, "sdt_skel", "SDT with skeleton")
    T(14, s["y"] + h + 6, S, "SDT energy; gold = skeleton Γ<sub>s</sub> of A", size=13, align="l", color=P["muted"])
    # right: the profile chart
    cx0, cy0, cw, ch = 330, 40, 340, 170
    T(cx0 - 40, 8, cw + 60, "<b>Energy along the skeleton of A</b>", size=14.5, align="l")
    xs_, _, pdt, psdt = toy.profile(toy.compute())
    pdt = np.convolve(np.pad(pdt, 4, mode="edge"), np.ones(9) / 9, mode="valid")   # 9-point moving average, for display only
    t = np.linspace(0, 1, len(pdt))
    X = lambda u: cx0 + u * cw; Y = lambda v: cy0 + ch - v * ch
    polyline([(cx0, cy0 - 4), (cx0, cy0 + ch)], color=P["muted"], lw=1.0, name="y axis")
    polyline([(cx0, cy0 + ch), (cx0 + cw, cy0 + ch)], color=P["muted"], lw=1.0, name="x axis")
    for v in (0, 0.5, 1):
        T(cx0 - 34, Y(v) - 10, 28, f"{v:g}", size=13, align="r", color=P["muted"])
    T(cx0, cy0 + ch + 4, 60, "left end", size=13, align="l", color=P["muted"])
    T(cx0 + cw - 70, cy0 + ch + 4, 70, "right end", size=13, align="r", color=P["muted"])
    T(cx0 + cw / 2 - 40, cy0 + ch + 4, 80, "neck", size=13, color=P["accent"])
    polyline([(cx0, Y(0.7)), (cx0 + cw, Y(0.7))], color=P["muted"], lw=1.0, dash=True, name="threshold")
    T(cx0 + cw + 4, Y(0.7) - 10, 30, "θ", size=14, align="l", color=P["muted"])
    polyline([(X(a), Y(b)) for a, b in zip(t, psdt)], color=P["good"], lw=3.0, name="SDT profile")
    polyline([(X(a), Y(b)) for a, b in zip(t, pdt)], color=P["accent"], lw=3.0, name="DT profile")
    i0 = int(np.argmin(pdt[20:-20])) + 20
    T(X(0.28), Y(1.0) + 6, 160, "<b>SDT</b> = 1 all along", size=13.5, align="l", color=P["good"])
    T(X(t[i0]) - 110, Y(0.13) - 9, 220, "<b>DT</b> dips below θ at the neck", size=13.5, color=P["accent"])
    # bottom right: outcome
    oy = cy0 + ch + 40; S2 = 168; h2 = round(S2 * AR)
    T(cx0 - 40, oy, 180, "<b>DT</b>: A split in two", size=13.5, color=P["accent"])
    T(cx0 + 160, oy, 180, "<b>SDT</b>: A whole", size=13.5, color=P["good"])
    pic(cx0 - 34, oy + 22, S2, "dt_seg", "DT instances"); pic(cx0 + 166, oy + 22, S2, "sdt_seg", "SDT instances")
    y = max(s["y"] + h + 30, oy + 22 + h2 + 10)
    T(14, y, W - 28, f"Hausdorff ↓ on gland segmentation (Table 1, Part A / B):  DT <b>{HD['DT'][0]} / {HD['DT'][1]}</b>  ·  "
                     f"SDT <b>{HD['SDT'][0]} / {HD['SDT'][1]}</b>", size=13.5, align="l")
    T(14, y + 20, W - 28, "DT profile smoothed for display. Maps from Eq. 2 (α = 0.8, θ = 0.7) on a synthetic shape; an illustration.",
      size=13, align="l", color=P["muted"])
    return y + 44

# ------------------------------------------------------------------------------------------------ variant C
def variant_C():
    """Three columns: boundary map, DT, SDT; each with its energy, its instances and a verdict."""
    S = 214; h = round(S * AR); gx = [12, 12 + S + 22, 12 + 2 * (S + 22)]
    cols = [("Boundary map", "bnd_map", "bnd_seg", "one gap at the contact:\nA and B merge", False, "DCAN"),
            ("Distance transform (DT)", "dt_map", "dt_seg", "low energy at the thin neck:\nA splits in two", False, "DT"),
            ("Skeleton-aware DT (SDT)", "sdt_skel", "sdt_seg", "one maximum on the skeleton:\nA whole, B separate", True, "SDT")]
    for x, (name, e, r, verdict, ok, hd) in zip(gx, cols):
        fill, line = (P["panel_good"], P["line_good"]) if ok else ("FFFFFF", "DCDCDC")
        box(x - 6, 6, S + 12, 2 * h + 168, fill=fill, line=line, lw=1.4 if ok else 1.0, r=12, name=f"{name} column")
        T(x, 16, S, f"<b>{name}</b>", size=15, color=P["good"] if ok else P["ink"])
        m = pic(x, 44, S, e, name + " energy")
        arrow([(x + S / 2, 44 + h + 8), (x + S / 2, 44 + h + 36)], color=P["muted"], lw=1.6, name="flow")
        T(x + S / 2 + 8, 44 + h + 12, 90, "instances", size=13, align="l", color=P["muted"])
        q = pic(x, 44 + h + 44, S, r, name + " instances")
        col = P["good"] if ok else P["accent"]
        T(x - 4, q["y"] + h + 6, S + 8, verdict, size=13.5, color=col, h=36)
        T(x, q["y"] + h + 48, S, f"Hausdorff ↓  {HD[hd][0]} / {HD[hd][1]}", size=13.5, color=col)
        tags(q, {"bnd_seg": [(334, 128, "A + B")], "dt_seg": [(140, 132, "A"), (334, 128, "A"), (474, 134, "B")],
                 "sdt_seg": [(140, 132, "A"), (474, 134, "B")]}[r], color="FFFFFF")
        if e == "bnd_map":
            cx, cy = contact(m); ring(cx, cy, 13, P["accent"], "gap mark")
        if e == "dt_map":
            cx, cy = neck_xy(m); ring(cx, cy, 13, P["accent"], "neck mark")
    y = 6 + 2 * h + 168 + 8
    T(12, y, W - 24, "Hausdorff ↓ on gland segmentation, Table 1 (Part A / Part B): DCAN for boundary maps; DT and SDT trained alike.\n"
                     "Maps from Eq. 2 (α = 0.8, θ = 0.7) on a synthetic shape; the gap is a schematic error. Illustration, not model output.",
      size=13, align="l", color=P["muted"], h=38)
    return y + 42

if __name__ == "__main__":
    V = sys.argv[1] if len(sys.argv) > 1 else "A"; o = Path(sys.argv[2] if len(sys.argv) > 2 else f"out_{V}")
    P = PAL[V]
    pal = dict(lo=P["lo"], hi=P["hi"], inst=P["inst"], cut=P["cut"], skel=P["skel"], shadow=P["shadow"], edge=P["edge"])
    IMGS, res, _, _ = toy.render(HERE / "images" / V, pal)
    kit.scene.clear(); kit.FONT = "Arial"; kit.LABEL = False
    H = {"A": variant_A, "B": variant_B, "C": variant_C}[V]()
    o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("1", "SDT motivation", kit.FONT, W, H, list(kit.scene))]
    to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
    print(V, res, "H =", H)
