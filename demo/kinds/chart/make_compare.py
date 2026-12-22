#!/usr/bin/env python3
"""Put the three variants side by side (compare.png, pick framed) and copy the pick to best/. Run after make_chart.py."""
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
NAMES = [("A_ranking", "A  Ranking of the six-dataset mean"), ("B_delta", "B  Difference to nnU-Net (org.) per dataset"),
         ("C_cost", "C  Accuracy against training time")]
PICK = "A_ranking"
colw, pad, head = 580, 20, 70
ims = []
for n, _ in NAMES:
    im = Image.open(HERE / f"variants/{n}/figure_preview.png").convert("RGB")
    ims.append(im.resize((colw - 2 * pad, round(im.height * (colw - 2 * pad) / im.width)), Image.LANCZOS))
H = max(i.height for i in ims) + head + 2 * pad
sheet = Image.new("RGB", (colw * 3 + 20, H), "#F3F3F1")
d = ImageDraw.Draw(sheet)
f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 17)
g = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 14)
for k, ((n, t), im) in enumerate(zip(NAMES, ims)):
    x = 10 + k * colw
    d.rounded_rectangle([x + 4, 8, x + colw - 4, H - 8], 14, fill="white",
                        outline="#2F6B3A" if n == PICK else "#DDDDDA", width=4 if n == PICK else 1)
    d.text((x + pad, 22), t, fill="#222", font=f)
    lint = (HERE / f"variants/{n}/figure_lint.txt").read_text().split(";")[-1].strip()
    d.text((x + pad, 46), ("PICKED  ·  " if n == PICK else "") + "lint: " + lint, fill="#2F6B3A" if n == PICK else "#666", font=g)
    sheet.paste(im, (x + pad, head + pad))
sheet.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(HERE / "compare.png", optimize=True)
(HERE / "best").mkdir(exist_ok=True)
for fn in ["figure.pdf", "figure.svg", "figure_preview.png", "figure_gray.png", "figure_lint.txt"]:
    shutil.copy(HERE / f"variants/{PICK}/{fn}", HERE / "best" / fn)
print("wrote compare.png", sheet.size, "and best/ from", PICK)
