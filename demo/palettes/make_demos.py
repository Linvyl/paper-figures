"""Two demos built from the Color Hunt reference palettes (skills/paper-figures/assets/library/palettes.json):
  1. one figure, many colour templates: layout A of the CF-Seg figure in the authors' colours and the top palette of each mood
  2. one colour template, many layouts: one palette, layouts A-D
plus a sheet of the kept palettes. Every variant is a real figkit build, linted at MICCAI size (4.8 in).
Usage: python make_demos.py            (writes out/ and sheets/*.png; needs Google Chrome for the sheets)"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageChops

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cfseg_layouts as C
S = C.ROOT / "skills/paper-figures/scripts"
P = C.P
OUT, SHEETS = HERE / "out", HERE / "sheets"
SHEETS.mkdir(exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LIB = P.load()

def best(mood): return next(p for p in LIB if p["metrics"]["mood"] == mood)
CHOICES = [dict(code="authors", colors=C.AUTHORS, label="The authors' Fig. 2", mood="reference", url="https://arxiv.org/abs/2506.16213", likes=None)]
for m in ["pastel", "muted", "cool", "warm", "earth", "vivid", "dark"]:
    try: p = best(m)
    except StopIteration: continue
    CHOICES.append(dict(code=p["code"], colors=p["colors"], label=f"Color Hunt · {m}", mood=m, url=p["url"], likes=p["likes"]))
ONE = next(c for c in CHOICES if c["mood"] == "cool")          # the palette for demo 2

def build(colors, layout, name):
    d = OUT / name; C.export(colors, layout, d)
    lint = subprocess.run([sys.executable, S / "lint_figure.py", d / "figure.drawio", "--out", d / "figure_lint.txt", "--width-in", "4.8", "--venue", "miccai"],
                          capture_output=True, text=True).stdout
    subprocess.run([sys.executable, S / "render_preview.py", d / "figure.drawio", d / "figure_preview.png", "1600"], check=True, capture_output=True)
    Image.open(d / "figure_preview.png").convert("L").save(d / "figure_gray.png")
    last = [ln for ln in lint.splitlines() if ln.startswith("lint:")][-1]
    return dict(name=name, layout=layout, lint=last, findings=int(last.split(";")[1].split()[0]), preview=(d / "figure_preview.png").as_uri(),
                gray=(d / "figure_gray.png").as_uri())

CSS = """*{box-sizing:border-box;margin:0;padding:0}body{font-family:-apple-system,BlinkMacSystemFont,Inter,Helvetica,Arial,sans-serif;background:#F4F5F2;color:#1F2A22;padding:30px;width:1600px}
h1{font-size:30px;letter-spacing:-.4px}.sub{color:#5B665D;font-size:17px;margin:4px 0 22px}.grid{display:grid;gap:18px}
.card{background:#fff;border-radius:16px;box-shadow:0 1px 2px rgba(0,0,0,.05),0 6px 20px rgba(0,0,0,.06);padding:14px}
.cap{display:flex;align-items:center;gap:10px;margin-bottom:10px;font-size:15px}.sw{display:inline-block;width:26px;height:26px;border-radius:7px;border:1px solid rgba(0,0,0,.08)}
.meta{color:#6B7A6E;font-size:13px;margin-left:auto}.ok{color:#2F6B3A;font-weight:600}img{display:block;width:100%}"""

def sheet(name, title, sub, cards, cols, h=3000):
    doc = f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body><h1>{title}</h1><div class=sub>{sub}</div>" \
          f"<div class=grid style='grid-template-columns:repeat({cols},1fr)'>{''.join(cards)}</div></body></html>"
    f = Path(tempfile.mkdtemp()) / "p.html"; f.write_text(doc); png = SHEETS / f"{name}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size=1600,{h}", "--force-device-scale-factor=1.5",
                    "--allow-file-access-from-files", f"--screenshot={png}", f.as_uri()], check=True, capture_output=True)
    im = Image.open(png).convert("RGB"); bg = Image.new("RGB", im.size, im.getpixel((2, im.height - 2)))
    box = ImageChops.difference(im, bg).getbbox(); im = im.crop((0, 0, im.width, min(im.height, box[3] + 40)))
    im = im.resize((1800, round(im.height * 1800 / im.width)), Image.LANCZOS)
    im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(png, optimize=True); print("wrote", png, im.size)

def swatches(cols): return "".join(f"<span class=sw style='background:#{c}'></span>" for c in cols)
def palrow(p):
    bars = "".join(f"<span style='flex:1;height:34px;border-radius:6px;background:#{c}'></span>" for c in p["colors"])
    tag = ("grey ✓ " if p["metrics"]["grey_safe"] else "") + f"{p['likes'] // 1000}k ♥"
    return f"<div style='display:flex;gap:4px;margin:6px 0;align-items:center'>{bars}<span style='width:92px;flex:none;white-space:nowrap;text-align:right;font-size:12px;color:#6B7A6E'>{tag}</span></div>"
def lintcell(r): return "<span class=ok>lint clean</span>" if r["findings"] == 0 else f"lint: {r['findings']} finding(s)"

if __name__ == "__main__":
    if OUT.exists(): shutil.rmtree(OUT)
    manifest = dict(palettes=[], one_palette=None, results=[])
    # demo 1
    cards = []
    for ch in CHOICES:
        r = build(ch["colors"], "A", f"A_{ch['code'][:8]}"); r.update(palette=ch); manifest["results"].append(r)
        cards.append(f"<div class=card><div class=cap>{swatches(ch['colors'])}<b>{ch['label']}</b><span class=meta>{lintcell(r)}</span></div><img src='{r['preview']}'></div>")
    sheet("one_figure_many_palettes", "One figure, many colour templates",
          "The CF-Seg method figure (layout A) in the authors' colours and the top Color Hunt palette of each mood. Same script, only the four colours change; every variant linted at MICCAI size.",
          cards, 2, 4200)
    # demo 2
    cards = []
    for L in "ABCD":
        r = build(ONE["colors"], L, f"{L}_one"); r.update(palette=ONE); manifest["results"].append(r)
        cards.append(f"<div class=card><div class=cap><b>Layout {L}</b> · {C.NAMES[L]}<span class=meta>{lintcell(r)}</span></div><img src='{r['preview']}'></div>")
    sheet("one_palette_many_layouts", "One colour template, many layouts",
          f"One Color Hunt palette ({' '.join('#' + c for c in ONE['colors'])}, colorhunt.co/palette/{ONE['code']}), the same content in four layouts.",
          cards, 2, 2600)
    # palette sheet
    import collections
    by = collections.defaultdict(list)
    for p in LIB: by[p["metrics"]["mood"]].append(p)
    cards = []
    for m in P.MOODS:
        rows = "".join(palrow(p) for p in by[m][:8])
        cards.append(f"<div class=card><div class=cap><b style='text-transform:capitalize'>{m}</b><span class=meta>{len(by[m])} kept</span></div>{rows}</div>")
    meta = json.loads(P.DATA.read_text())
    sheet("palette_library", "Reference palettes from Color Hunt, kept for figures",
          f"{meta['kept']} of {meta['collected']} popular palettes pass the figure checks (distinct for normal and colour-blind vision, a dark and a light end, no neon). Top 8 per mood; ‘grey ✓’ = the four colours also differ in greyscale.",
          cards, 4, 2400)
    manifest["palettes"] = CHOICES; manifest["one_palette"] = ONE
    for r in manifest["results"]: r.pop("preview"); r.pop("gray")
    (HERE / "manifest.json").write_text(json.dumps(manifest, indent=1)); print("manifest written")
