"""Preview a .drawio without LibreOffice (macOS only; build.py uses it as a fallback): check_drawio.py draws it as SVG, Quick Look rasterises it.
Quick Look thumbnails are square, so the SVG is padded to a square and the PNG cropped back.
Usage: python render_preview.py figure.drawio out.png [width_px]"""
import re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
here = Path(__file__).resolve().parent
src, out = Path(sys.argv[1]), Path(sys.argv[2]); px = int(sys.argv[3]) if len(sys.argv) > 3 else 2400
tmp = Path(tempfile.mkdtemp()); svg = tmp / "fig.svg"
subprocess.run([sys.executable, here / "check_drawio.py", src, svg, "0"], check=True)
t = svg.read_text(); W, H = (float(v) for v in re.search(r'width="([\d.]+)" height="([\d.]+)"', t).groups()); S = max(W, H)
t = t.replace(f'width="{W:g}" height="{H:g}" viewBox="0 0 {W:g} {H:g}"', f'width="{S:g}" height="{S:g}" viewBox="0 0 {S:g} {S:g}"', 1)
svg.write_text(t)
subprocess.run(["qlmanage", "-t", "-s", str(px), "-o", tmp, svg], check=True, capture_output=True)
im = Image.open(tmp / "fig.svg.png"); k = im.width / S
im.crop((0, 0, round(W * k), round(H * k))).convert("RGB").save(out); print("wrote", out, im.width, "px wide")
