"""Build the three variants: export, lint at MICCAI (4.8 in), preview, greyscale.  Usage: python build_all.py [A B C]"""
import subprocess, sys
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent; S = HERE.parents[2] / "skills/paper-figures/scripts"
OUT = HERE / "out"          # ignored by git; best/ and variants/ hold the kept results
for v in (sys.argv[1:] or ["A", "B", "C"]):
    d = OUT / v
    print(subprocess.run([sys.executable, HERE / "sdt_motivation.py", v, d], capture_output=True, text=True, check=True).stdout.strip())
    lint = subprocess.run([sys.executable, S / "lint_figure.py", d / "figure.drawio", "--out", d / "figure_lint.txt", "--width-in", "4.8",
                           "--venue", "miccai"], capture_output=True, text=True)
    print((d / "figure_lint.txt").read_text() if (d / "figure_lint.txt").exists() else lint.stdout + lint.stderr)
    subprocess.run([sys.executable, S / "render_preview.py", d / "figure.drawio", d / "figure_preview.png", "1600"], capture_output=True)
    if not (d / "figure_preview.png").exists(): continue
    Image.open(d / "figure_preview.png").convert("L").save(d / "figure_gray.png")
