"""Build a diagram script and export everything needed for a paper.
Usage: python build.py FIGURE_SCRIPT OUT_DIR [--width-in 5.5] [--venue nature|ieee|miccai|icdar|iccv] [--profile figure_profile.json]
                       [--final [--unattended]] [args passed to the figure script...]
The figure script must write OUT_DIR/figure.pptx and OUT_DIR/figure.drawio (see example_pipeline.py).
Produces: figure.pdf (vector, cropped to the drawing, lossless images), figure.svg, figure_preview.png (300 dpi),
figure_gray.png, drawio_check.svg and figure_lint.txt (automatic checks; pass --width-in for the text size in print,
--venue for the venue's size limits from venues.json), plus review_log.md and image_sources.md templates if missing.
--final builds the version that goes to the user: it refuses while the profile still has unanswered questions,
unless --unattended is given (nobody can answer), in which case the defaults are recorded in review_log.md."""
import subprocess, sys, shutil
from pathlib import Path
here = Path(__file__).parent
argv = sys.argv[1:]
def opt(name, flag=False):
    if name not in argv: return None if not flag else False
    i = argv.index(name)
    if flag: del argv[i]; return True
    v = argv[i + 1]; del argv[i:i + 2]; return v
width, venue, profile = opt("--width-in"), opt("--venue"), opt("--profile")
final, unattended = opt("--final", True), opt("--unattended", True)
if final:
    sys.path.insert(0, str(here)); import style_profile
    miss = style_profile.missing(style_profile.load(profile or "figure_profile.json"))
    if miss and not unattended:
        sys.exit("--final refused: these questions are still unanswered (references/intake-ask-first.md):\n  - "
                 + "\n  - ".join(style_profile.QUESTION[k] for k in miss)
                 + "\nAsk the user, save the answers with style_profile.py save, or pass --unattended when nobody can answer.")
script, out, rest = argv[0], Path(argv[1]), argv[2:]
out.mkdir(parents=True, exist_ok=True)
run = lambda *a: subprocess.run([str(x) for x in a], check=True)
run(sys.executable, script, out, *rest)
def write_templates(out):
    """Start the two files every delivery carries; never overwrite what is already filled in."""
    rl = out / "review_log.md"
    if not rl.exists():
        note = "\nUnattended run: choices not confirmed by the user are listed here as defaults.\n" if unattended else ""
        rl.write_text("# Review log\n\nThree rounds before the user sees the figure (references/self-review.md). One row per finding.\n" + note +
                      "\n| Round | Found | Fixed how | Still open |\n| --- | --- | --- | --- |\n| 1. Correct? | | | |\n| 2. Readable and clean? | | | |\n| 3. What the user asked? | | | |\n\nNot verified:\n")
    im = out / "image_sources.md"
    if not im.exists():
        im.write_text("# Image sources\n\nOne row per image in the figure (references/image-sourcing.md). No images: write 'none, schematic only'.\n\n"
                      "| Place in figure | File | Source (URL or DOI) | Author or owner | Licence | Status | Credit line |\n| --- | --- | --- | --- | --- | --- | --- |\n")

write_templates(out)
# The lint reads only the .drawio file, so it runs even when LibreOffice is missing.
lint = [sys.executable, here / "lint_figure.py", out / "figure.drawio", "--out", out / "figure_lint.txt"] + (["--width-in", width] if width else []) + (["--venue", venue] if venue else [])
subprocess.run([str(x) for x in lint])
wrapper = Path("/mnt/skills/public/pptx/scripts/office/soffice.py")   # bare soffice can hang in some sandboxes
soffice = shutil.which("soffice") or shutil.which("libreoffice")
if not wrapper.exists() and not soffice:
    for p in ("/Applications/LibreOffice.app/Contents/MacOS/soffice", "C:/Program Files/LibreOffice/program/soffice.exe"):
        if Path(p).exists(): soffice = p
if not wrapper.exists() and not soffice:
    if shutil.which("qlmanage"):   # macOS without LibreOffice: a PNG preview from the .drawio, no PDF
        subprocess.run([sys.executable, here / "render_preview.py", out / "figure.drawio", out / "figure_preview.png", "2400"])
        try:
            from PIL import Image
            Image.open(out / "figure_preview.png").convert("L").save(out / "figure_gray.png")
        except Exception as e: print("gray preview skipped:", e)
    sys.exit("LibreOffice was not found. figure.pptx, figure.drawio and the lint are written"
             + (", plus figure_preview.png and figure_gray.png drawn from the .drawio" if shutil.which("qlmanage") else "")
             + "; install LibreOffice and Poppler to get the PDF and SVG.")
so = [sys.executable, wrapper] if wrapper.exists() else [soffice]
flt = 'pdf:impress_pdf_Export:{"UseLosslessCompression":{"type":"boolean","value":"true"},"ReduceImageResolution":{"type":"boolean","value":"false"}}'
run(*so, "--headless", "--convert-to", flt, "--outdir", out, out / "figure.pptx")

def crop_pdf(path, pad=1.0):
    """Trim the slide margin so the PDF page is the drawing itself, ready for \\includegraphics."""
    try:
        import fitz  # PyMuPDF
    except ImportError:
        print("crop skipped: install pymupdf to trim the PDF margin (pip install pymupdf)"); return
    d = fitz.open(path); pg = d[0]; box = fitz.Rect()
    for item in pg.get_bboxlog():
        r = fitz.Rect(item[1])
        if r.is_empty or r.is_infinite or (r.width >= pg.rect.width - 0.5 and r.height >= pg.rect.height - 0.5): continue
        box |= r
    if box.is_empty: return
    box = (box + (-pad, -pad, pad, pad)) & pg.rect
    new = fitz.open(); page = new.new_page(width=box.width, height=box.height); page.show_pdf_page(page.rect, d, 0, clip=box)
    tmp = Path(str(path) + ".tmp"); new.save(tmp, garbage=3, deflate=True); new.close(); d.close(); tmp.replace(path)
    print(f"cropped PDF to {box.width:.1f} x {box.height:.1f} pt")
crop_pdf(out / "figure.pdf")
run("pdftoppm", "-r", "300", "-png", "-singlefile", out / "figure.pdf", out / "figure_preview")
run("pdftocairo", "-svg", out / "figure.pdf", out / "figure.svg")
run(sys.executable, here / "check_drawio.py", out / "figure.drawio", out / "drawio_check.svg", "0")
try:
    from PIL import Image
    Image.open(out / "figure_preview.png").convert("L").save(out / "figure_gray.png")
except Exception as e: print("gray preview skipped:", e)
print("done:", out)
