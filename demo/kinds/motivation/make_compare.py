"""compare.png: the three variants side by side, the pick marked.  Run after build_all.py."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
HERE = Path(__file__).resolve().parent
def q(im, p): im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(p, optimize=True)
names = {"A": "A · two rows, same geometry (authors' colours)", "B": "B · energy profile (Color Hunt cool)",
         "C": "C · three columns (Color Hunt warm) - picked"}
ims = []
for v in "ABC":
    im = Image.open(HERE / f"out/{v}/figure_preview.png").convert("RGB"); im.thumbnail((1200, 1200)); q(im, HERE / f"variants/{v}.png"); ims.append(im)
for f in ("figure_preview.png", "figure_gray.png"): q(Image.open(HERE / f"out/C/{f}").convert("RGB"), HERE / f"best/{f}")
F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 30); f2 = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 22)
W, pad = 1800, 30; cw = (W - pad * 4) // 3
th = [im.resize((cw, round(im.height * cw / im.width)), Image.LANCZOS) for im in ims]
H = max(t.height for t in th) + 170
C = Image.new("RGB", (W, H), "#F4F5F2"); d = ImageDraw.Draw(C)
d.text((pad, 22), "Motivation figure, three variants: SDT (MICCAI 2023, arXiv:2310.05262, CC BY 4.0)", font=F, fill="#1F2A22")
for i, (v, t) in enumerate(zip("ABC", th)):
    x, y, pick = pad + i * (cw + pad), 110, v == "C"
    d.rounded_rectangle([x - 10, y - 10, x + cw + 10, y + t.height + 10], 14, fill="white", outline="#B31312" if pick else "#DDDDDD", width=5 if pick else 1)
    C.paste(t, (x, y)); d.text((x, y - 44), names[v], font=f2, fill="#B31312" if pick else "#333333")
d.text((pad, H - 46), "All three lint clean at MICCAI size (4.8 in, smallest text 6.2 pt). Picked C: three equal columns, one verdict each, the paper's numbers under each.",
       font=f2, fill="#555555")
q(C, HERE / "compare.png"); print("wrote compare.png", C.size)
