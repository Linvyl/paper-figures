"""Build the three variants, lint each at MICCAI size, render previews and greyscale images, and draw compare.png.
Usage: python make_variants.py [BEST]   (BEST defaults to the pick, B; work files go to a temporary folder)"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
S = HERE.parents[2] / "skills/paper-figures/scripts"
sys.path.insert(0, str(HERE)); import ssc_data as D

BEST = sys.argv[1] if len(sys.argv) > 1 else "B"
NAMES = {"A": "A  vertical flow", "B": "B  story bands", "C": "C  compact two columns"}
WORK = Path(tempfile.mkdtemp(prefix="ssc_")); (HERE / "variants").mkdir(exist_ok=True)

def q(im, path, width=None):
    if width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(path, optimize=True)

lints = {}
for v in "ABC":
    d = WORK / v; D.export(v, d)
    out = subprocess.run([sys.executable, S / "lint_figure.py", d / "figure.drawio", "--out", d / "figure_lint.txt",
                          "--width-in", "4.8", "--venue", "miccai"], capture_output=True, text=True).stdout
    lints[v] = [ln for ln in out.splitlines() if ln.startswith("lint:")][-1]; print(v, lints[v])
    subprocess.run([sys.executable, S / "render_preview.py", d / "figure.drawio", d / "figure_preview.png", "1600"], check=True,
                   capture_output=True)
    Image.open(d / "figure_preview.png").convert("L").save(d / "figure_gray.png")
    q(Image.open(d / "figure_preview.png"), HERE / "variants" / f"variant_{v}.png", 1200)

best = HERE / "best"; best.mkdir(exist_ok=True)
for f in ("figure.pptx", "figure.drawio", "figure_lint.txt"): shutil.copy(WORK / BEST / f, best / f)
q(Image.open(WORK / BEST / "figure_preview.png"), best / "figure_preview.png")
Image.open(WORK / BEST / "figure_gray.png").convert("L").quantize(64, dither=Image.Dither.NONE).save(best / "figure_gray.png", optimize=True)

# compare sheet: three previews side by side at equal width, the pick framed
cw, pad, head = 580, 20, 70
ims = [Image.open(WORK / v / "figure_preview.png").convert("RGB") for v in "ABC"]
ims = [im.resize((cw, round(im.height * cw / im.width)), Image.LANCZOS) for im in ims]
H = max(im.height for im in ims) + head + 2 * pad + 30
sheet = Image.new("RGB", (3 * cw + 4 * pad, H), "#F4F5F2"); d = ImageDraw.Draw(sheet)
try: f, fb = (ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 18),
              ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 20))
except OSError: f = fb = ImageFont.load_default()
for i, (v, im) in enumerate(zip("ABC", ims)):
    x = pad + i * (cw + pad)
    d.text((x, pad), NAMES[v] + ("   (picked)" if v == BEST else ""), fill="#B31312" if v == BEST else "#222", font=fb)
    d.text((x, pad + 28), lints[v].replace("lint: ", ""), fill="#5B665D", font=f)
    sheet.paste(im, (x, head + pad))
    if v == BEST: d.rectangle([x - 6, head + pad - 6, x + cw + 6, head + pad + im.height + 6], outline="#B31312", width=4)
q(sheet, HERE / "compare.png", min(1800, sheet.width))
print("best:", BEST)
