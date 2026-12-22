"""Build the three teaser variants, lint them at ICDAR's limits (4.8 in, text >= 6 pt), render previews and greyscale
copies, keep the pick in best/ and a preview of each in variants/, and draw compare.png.
Usage: python make.py [PICK]   (needs macOS Quick Look for previews; Chrome for compare.png)"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
import teaser as T
HERE = Path(__file__).resolve().parent
S = T.ROOT / "skills/paper-figures/scripts"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PICK = sys.argv[1] if len(sys.argv) > 1 else "B"

def quant(src, dst, width=None):
    im = Image.open(src).convert("RGB")
    if width and im.width > width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    # 240 colours from the image plus the exact class colours, so the small legend swatches keep their true colour
    q = im.quantize(colors=240, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = q.getpalette()[:240 * 3]
    for _, h in T.CLASSES: pal += [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    pi = Image.new("P", (1, 1)); pi.putpalette(pal + [0] * (768 - len(pal)))
    im.quantize(palette=pi, dither=Image.Dither.NONE).save(dst, optimize=True)

def build(v, d):
    T.export(v, d)
    out = subprocess.run([sys.executable, S / "lint_figure.py", d / "figure.drawio", "--out", d / "figure_lint.txt",
                          "--width-in", "4.8", "--venue", "icdar"], capture_output=True, text=True).stdout
    subprocess.run([sys.executable, S / "render_preview.py", d / "figure.drawio", d / "figure_preview.png", "1600"],
                   check=True, capture_output=True)
    Image.open(d / "figure_preview.png").convert("L").save(d / "figure_gray.png")
    return [ln for ln in out.splitlines() if ln.startswith("lint:")][-1]

if __name__ == "__main__":
    tmp = Path(tempfile.mkdtemp()); (HERE / "variants").mkdir(exist_ok=True); res = {}
    for v in "ABC":
        res[v] = build(v, tmp / v); print(v, res[v])
        quant(tmp / v / "figure_preview.png", HERE / "variants" / f"{v}_preview.png", 1100)
    best = HERE / "best"; best.mkdir(exist_ok=True)
    for f in ("figure.pptx", "figure.drawio", "figure_lint.txt"): shutil.copy(tmp / PICK / f, best / f)
    quant(tmp / PICK / "figure_preview.png", best / "figure_preview.png"); quant(tmp / PICK / "figure_gray.png", best / "figure_gray.png")
    cards = "".join(
        f"<div class='card{' pick' if v == PICK else ''}'><div class=cap><b>{v}</b>&nbsp; {T.NAMES[v]}"
        f"<span class=meta>{'★ the pick · ' if v == PICK else ''}{'lint clean' if ' 0 finding' in res[v] else res[v]}</span></div>"
        f"<img src='{(tmp / v / 'figure_preview.png').as_uri()}'></div>" for v in "ABC")
    html = ("<html><head><meta charset=utf-8><style>*{box-sizing:border-box;margin:0}body{font-family:-apple-system,Helvetica,Arial;"
            "background:#F4F5F2;color:#1F2A22;padding:28px;width:1600px}h1{font-size:30px;margin-bottom:6px}p{color:#5B6660;font-size:16px;margin-bottom:18px}"
            ".grid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;align-items:start}.card{background:#fff;border-radius:14px;padding:14px;border:3px solid transparent}"
            ".pick{border-color:#2F6B3A}.cap{display:flex;font-size:15px;margin-bottom:10px}.meta{margin-left:auto;color:#2F6B3A;font-weight:600;font-size:13px}"
            "img{width:100%;display:block}</style></head><body><h1>Teaser (Figure 1): three layouts, one pick</h1>"
            "<p>Segmenting France Across Four Centuries (ICDAR 2025, arXiv:2505.24824, CC BY 4.0). Images and numbers from the paper; layouts ours. Linted at ICDAR size (4.8 in).</p>"
            f"<div class=grid>{cards}</div></body></html>")
    (tmp / "c.html").write_text(html)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1600,900",
                    "--force-device-scale-factor=1.125", f"--screenshot={tmp / 'c.png'}", (tmp / "c.html").as_uri()], check=True, capture_output=True)
    from PIL import ImageChops
    im = Image.open(tmp / "c.png").convert("RGB"); bg = Image.new("RGB", im.size, im.getpixel((2, im.height - 2)))
    im.crop((0, 0, im.width, ImageChops.difference(im, bg).getbbox()[3] + 30)).save(tmp / "c.png")
    quant(tmp / "c.png", HERE / "compare.png", 1800); print("tmp", tmp)
