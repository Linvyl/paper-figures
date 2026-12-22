"""Build the three variants, lint them at ICCV double-column width (6.875 in), render previews, and make compare.png.
Usage: python build_variants.py [PICK]   (PICK = A, B or C: copied to best/ and marked on compare.png)"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
S = HERE.parents[2] / "skills/paper-figures/scripts"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
NOTES = {"A": "Grid: two scenes × six columns", "B": "Hero + zoom: one scene, the same region zoomed for every method",
         "C": "Hero + 2×3: GT beside GeoDiff, baselines below, numbers in a card"}

def q(im, path, width=None):
    if width and im.width > width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(path, optimize=True)

def build(v, d):
    subprocess.run([sys.executable, HERE / "geodiff_qualitative.py", v, d], check=True)
    out = subprocess.run([sys.executable, S / "lint_figure.py", d / "figure.drawio", "--out", d / "figure_lint.txt", "--width-in", "6.875",
                          "--venue", "iccv"], capture_output=True, text=True).stdout
    subprocess.run([sys.executable, S / "render_preview.py", d / "figure.drawio", d / "figure_preview.png", "1800"], check=True, capture_output=True)
    Image.open(d / "figure_preview.png").convert("L").save(d / "figure_gray.png")
    return [ln for ln in out.splitlines() if ln.startswith("lint:")][-1]

if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else None
    tmp = Path(tempfile.mkdtemp()); (HERE / "variants").mkdir(exist_ok=True); lints = {}
    for v in "ABC":
        lints[v] = build(v, tmp / v); print(v, lints[v])
        q(Image.open(tmp / v / "figure_preview.png"), HERE / "variants" / f"variant_{v}.png", 1600)
    (HERE / "variants" / "lint.txt").write_text("".join(f"{v}: {lints[v]}\n" for v in "ABC"))
    if pick:
        b = HERE / "best"; shutil.rmtree(b, ignore_errors=True); b.mkdir()
        for f in ("figure.pptx", "figure.drawio", "figure_lint.txt"): shutil.copy(tmp / pick / f, b / f)
        q(Image.open(tmp / pick / "figure_preview.png"), b / "figure_preview.png", 1800)
        q(Image.open(tmp / pick / "figure_gray.png"), b / "figure_gray.png", 1800)
        cards = "".join(
            f"<div class='card{' pick' if v == pick else ''}'><div class=cap><b>Variant {v}</b>&nbsp;· {NOTES[v]}"
            f"<span class=meta>{'★ picked · ' if v == pick else ''}{lints[v].split(';')[-1].strip()}</span></div>"
            f"<img src='{(HERE / 'variants' / f'variant_{v}.png').as_uri()}'></div>" for v in "ABC")
        css = ("*{box-sizing:border-box;margin:0}body{font-family:-apple-system,Helvetica,Arial,sans-serif;background:#F4F5F2;color:#1F2A33;padding:28px;width:1600px}"
               "h1{font-size:28px}.sub{color:#5E6B75;font-size:16px;margin:4px 0 20px}.card{background:#fff;border-radius:14px;padding:14px;margin-bottom:18px;"
               "box-shadow:0 4px 16px rgba(0,0,0,.06);border:2px solid transparent}.pick{border-color:#0F4C75}.cap{display:flex;font-size:15px;margin-bottom:10px}"
               ".meta{margin-left:auto;color:#0F4C75;font-weight:600;font-size:14px}img{width:100%;display:block}")
        html = (f"<!doctype html><meta charset=utf-8><style>{css}</style><h1>Qualitative comparison: three variants</h1>"
                f"<div class=sub>GeoDiff (Pham et al., ICCV 2025, CC BY 4.0) on Booster, linted at ICCV double-column width (6.875 in).</div>{cards}")
        f = tmp / "c.html"; f.write_text(html); png = tmp / "c.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1600,3200", "--force-device-scale-factor=1",
                        "--allow-file-access-from-files", f"--screenshot={png}", f.as_uri()], check=True, capture_output=True)
        im = Image.open(png).convert("RGB"); px = im.load()
        bottom = max(y for y in range(im.height) if any(px[x, y] != px[2, im.height - 2] for x in range(0, im.width, 7)))
        q(im.crop((0, 0, im.width, min(im.height, bottom + 30))), HERE / "compare.png", 1600)
        print("best:", pick)
