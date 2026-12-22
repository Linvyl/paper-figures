"""Crop the images this demo uses from the paper's PDF (arXiv:2505.24824, CC BY 4.0) at the embedded resolution.
Fig. 1 (p. 2): four aligned map tiles (18th, 19th, 20th, 21st c.) and their four segmentations.
Fig. 8 (p. 15): the whole-France mosaic of the État-Major collection (its first column, middle row).
Our changes: centre-cropped to a square, resized, and (split_*.png) the map and its segmentation joined along the diagonal.
Usage: python prep_images.py PATH/TO/2505.24824.pdf"""
import sys
from pathlib import Path
import fitz
from PIL import Image, ImageDraw
OUT = Path(__file__).resolve().parent / "images"; OUT.mkdir(exist_ok=True)
doc = fitz.open(sys.argv[1])

def raw(xref):
    pix = fitz.Pixmap(doc, xref)
    if pix.n - pix.alpha > 3: pix = fitz.Pixmap(fitz.csRGB, pix)
    return Image.frombytes("RGB" if not pix.alpha else "RGBA", (pix.width, pix.height), pix.samples).convert("RGB")

def square(im, n=560):
    s = min(im.size); l, t = (im.width - s) // 2, (im.height - s) // 2
    return im.crop((l, t, l + s, t + s)).resize((n, n), Image.LANCZOS)

ERAS = ["18th", "19th", "20th", "21st"]
MAPS, SEGS = [12, 13, 14, 15], [16, 17, 18, 19]          # image xrefs on page 2 (Fig. 1), left to right
for era, m, s in zip(ERAS, MAPS, SEGS):
    a, b = square(raw(m)), square(raw(s))
    n = a.width; mask = Image.new("L", (n, n), 0); ImageDraw.Draw(mask).polygon([(n, 0), (n, n), (0, n)], fill=255)
    sp = a.copy(); sp.paste(b, (0, 0), mask)
    ImageDraw.Draw(sp).line([(n, 0), (0, n)], fill="white", width=max(4, n // 120))
    sp.save(OUT / f"split_{era}.jpg", quality=85)
# the hero mosaic of layout B with its white page made transparent, so it sits on the tinted panel
im = raw(524).convert("RGBA"); px = [(r, g, b, 0 if min(r, g, b) > 238 else 255) for r, g, b, _ in im.getdata()]
im.putdata(px); im.quantize(colors=255, method=Image.Quantize.FASTOCTREE).save(OUT / "france_etat_major.png", optimize=True)
print(sorted(p.name for p in OUT.iterdir()))
