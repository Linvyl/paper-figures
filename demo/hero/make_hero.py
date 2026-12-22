"""Five candidate hero images for the README, rendered with headless Chrome.

Every figure shown was made with the skill from a CC BY 4.0 paper (see demo/kinds/*/README.md);
each image carries its sources in a credit line.

    python3 make_hero.py          # writes options/*.png (hero_session.png is the README hero)
"""
import subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageChops

HERE = Path(__file__).resolve().parent
DEMO = HERE.parent
K = DEMO / "kinds"
OUT = HERE / "options"
ASSETS = HERE / "assets"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

SRC = {
    "teaser": ("Teaser", "ICDAR 2025", "López-Rauhut, Zhou, Aubry, Landrieu, “Segmenting France Across Four Centuries”, ICDAR 2025, arXiv:2505.24824 (maps: IGN)"),
    "method": ("Method", "MICCAI 2025", "Mehta et al., “CF-Seg: Counterfactuals meet Segmentation”, MICCAI 2025, arXiv:2506.16213"),
    "architecture": ("Architecture", "ICDAR 2024", "Zhu, Gao, Zhao, “ICAL: Implicit Character-Aided Learning for Enhanced Handwritten Mathematical Expression Recognition”, ICDAR 2024, arXiv:2405.09032"),
    "qualitative": ("Qualitative", "ICCV 2025", "Pham, Le, Xie, Mandt, “GeoDiff: Geometry-Guided Diffusion for Metric Depth Estimation”, ICCV 2025, arXiv:2510.18291 (scene: Booster)"),
    "chart": ("Results chart", "MICCAI 2024", "Isensee et al., “nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation”, MICCAI 2024, arXiv:2404.09556"),
    "dataset": ("Study data", "MICCAI 2025", "Peltekian et al., “Imaging-Based Mortality Prediction in Patients with Systemic Sclerosis”, MICCAI 2025, arXiv:2509.23530"),
    "motivation": ("Motivation", "MICCAI 2023", "Lin, Wei, Gupta, Liu, Sun, Pfister, “Structure-Preserving Instance Segmentation via Skeleton-Aware Distance Transform”, MICCAI 2023, arXiv:2310.05262"),
}
IMG = {k: (K / k / "best" / "figure_preview.png") for k in SRC if k != "method"}
IMG["method"] = DEMO / "walkthrough" / "build" / "figure_preview.png"


def uri(p): return Path(p).resolve().as_uri()
def aspect(p): w, h = Image.open(p).size; return w / h


def credits(keys, extra=""):
    items = "".join(f"<li><b>{SRC[k][0]}</b> from {SRC[k][2]}</li>" for k in keys)
    return (f"<div class=credit>Every figure here was made with paper-figures from an open-access paper licensed CC BY 4.0: "
            f"images, names and numbers come from each paper{' (the motivation maps are our illustration of that paper&#39;s method)' if 'motivation' in keys else ''}, the figure designs are ours, and we are not affiliated with or endorsed by the authors."
            f"{extra}<ul>{items}</ul></div>")


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html{background:#123456}
body{width:1200px;font-family:-apple-system,'SF Pro Display','Helvetica Neue',Arial,sans-serif;color:#1d2430;
 background:linear-gradient(135deg,#f7f4ee 0%,#eef2f6 100%);padding:34px 36px 26px}
h1{font-size:34px;letter-spacing:-.5px;font-weight:800}
h1 em{font-style:normal;background:linear-gradient(90deg,#2b59c3,#c2185b);-webkit-background-clip:text;color:transparent}
.sub{font-size:16px;color:#566070;margin:6px 0 22px;line-height:1.4}
.card{background:#fff;border-radius:16px;box-shadow:0 6px 22px rgba(30,40,60,.10),0 1px 3px rgba(30,40,60,.08);padding:12px;overflow:hidden;position:relative}
.card img{display:block;width:100%}
.chip{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.3px;padding:4px 10px;border-radius:999px;background:#1d2430;color:#fff;margin:0 6px 8px 0}
.chip.v{background:#eef1f6;color:#3a4558}
.chip.ok{background:#e3f4e8;color:#1e6b38}
.row{display:flex;gap:16px;margin-bottom:16px}
.credit{font-size:10.5px;color:#7a8394;line-height:1.45;margin-top:14px}
.credit ul{list-style:none;columns:2;column-gap:28px;margin-top:4px}
.credit li{break-inside:avoid}
.arrow{font-size:46px;color:#9aa6b8;align-self:center;padding:0 4px}
.bubble{background:#1d2430;color:#fff;border-radius:18px 18px 18px 4px;padding:14px 16px;font-size:15px;line-height:1.4}
.q{background:#f2f4f8;border-radius:10px;padding:8px 10px;font-size:12.5px;margin-top:8px;color:#3a4558}
.q b{color:#1d2430}
.step{font-size:12px;font-weight:800;letter-spacing:1.2px;color:#2b59c3;text-transform:uppercase;margin-bottom:8px}
"""


def page(body): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"


def justified(keys, width, gap=16, pad=24, label=True):
    """One row of cards, all the same height, widths following each image's aspect ratio (no cropping)."""
    a = [aspect(IMG[k]) for k in keys]
    h = (width - gap * (len(keys) - 1) - pad * len(keys)) / sum(a)
    cells = []
    for k, ai in zip(keys, a):
        chips = f"<span class=chip>{SRC[k][0]}</span><span class='chip v'>{SRC[k][1]}</span>" if label else ""
        cells.append(f"<div class=card style='width:{ai * h + pad:.1f}px'>{chips}<img src='{uri(IMG[k])}' style='height:{h:.1f}px;object-fit:contain'></div>")
    return f"<div class=row>{''.join(cells)}</div>"


def option1():
    body = ("<h1>Every kind of paper figure, <em>in your paper's own look</em></h1>"
            "<div class=sub>Seven figures the skill built from seven open-access papers at MICCAI, ICCV and ICDAR: "
            "real images and numbers from each paper, every label traced to it, every figure lint-clean at the venue's size.</div>"
            + justified(["teaser", "dataset"], 1128) + justified(["qualitative", "chart"], 1128)
            + justified(["architecture", "motivation", "method"], 1128)
            + credits(["teaser", "dataset", "qualitative", "chart", "architecture", "motivation", "method"]))
    return page(body)


def option2():
    p1 = ASSETS / "teaser_paper_p1.png"
    body = ("<h1>From your paper <em>to a Figure 1 people stop at</em></h1>"
            "<div class=sub>The skill reads the paper, asks four questions, offers options and builds an editable figure: "
            "here, a teaser for an ICDAR 2025 paper on segmenting French maps across four centuries.</div>"
            "<div class=row style='align-items:stretch'>"
            f"<div class=card style='width:330px'><div class=step>1 · the paper</div><img src='{uri(p1)}' style='border:1px solid #e3e6ec;border-radius:6px'>"
            "<div class=step style='margin-top:16px'>what it took from it</div>"
            "<div class=q><b>Table 1</b> four map collections and their dates</div>"
            "<div class=q><b>Sec. 3</b> 548,305 km² aligned · 22,878 km² labelled by hand</div>"
            "<div class=q><b>Fig. 8</b> the État-Major mosaic of France</div>"
            "<div class=q><b>Fig. 1</b> map tiles and their four-class segmentation</div></div>"
            "<div class=arrow>→</div>"
            f"<div class=card style='flex:1'><div class=step>2 · the figure, ICDAR 4.8 in, editable .pptx / .drawio</div>"
            f"<img src='{uri(IMG['teaser'])}'>"
            "<div style='margin-top:10px'><span class='chip ok'>lint: 0 findings</span><span class='chip ok'>text ≥ 6.5 pt in print</span>"
            "<span class='chip ok'>reads in greyscale</span><span class='chip ok'>notation table + image sources</span></div></div></div>"
            + credits(["teaser"], " The top of its first page is shown under the paper's CC BY 4.0 licence."))
    return page(body)


def option3():
    import json
    man = json.loads((DEMO / "palettes" / "manifest.json").read_text())
    res = [r for r in man["results"] if r["layout"] == "A" and r["name"] != "A_one"][:8]
    cells = []
    for r in res:
        pal = r["palette"]
        sw = "".join(f"<span style='display:inline-block;width:18px;height:18px;border-radius:5px;margin-right:4px;background:#{c}'></span>" for c in pal["colors"])
        img = DEMO / "palettes" / "out" / r["name"] / "figure_preview.png"
        cells.append(f"<div class=card style='padding:10px'><div style='display:flex;align-items:center;margin-bottom:8px'>{sw}"
                     f"<span style='font-size:12.5px;font-weight:700;margin-left:6px'>{pal['label'].replace('Color Hunt · ', '')}</span></div>"
                     f"<img src='{uri(img)}'></div>")
    grid = "<div style='display:grid;grid-template-columns:repeat(4,1fr);gap:14px'>" + "".join(cells) + "</div>"
    body = ("<h1>One figure, <em>923 colour templates</em></h1>"
            "<div class=sub>No reference figure? Pick a palette on your own draft. 923 popular Color Hunt palettes pass the figure checks "
            "(distinct for colour-blind readers, a dark and a light end, no neon); the same script redraws in any of them, lint-clean.</div>"
            + grid + credits(["method"], " Palettes: Color Hunt (colorhunt.co, Gal Shir and its users); hex codes only, not affiliated."))
    return page(body)


def option4():
    var = K / "teaser" / "variants"
    th = "".join(f"<div style='position:relative;margin-bottom:8px'><img src='{uri(var / (v + '_preview.png'))}' style='border-radius:6px;border:{'3px solid #2b59c3' if v == 'B' else '1px solid #e3e6ec'}'>"
                 f"<span class=chip style='position:absolute;bottom:0;right:2px;{'background:#2b59c3' if v == 'B' else ''}'>{v}{' ✓ picked' if v == 'B' else ''}</span></div>" for v in "ABC")
    body = ("<h1>Ask, pick, get <em>an editable, venue-ready figure</em></h1>"
            "<div class=sub>A real session, start to finish: four questions in one message, three lint-clean options, then the figure "
            "with its notation table, image sources and review log.</div>"
            "<div class=row style='align-items:stretch'>"
            "<div class=card style='width:300px'><div class=step>1 · you ask</div>"
            "<div class=bubble>Make a Figure 1 for our ICDAR paper: segmenting France's maps across four centuries.</div>"
            "<div class=step style='margin-top:14px'>2 · it asks, once</div>"
            "<div class=q><b>Kind?</b> teaser · method · results …</div><div class=q><b>Venue?</b> ICDAR → 4.8 in, ≥ 6 pt, greyscale</div>"
            "<div class=q><b>Look?</b> your references, or a palette</div><div class=q><b>Images?</b> the paper's own maps</div></div>"
            f"<div class=card style='width:230px'><div class=step>3 · you pick</div>{th}</div>"
            f"<div class=card style='flex:1'><div class=step>4 · you get</div><img src='{uri(IMG['teaser'])}'>"
            "<div style='margin-top:10px'><span class='chip ok'>.pptx + .drawio</span><span class='chip ok'>lint: 0 findings</span>"
            "<span class='chip ok'>every label sourced</span></div></div></div>"
            + credits(["teaser"], " The request and answers were played by us."))
    return page(body)


def option5():
    def col(k, venue, rule):
        return (f"<div class=card style='flex:{aspect(IMG[k]):.2f}'><span class=chip>{venue}</span><span class='chip v'>{SRC[k][0]}</span>"
                f"<div style='font-size:12px;color:#566070;margin:0 0 8px'>{rule}</div><img src='{uri(IMG[k])}'></div>")
    body = ("<h1>Three venues, <em>three sets of rules, one skill</em></h1>"
            "<div class=sub>Learned from 6,219 figures of accepted MICCAI, ICCV and ICDAR papers: width, text size and greyscale rules are checked "
            "for each venue, and the style suggestions come from what that venue's papers print.</div>"
            "<div class=row style='align-items:flex-start'>"
            + col("dataset", "MICCAI", "Springer LNCS · 4.8 in · text ≥ 6 pt · must read in greyscale")
            + col("qualitative", "ICCV", "CVF two-column · 6.875 in · text to match 10 pt body")
            + "</div><div class=row style='align-items:flex-start'>"
            + col("teaser", "ICDAR", "Springer LNCS · 4.8 in · text ≥ 6 pt · greyscale")
            + col("chart", "MICCAI", "results chart from the paper's Table 1 · 4.8 in")
            + "</div>" + credits(["dataset", "qualitative", "teaser", "chart"]))
    return page(body)


def render(html, png):
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / "p.html"; f.write_text(html)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--screenshot={png}",
                        "--window-size=1200,4000", "--force-device-scale-factor=1.5", "--allow-file-access-from-files",
                        f.as_uri()], check=True, capture_output=True)
    im = Image.open(png).convert("RGB")
    bg = Image.new("RGB", im.size, (0x12, 0x34, 0x56))
    box = ImageChops.difference(im, bg).getbbox()
    im = im.crop((0, 0, im.width, box[3]))
    im = im.resize((1800, round(im.height * 1800 / im.width)), Image.LANCZOS)
    im.save(png, optimize=True)
    print("wrote", png, im.size)


def paper_page():
    p = ASSETS / "teaser_paper_p1.png"
    if p.exists(): return
    import fitz
    ASSETS.mkdir(exist_ok=True)
    doc = fitz.open("/Users/linhvy/Downloads/paper-figures-skills/venue_library/icdar/pdf/2505.24824.pdf")
    pix = doc[0].get_pixmap(dpi=110, clip=fitz.Rect(90, 95, 520, 470)); pix.save(p)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    paper_page()
    names = {option4: "hero_session", option1: "gallery_all_kinds", option2: "paper_to_figure",
             option3: "one_figure_many_palettes", option5: "three_venues"}
    for fn, name in names.items():
        render(fn(), OUT / f"{name}.png")
