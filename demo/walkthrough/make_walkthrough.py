"""Render the walkthrough screens (one PNG per step) from HTML with headless Chrome.
Every number on the screens comes from a real run: palette_from_image.py on the reference, style_library.py venue --venue miccai
--category method, the lint of draft 1 and of the final build, and build/notation_table.md.
Usage: python make_walkthrough.py          (writes steps/*.png; needs Google Chrome)"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageChops

HERE = Path(__file__).resolve().parent
OUT = HERE / "steps"; OUT.mkdir(exist_ok=True)
CHROME = next((p for p in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", shutil.which("google-chrome") or "",
                            shutil.which("chromium") or ""] if p and Path(p).exists()), None)
if not CHROME: sys.exit("Google Chrome not found")
U = lambda p: (HERE / p).resolve().as_uri()

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Helvetica,Arial,sans-serif;background:#F4F6F2;color:#1F2A22;padding:34px 38px;width:1200px}
.head{display:flex;align-items:center;gap:16px;margin-bottom:22px}
.num{width:46px;height:46px;border-radius:50%;background:#2F6B3A;color:#fff;font-weight:700;font-size:22px;display:flex;align-items:center;justify-content:center;flex:none}
.title{font-size:27px;font-weight:700;letter-spacing:-.3px}
.sub{font-size:16px;color:#5B665D;margin-top:3px}
.card{background:#fff;border-radius:16px;box-shadow:0 1px 2px rgba(20,40,20,.06),0 6px 22px rgba(20,40,20,.07);padding:22px 24px}
.row{display:flex;gap:18px}
.lab{font-size:12.5px;font-weight:700;letter-spacing:.9px;text-transform:uppercase;color:#6B7A6E;margin-bottom:10px}
.bubble{border-radius:18px;padding:16px 20px;font-size:17px;line-height:1.5}
.me{background:#2F6B3A;color:#fff;margin-left:auto;max-width:720px;border-bottom-right-radius:6px}
.bot{background:#fff;box-shadow:0 6px 22px rgba(20,40,20,.08);border-bottom-left-radius:6px}
.chip{display:inline-flex;align-items:center;gap:6px;border:1.5px solid #CBD5C8;border-radius:999px;padding:6px 13px;font-size:14.5px;margin:4px 6px 4px 0;background:#fff;color:#2B352D}
.chip.on{background:#2F6B3A;border-color:#2F6B3A;color:#fff;font-weight:600}
.file{display:flex;gap:12px;align-items:center;background:rgba(255,255,255,.14);border-radius:12px;padding:10px 12px;margin-top:12px}
.q{margin:12px 0 2px;font-weight:650;font-size:16.5px}
.small{font-size:14px;color:#5B665D;line-height:1.5}
.sw{display:inline-block;width:38px;height:38px;border-radius:9px;margin-right:6px;border:1px solid rgba(0,0,0,.08);vertical-align:middle}
table{border-collapse:collapse;width:100%;font-size:14px}
td,th{text-align:left;padding:7px 8px;border-bottom:1px solid #E6EBE4;vertical-align:top}
th{font-size:12px;text-transform:uppercase;letter-spacing:.7px;color:#6B7A6E}
.bar{height:9px;border-radius:5px;background:#E6EBE4;overflow:hidden;margin-top:5px}
.bar i{display:block;height:100%;background:#3E8E41}
.opt{flex:1;border-radius:14px;border:2px solid #E1E7DE;padding:14px;background:#fff;position:relative}
.opt.pick{border-color:#2F6B3A;box-shadow:0 0 0 4px rgba(47,107,58,.13)}
.tag{position:absolute;top:-12px;right:14px;background:#2F6B3A;color:#fff;font-size:12.5px;font-weight:700;padding:4px 10px;border-radius:999px}
.wf{height:150px;border-radius:10px;background:#F7F8F6;border:1px solid #E6EBE4;position:relative;margin-bottom:12px;overflow:hidden}
.b{position:absolute;border-radius:5px}
.mono{font-family:"SF Mono",Menlo,Consolas,monospace;font-size:13.5px;line-height:1.6;background:#1E2721;color:#D7E5D6;border-radius:12px;padding:14px 16px;white-space:pre}
.ok{color:#8FD694}.bad{color:#F2A97F}
.pill{display:inline-block;font-size:12.5px;font-weight:700;border-radius:999px;padding:3px 10px}
.arrow{font-size:34px;color:#9DB39B;align-self:center}
img{display:block}
"""

def page(n, title, sub, body):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="head"><div class="num">{n}</div><div><div class="title">{title}</div><div class="sub">{sub}</div></div></div>{body}</body></html>"""

def shot(name, doc, h=1400):
    tmp = Path(tempfile.mkdtemp()); f = tmp / "p.html"; f.write_text(doc)
    png = OUT / f"{name}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size=1200,{h}",
                    "--force-device-scale-factor=2", "--allow-file-access-from-files", f"--screenshot={png}", f.as_uri()],
                   check=True, capture_output=True)
    im = Image.open(png).convert("RGB")                       # trim the empty page below the content
    bg = Image.new("RGB", im.size, im.getpixel((2, im.height - 2)))
    box = ImageChops.difference(im, bg).getbbox()
    if box: im = im.crop((0, 0, im.width, min(im.height, box[3] + 60)))
    im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)    # README size, small files
    im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(png, optimize=True); print("wrote", png, im.size)

REF, FINAL, GRAYD, GRAYF = U("input/reference_fig2.jpg"), U("build/figure_preview.png"), U("steps/draft_gray.png"), U("build/figure_gray.png")

# ---- 1. you ask ----
shot("step1_ask", page(1, "You ask, and attach what you have", "Your paper, and the current figure if there is one. Code is optional; the skill asks for it only if the paper leaves a detail open.", f"""
<div class="bubble me">Make the method figure of my MICCAI paper more beautiful and more informative. Keep the colours of my current figure.
<div class="file"><div style="width:44px;height:54px;background:#fff;border-radius:6px;color:#C0392B;font-weight:800;font-size:13px;display:flex;align-items:center;justify-content:center">PDF</div>
<div><b>CF-Seg: Counterfactuals meet Segmentation</b><br><span style="opacity:.85;font-size:14px">Mehta et al., MICCAI 2025 · arXiv:2506.16213 · CC BY 4.0</span></div></div>
<div class="file" style="display:block"><div style="font-size:14px;opacity:.9;margin-bottom:8px">current_fig2.jpg (the authors' Fig. 2)</div><img src="{REF}" style="width:100%;border-radius:8px"></div>
</div>
<p class="small" style="margin-top:14px;text-align:right">Demo input: a real MICCAI 2025 paper and its Fig. 2, used under CC BY 4.0 with credit (see the README).</p>"""), 1500)

# ---- 2. round 1 ----
def q(t, chips, on):
    return f'<div class="q">{t}</div>' + "".join(f'<span class="chip{" on" if c in on else ""}">{c}</span>' for c in chips)
shot("step2_questions", page(2, "Round 1: at most four questions, with choices", "One message. You tap the answers; anything already said in the request is confirmed, not asked again.", f"""
<div class="bubble bot" style="max-width:1000px">
<div class="small">Before I draw anything, four quick questions:</div>
{q("1 · What kind of figure, and its one message?", ["Method / architecture", "Figure 1 teaser", "Motivation", "Qualitative", "Chart", "Dataset / flow"], ["Method / architecture"])}
<div class="small" style="margin:4px 0 0 2px">↳ “Segment a pseudo-healthy counterfactual instead of the diseased image.” (from your Fig. 2 caption, confirm?)</div>
{q("2 · What can I read?", ["The paper (attached)", "Method description", "Codebase"], ["The paper (attached)"])}
{q("3 · Your look?", ["Your figure's colours", "Style cards from MICCAI papers", "Mix", "Show me options"], ["Your figure's colours", "Show me options"])}
{q("4 · Venue and images?", ["MICCAI", "ICCV", "ICDAR", "Nature", "IEEE", "Other"], ["MICCAI"])}
<div style="margin-top:4px">{"".join(f'<span class="chip{" on" if c == "Images from my paper" else ""}">{c}</span>' for c in ["Images from my paper", "Search open-licensed", "Schematic only"])}</div>
</div>"""))

# ---- 3. what the skill reads ----
pal_guess = ["E2E5DC", "60625F", "9DA19C", "222222", "CAAEA1"]
pal_roles = [("D8EAD2", "panel"), ("FFF1C9", "DSCM"), ("D3E6F7", "U-Net"), ("26302A", "ink"), ("3E8E41", "accent")]
rows = [("<i>do</i>(Healthy)", "the intervention on the disease attribute", "Fig. 2; Sec. 3.1"),
        ("1 Abduction · 2 Action · 3 Prediction", "steps of counterfactual inference", "Sec. 3.1 (i)–(iii)"),
        ("DSCM", "deep structural causal model (HVAE)", "Sec. 3.1, 4.2"),
        ("U-Net · no changes needed", "standard U-Net, unchanged by CF-Seg", "Sec. 3.2, 4.2"),
        ("R red · L green", "right and left lung", "Fig. 1 caption")]
bars = [("Left to right flow", 65, 129), ("Horizontal rows", 30, 63), ("Panels a / b / c", 22, 60)]
shot("step3_reads", page(3, "It reads your inputs before it plans", "Colours from your figure, the venue's rules and what MICCAI's own papers do well, and a notation table from the paper.", f"""
<div class="row">
<div class="card" style="flex:1"><div class="lab">Colours from your figure</div>
<div class="small">palette_from_image.py, first guess:</div><div style="margin:8px 0 14px">{"".join(f'<span class="sw" style="background:#{c}"></span>' for c in pal_guess)}</div>
<div class="small">It misses the pale fills, so it shows the guess and you confirm the roles:</div>
<div style="margin-top:8px">{"".join(f'<div style="display:inline-block;text-align:center;margin-right:6px"><span class="sw" style="background:#{c};margin:0"></span><div class="small" style="font-size:12px">{n}</div></div>' for c, n in pal_roles)}</div></div>
<div class="card" style="flex:1.05"><div class="lab">MICCAI: rules and its own papers</div>
<div class="small"><b>Rules</b>: 4.8 in wide, text ≥ 6 pt, legible in black and white.<br><b>500 method figures reviewed</b>, 224 kept (45%). Kept ones print text at 5.8 pt typical.</div>
{"".join(f'<div style="margin-top:10px;font-size:14px">{t} <span style="float:right;color:#5B665D">{k}/{n} kept · {round(100*k/n)}%</span><div class="bar"><i style="width:{round(100*k/n)}%"></i></div></div>' for t, k, n in bars)}
<div class="small" style="margin-top:10px">Tinted sections: 42/83 kept (51%).</div></div>
</div>
<div class="card" style="margin-top:18px"><div class="lab">Notation table: every label, with its source in the paper</div>
<table><tr><th>Label</th><th>Meaning</th><th>Source</th></tr>{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)}</table>
<div class="small" style="margin-top:8px">No symbol is invented. If the paper and the code disagreed, the skill would stop and ask.</div></div>"""))

# ---- 4. options ----
def wf(kind):
    B = lambda l, t, w, h, c: f'<div class="b" style="left:{l}%;top:{t}%;width:{w}%;height:{h}%;background:{c}"></div>'
    y, s, k = "#F6E3A8", "#BBD5EE", "#8C978E"
    if kind == "A": return B(3, 6, 94, 62, "#DDEBD5") + B(7, 22, 14, 34, k) + B(26, 22, 14, 34, y) + B(45, 22, 14, 34, k) + B(63, 22, 13, 34, s) + B(80, 22, 14, 34, k) + B(3, 74, 94, 22, "#fff;border:1px solid #DDE3DA") + B(52, 78, 9, 15, k) + B(66, 78, 9, 15, k) + B(80, 78, 9, 15, k)
    if kind == "B": return B(3, 6, 94, 40, "#ECEFEA") + B(7, 14, 12, 26, k) + B(45, 14, 13, 26, s) + B(80, 14, 12, 26, k) + B(3, 52, 94, 42, "#DDEBD5") + B(7, 60, 12, 26, k) + B(24, 60, 13, 26, y) + B(45, 60, 13, 26, s) + B(62, 60, 12, 26, k) + B(80, 60, 12, 26, k)
    return B(3, 6, 60, 88, "#DDEBD5") + B(8, 30, 13, 32, k) + B(25, 30, 13, 32, y) + B(42, 30, 15, 32, s) + B(66, 6, 31, 42, "#FBF3DA") + B(66, 52, 31, 42, "#fff;border:1px solid #DDE3DA") + B(70, 62, 10, 24, k) + B(83, 62, 10, 24, k)
opts = [("A", "One tinted panel, left to right, evidence strip below", "Left-to-right flow 50% kept · tinted sections 51%", True),
        ("B", "Two rows: the standard pipeline above, CF-Seg below", "Horizontal rows 48% kept", False),
        ("C", "Panels a / b / c: pipeline, inference steps, evidence", "a/b/c panels 37% kept", False)]
pals = [("Your figure", ["D8EAD2", "FFF1C9", "D3E6F7", "3E8E41"], True), ("Three harmonious hues", ["1F3A5F", "E07A5F", "F2CC8F", "FAF4EA"], False), ("Greys + one accent", ["E9ECEF", "ADB5BD", "495057", "2F6B3A"], False)]
shot("step4_options", page(4, "Round 2: pick from real options", "Layouts first, then colour; each with how often that style was kept in MICCAI method figures. You pick, or mix.", f"""
<div class="row">{"".join(f'<div class="opt{" pick" if on else ""}">{"<span class=tag>your pick</span>" if on else ""}<div class="wf">{wf(k)}</div><div style="font-weight:700;font-size:16px">Layout {k}</div><div style="font-size:14.5px;margin:3px 0 6px">{t}</div><div class="small">{r}</div></div>' for k, t, r, on in opts)}</div>
<div class="row" style="margin-top:18px">{"".join(f'<div class="opt{" pick" if on else ""}" style="padding:14px 16px">{"<span class=tag>your pick</span>" if on else ""}<div style="font-weight:700;font-size:15px;margin-bottom:9px">{n}</div>{"".join(f"<span class=sw style=background:#{c}></span>" for c in cs)}</div>' for n, cs, on in pals)}</div>
<div class="bubble me" style="margin-top:18px;max-width:520px">Layout A, my colours. Add the three inference steps.</div>"""))

# ---- 5. plan ----
plan = [("Kind", "method figure, one message: segment the counterfactual, not the diseased image"), ("Layout", "A: one sage panel, left to right; evidence strip from Fig. 1 below"),
        ("Colours", "your Fig. 2: sage panel, cream DSCM, sky-blue U-Net, green accent"), ("Size", "MICCAI: 4.8 in wide, Arial, text at least 6 pt in print, legible in black and white"),
        ("Images", "your paper's own X-rays, cropped from Fig. 1 and Fig. 2, credited"), ("Left out", "the HVAE internals and the causal graph (not needed for the message)"),
        ("Your criteria", "1 keep my colours · 2 more informative · 3 fits MICCAI")]
shot("step5_plan", page(5, "The plan, then it waits for your yes", "Nothing is drawn before you approve. Change any line and the plan is restated.", f"""
<div class="card"><table>{"".join(f"<tr><td style='width:150px;color:#5B665D;font-weight:600'>{a}</td><td style='font-size:15.5px'>{b}</td></tr>" for a, b in plan)}</table></div>
<div class="bubble me" style="margin-top:18px;max-width:200px;text-align:center">Yes, go.</div>"""))

# ---- 6. review ----
lint1 = """<span class=bad>[border] label 'DSCM' crosses the edge of a framed shape at (160, 76)</span>
<span class=bad>[border] label 'DSCM' crosses the edge of a framed shape at (218, 76)</span>
<span class=bad>[border] label 'U-Net' crosses the edge of a framed shape at (456, 76)</span>
<span class=bad>[border] label 'U-Net' crosses the edge of a framed shape at (508, 76)</span>
<span class=bad>[border] label 'Lung segmentation' crosses the edge of a framed shape</span>
lint: 22 labels, 35 shapes, 4 arrows checked; <span class=bad>5 finding(s)</span>"""
lint2 = """[size] smallest text 13 pt on canvas = 6.2 pt in print
<span class=ok>[size] ok: every label is at least 6 pt in print</span>
lint: 24 labels, 38 shapes, 4 arrows checked; <span class=ok>0 finding(s)</span>"""
shot("step6_review", page(6, "It builds, then reviews its own work before you see it", "Round 1 correct? (labels against the notation table) · Round 2 readable? (lint and a greyscale check) · Round 3 what you asked?", f"""
<div class="row"><div style="flex:1"><div class="lab">Draft 1, the lint</div><div class="mono">{lint1}</div></div>
<div style="flex:1"><div class="lab">Final, the lint</div><div class="mono">{lint2}</div></div></div>
<div class="row" style="margin-top:18px">
<div class="card" style="flex:1;padding:16px"><div class="lab">Greyscale check on draft 2: the red and green masks look the same</div><img src="{GRAYD}" style="width:100%;border-radius:8px"></div>
<div class="card" style="flex:1;padding:16px"><div class="lab">Final: R and L on the masks and in the legend</div><img src="{GRAYF}" style="width:100%;border-radius:8px"></div></div>
<p class="small" style="margin-top:12px">All findings and fixes are written to <b>review_log.md</b> and handed over with the figure.</p>"""))

# ---- 7. delivery ----
files = [("figure.pptx", "edit every box in PowerPoint"), ("figure.drawio", "edit in draw.io"), ("figure.pdf / .svg", "vector, for LaTeX"), ("notation_table.md", "every label and its source"),
         ("review_log.md", "the three rounds"), ("image_sources.md", "licence and credit of each image")]
shot("step7_result", page(7, "You get the figure, and the files to change it yourself", "Then ask for changes, one at a time: each is rebuilt and re-checked.", f"""
<div class="card" style="padding:16px"><img src="{FINAL}" style="width:100%"></div>
<div class="row" style="margin-top:16px;flex-wrap:wrap;gap:10px">{"".join(f'<div class="card" style="padding:12px 16px;flex:1 1 30%"><div style="font-weight:700;font-size:15px">{a}</div><div class="small">{b}</div></div>' for a, b in files)}</div>"""), 1700)

# ---- before / after (hero) ----
shot("before_after", f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS} body{{padding:30px 34px}}</style></head><body>
<div class="row" style="align-items:stretch">
<div class="card" style="flex:1;padding:16px;display:flex;flex-direction:column"><div class="lab">Before: the authors' Fig. 2</div><div style="flex:1;display:flex;align-items:center"><img src="{REF}" style="width:100%;border-radius:6px"></div></div>
<div class="arrow">→</div>
<div class="card" style="flex:1.25;padding:16px"><div class="lab">After: rebuilt with paper-figures, for MICCAI</div><img src="{FINAL}" style="width:100%"></div></div>
</body></html>""", 900)
