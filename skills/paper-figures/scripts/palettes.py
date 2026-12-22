"""Reference colour palettes for figures: four-colour palettes collected from Color Hunt (colorhunt.co, hand-picked and
liked by its users), kept only when they also work in a paper figure. Every palette is scored for figure use:
  - the four colours stay apart for normal vision and for red-green colour blindness (CIEDE2000, Machado 2009 simulation),
  - they still differ in greyscale (lightness steps), and there is a dark and a light end (room for text and panels),
  - no neon (very high chroma).
Uses: offer palettes as style options (round 2), and turn the picked one into a theme for diagrams and charts.

  python palettes.py list [--mood pastel|muted|cool|warm|earth|dark|vivid] [--grey-safe] [--n 12]
  python palettes.py sheet OUT.png [--mood ...] [--n 24]          # swatch sheet to show the user
  python palettes.py theme CODE [--json OUT.json]                  # roles for themes.custom(...) and the charts
  python palettes.py build RAW.json                                # maintainers: score and filter a fresh collection
Source and credit: assets/library/palettes.json lists the Color Hunt page of every palette."""
import argparse, colorsys, json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "assets/library/palettes.json"
MOODS = ["pastel", "muted", "cool", "warm", "earth", "dark", "vivid"]

# ---------- colour maths ----------
def hex2rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def unlin(c): c = min(max(c, 0), 1); return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
def lab_from_lin(r, g, b):
    X = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047; Y = 0.2126 * r + 0.7152 * g + 0.0722 * b; Z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 216 / 24389 else (24389 / 27 * t + 16) / 116
    return (116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z)))
def lab(h): return lab_from_lin(*(lin(c) for c in hex2rgb(h)))
def luminance(h): r, g, b = (lin(c) for c in hex2rgb(h)); return 0.2126 * r + 0.7152 * g + 0.0722 * b
def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True); return (la + 0.05) / (lb + 0.05)

def de2000(l1, l2):
    L1, a1, b1 = l1; L2, a2, b2 = l2
    C1, C2 = math.hypot(a1, b1), math.hypot(a2, b2); Cb = (C1 + C2) / 2
    G = 0.5 * (1 - math.sqrt(Cb ** 7 / (Cb ** 7 + 25 ** 7)))
    a1p, a2p = (1 + G) * a1, (1 + G) * a2
    C1p, C2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p, h2p = math.degrees(math.atan2(b1, a1p)) % 360, math.degrees(math.atan2(b2, a2p)) % 360
    dLp, dCp = L2 - L1, C2p - C1p
    dhp = 0 if C1p * C2p == 0 else (h2p - h1p if abs(h2p - h1p) <= 180 else h2p - h1p - 360 if h2p > h1p else h2p - h1p + 360)
    dHp = 2 * math.sqrt(C1p * C2p) * math.sin(math.radians(dhp / 2))
    Lbp, Cbp = (L1 + L2) / 2, (C1p + C2p) / 2
    hbp = h1p + h2p if C1p * C2p == 0 else ((h1p + h2p) / 2 if abs(h1p - h2p) <= 180 else (h1p + h2p + 360) / 2 if h1p + h2p < 360 else (h1p + h2p - 360) / 2)
    T = 1 - 0.17 * math.cos(math.radians(hbp - 30)) + 0.24 * math.cos(math.radians(2 * hbp)) + 0.32 * math.cos(math.radians(3 * hbp + 6)) - 0.20 * math.cos(math.radians(4 * hbp - 63))
    SL = 1 + 0.015 * (Lbp - 50) ** 2 / math.sqrt(20 + (Lbp - 50) ** 2); SC = 1 + 0.045 * Cbp; SH = 1 + 0.015 * Cbp * T
    RT = -2 * math.sqrt(Cbp ** 7 / (Cbp ** 7 + 25 ** 7)) * math.sin(math.radians(60 * math.exp(-((hbp - 275) / 25) ** 2)))
    return math.sqrt((dLp / SL) ** 2 + (dCp / SC) ** 2 + (dHp / SH) ** 2 + RT * (dCp / SC) * (dHp / SH))

CVD = {  # Machado, Oliveira & Fernandes 2009, severity 1.0, linear RGB
    "protan": ((0.152286, 1.052583, -0.204868), (0.114503, 0.786281, 0.099216), (-0.003882, -0.048116, 1.051998)),
    "deutan": ((0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881))}
def lab_cvd(h, kind):
    r, g, b = (lin(c) for c in hex2rgb(h)); M = CVD[kind]
    return lab_from_lin(*(min(max(M[i][0] * r + M[i][1] * g + M[i][2] * b, 0), 1) for i in range(3)))

def mix(h, other, t):
    """t of the way from h to other (in sRGB)."""
    a, b = hex2rgb(h), hex2rgb(other)
    return "".join(f"{round(255 * (x + (y - x) * t)):02X}" for x, y in zip(a, b))

# ---------- scoring ----------
def score(colors):
    L = [lab(c) for c in colors]; pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    m = dict(
        min_de=min(de2000(L[i], L[j]) for i, j in pairs),
        min_de_cvd=min(de2000(lab_cvd(colors[i], k), lab_cvd(colors[j], k)) for k in CVD for i, j in pairs),
        min_dl=min(abs(L[i][0] - L[j][0]) for i, j in pairs),
        l_range=max(x[0] for x in L) - min(x[0] for x in L),
        max_chroma=max(math.hypot(x[1], x[2]) for x in L),
        mean_l=sum(x[0] for x in L) / 4, mean_chroma=sum(math.hypot(x[1], x[2]) for x in L) / 4)
    m = {k: round(v, 1) for k, v in m.items()}
    m["grey_safe"] = m["min_dl"] >= 10
    m["cvd_safe"] = m["min_de_cvd"] >= 10
    m["mood"] = mood(colors, L, m)
    return m

def mood(colors, L, m):
    hues = [colorsys.rgb_to_hsv(*hex2rgb(c))[0] * 360 for c, x in zip(colors, L) if math.hypot(x[1], x[2]) > 12]
    warm = sum(1 for h in hues if h < 70 or h > 320); cool = sum(1 for h in hues if 160 <= h <= 290)
    earthy = sum(1 for c, x in zip(colors, L) if 15 <= colorsys.rgb_to_hsv(*hex2rgb(c))[0] * 360 <= 60 and math.hypot(x[1], x[2]) < 45)
    if m["mean_l"] < 45: return "dark"
    if m["mean_l"] > 76 and m["max_chroma"] < 55: return "pastel"
    if m["mean_chroma"] > 55: return "vivid"
    if earthy >= 2: return "earth"
    if cool >= 2 and cool > warm: return "cool"
    if warm >= 2: return "warm"
    return "muted"

def keep(p):
    m = p["metrics"]
    if "neon" in p.get("tags", []) or m["max_chroma"] > 95: return False
    if m["mood"] == "pastel":                 # fills only: text and lines stay in a dark ink, so no dark end is needed
        m["use"] = "fills only, with a dark ink"
        return m["min_de"] >= 10 and m["min_de_cvd"] >= 5 and m["l_range"] >= 12
    m["use"] = "fills, lines and accent"
    return m["min_de"] >= 12 and m["min_de_cvd"] >= 7 and m["l_range"] >= 35

def rank(p):
    m = p["metrics"]
    return math.log10(max(p["likes"], 1)) + 0.04 * min(m["min_de_cvd"], 30) + 0.02 * min(m["min_dl"], 25)

# ---------- theme ----------
def theme_roles(colors):
    """Map a palette onto the theme roles of themes.custom(): light end for panels, mid colours as block fills
    (tinted so dark text stays readable), the strongest colour that holds 3:1 on white as the accent, a dark ink."""
    by_l = sorted(colors, key=lambda c: lab(c)[0]); dark, light = by_l[0], by_l[-1]
    ink = dark if contrast(dark, "FFFFFF") >= 7 else mix(dark, "000000", 0.55)
    strong = [c for c in sorted(colors, key=lambda c: -math.hypot(*lab(c)[1:])) if contrast(c, "FFFFFF") >= 3] or [mix(dark, "000000", 0.3)]
    accent = strong[0]
    fills = [c if contrast(c, "222222") >= 4.5 else mix(c, "FFFFFF", 0.45) for c in by_l[1:]] + [mix(by_l[0], "FFFFFF", 0.6)]
    cats = [c if contrast(c, "FFFFFF") >= 1.6 else mix(c, "000000", 0.3) for c in sorted(colors, key=lambda c: lab(c)[0])]
    return dict(ink=ink, muted=mix(ink, "FFFFFF", 0.4), frame=mix(dark, "FFFFFF", 0.25), arrow=ink,
                panel_fill=mix(light, "FFFFFF", 0.55), block_fill="FFFFFF", block_line=mix(dark, "FFFFFF", 0.45),
                soft_fill=mix(light, "FFFFFF", 0.3), accent=accent, accent_fill=mix(accent, "FFFFFF", 0.78),
                fills=fills, categorical=cats)

# ---------- commands ----------
def load():
    return json.loads(DATA.read_text())["palettes"]

def pick(args):
    P = load()
    if args.mood: P = [p for p in P if p["metrics"]["mood"] == args.mood]
    if getattr(args, "grey_safe", False): P = [p for p in P if p["metrics"]["grey_safe"]]
    return P[:args.n]

def cmd_list(args):
    for p in pick(args):
        m = p["metrics"]
        print(f"{p['code']}  {' '.join('#' + c for c in p['colors'])}  {m['mood']:<6} likes {p['likes']:>6}  "
              f"dE {m['min_de']:>4} cvd {m['min_de_cvd']:>4} grey {'yes' if m['grey_safe'] else 'no ':<3}  {m.get('use', '')}  {p['url']}")

def cmd_sheet(args):
    from PIL import Image, ImageDraw, ImageFont
    P = pick(args); cols = 4; W, SW, H = 300, 66, 120
    rows = math.ceil(len(P) / cols); im = Image.new("RGB", (cols * W + 20, rows * H + 20), "white"); d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 13)
    except OSError: f = ImageFont.load_default()
    for k, p in enumerate(P):
        x, y = 10 + (k % cols) * W, 10 + (k // cols) * H
        for i, c in enumerate(p["colors"]):
            d.rounded_rectangle([x + i * SW, y, x + i * SW + SW - 6, y + 70], 8, fill="#" + c)
        m = p["metrics"]
        d.text((x, y + 76), f"{k + 1}. {p['code']}", fill="#222", font=f)
        d.text((x, y + 94), f"{m['mood']} · " + ("greyscale-safe · " if m["grey_safe"] else "") + f"{p['likes']} likes", fill="#777", font=f)
        print(f"{k + 1:>3}. {p['code']}  {' '.join('#' + c for c in p['colors'])}")
    im.save(args.out); print("wrote", args.out, len(P), "palettes")

def cmd_theme(args):
    P = {p["code"]: p for p in load()}
    colors = P[args.code]["colors"] if args.code in P else [args.code[i:i + 6].upper() for i in range(0, 24, 6)]
    roles = theme_roles(colors); roles["label"] = f"Color Hunt {args.code[:8]}"
    roles["description"] = f"From the Color Hunt palette {' '.join('#' + c for c in colors)} (colorhunt.co/palette/{args.code})."
    out = json.dumps(roles, indent=1); print(out)
    if args.json: Path(args.json).write_text(out)

def cmd_build(args):
    raw = json.loads(Path(args.raw).read_text()); out = []
    for p in raw.values():
        p = dict(p); p["metrics"] = score(p["colors"])
        if keep(p): out.append(p)
    out.sort(key=rank, reverse=True)
    for p in out: p.pop("age", None)
    from collections import Counter
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(dict(
        source="Color Hunt, https://colorhunt.co (palettes hand-picked by its users; hex codes and links only)",
        collected=len(raw), kept=len(out), rule="CIEDE2000 >= 12 between all four colours; >= 7 under protan and deutan simulation; lightness range >= 35; "
        "pastel palettes (fills only): >= 10, >= 5 and >= 12; chroma <= 95; no neon tag. Ranked by likes and figure-safety.",
        moods=dict(Counter(p["metrics"]["mood"] for p in out)), palettes=out), separators=(",", ":")))
    print(f"kept {len(out)} of {len(raw)} palettes ->", DATA)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("list", "sheet"):
        s = sub.add_parser(name)
        if name == "sheet": s.add_argument("out")
        s.add_argument("--mood", choices=MOODS); s.add_argument("--grey-safe", action="store_true"); s.add_argument("--n", type=int, default=12 if name == "list" else 24)
    s = sub.add_parser("theme"); s.add_argument("code"); s.add_argument("--json")
    s = sub.add_parser("build"); s.add_argument("raw")
    a = ap.parse_args(); {"list": cmd_list, "sheet": cmd_sheet, "theme": cmd_theme, "build": cmd_build}[a.cmd](a)
