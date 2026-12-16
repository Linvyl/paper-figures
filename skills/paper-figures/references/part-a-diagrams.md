# Part A: method, architecture and framework diagrams

Draw from a script, look at the render, fix what is wrong. One scene description becomes native, editable shapes in both PowerPoint and draw.io, so the user can keep editing by hand.

## Workflow

1. **Settle the look and the notation first** (SKILL.md sections 1 and 2): the user has dropped in their reference figures and colours, approved the theme preview, and the notation table is written.
2. **Know the print width.** Ask how wide the figure will be in the paper. Text size in print = size on canvas x (print width in points / canvas width). On a 900 pt canvas printed at 5.5 in, 16 pt becomes 7 pt.
3. **Draw from a script.** Copy `scripts/example_pipeline.py` (one row), `scripts/example_two_panel.py` (inputs above, method below), `scripts/example_medical_flow.py` (participant flow and data split) or `scripts/example_medical_pipeline.py` (three lanes) and rewrite the scene. Keep coordinates in points on one canvas. Take every colour and line weight from the theme object, not from literals, so the theme can be swapped later.
4. **Build.** `python scripts/build.py your_figure.py OUT_DIR --width-in 7.2 --venue nature [THEME]` while drafting; `--final --profile figure_profile.json` for the version that goes to the user (refused while required answers are missing).
5. **Check.** Read `figure_lint.txt`, then look at `figure_preview.png` and `figure_gray.png`: overlaps, text touching frames, arrowheads hidden under shapes, labels far from what they label.
6. **Check against the paper and the code** with `method-consistency-checklist.md`. Report mismatches, including ones that are in the paper and not in the figure.
7. **Iterate on specifics.** One change per request, rebuild, re-inspect, say what changed. When the user says "ugly" without details, ask which part bothers them most instead of redrawing everything.
8. **Deliver** `figure.pdf` (cropped, for `\includegraphics`), `figure.pptx`, `figure.drawio`, a preview PNG, the script and the notation table.

## figkit API (scripts/figkit.py)

```python
import figkit as kit
from figkit import *
import themes
th = themes.custom_from_file("my_theme.json")   # the user's theme; themes.get(name) for a bundled one
kit.scene.clear(); kit.FONT = th.font; kit.LABEL = False
```

Shapes

- `box(x, y, w, h, t="", fill=None, line=None, lw=.9, r=0, size=15, color=..., align="c", dash=False, shape="rect"|"ellipse", name=...)`: any rectangle, rounded box, pill, token or frame. Returns a dict; set `b["rot"] = 90` for vertical labels.
- `text(x, y, w, h, t, size=, align=, color=)`: text only.
- `arrow(pts, src=None, dst=None, color=, lw=, dash=False, head=True)`: straight or bent arrow; pass shape dicts as `src` and `dst` to glue the ends.
- `connect(a, b, sides="rl", **style)`: arrow between the middles of two box sides, glued (`r`, `l`, `t`, `b`).
- `polyline(pts, color=, lw=, dash=False)`: an open path through many points, for signal traces and sampled curves.
- `add("curve", pts=[p, q], ...)`, `add("poly", pts=[...], fill=, line=, lw=)`, `add("img", x=, y=, w=, h=, path=, line=, lw=)` (PNG and JPEG both work), `group(x, y, w, h, parts, name)`.

Layout helpers

- `row(x, y, widths, h, gap=24)` and `col(x, y, w, heights, gap=16)` return slots `(x, y, w, h)`; use them as `box(*slot, ...)`.
- `spread(x0, x1, n, w)` gives evenly spaced x positions; `mid(box, side)` gives a connection point.

Text markup, in any text: `<b>`, `<i>`, `<sub>`, `<sup>`, `<m>...</m>` (serif italic, for math symbols), `<r>...</r>` (serif upright). A literal `<`, `>` or `&` can be typed as is. Math accents: `hat("z")`, `bar("x")`, `tilde("y")`.

Theme roles: `th.ink`, `th.muted`, `th.frame`, `th.panel_fill`, `th.block_fill`, `th.block_line`, `th.soft_fill`, `th.accent`, `th.accent_fill`, `th.arrow`, `th.fills[i]`, `th.lw_block`, `th.lw_frame`, `th.lw_arrow`, `th.radius`, `th.dash_frames`, `th.font`; `themes.text_on(fill, th)` picks white or ink for text on a fill.

Export: `to_pptx(path, [(num, name, font, W, H, list(kit.scene))])` and `to_drawio(path, same_list)`; set `kit.SW, kit.SH = W + 20, H + 20` first. Name the outputs `figure.pptx` and `figure.drawio` so `build.py` finds them. `build.py` crops the slide margin from the PDF.

Shapes are drawn in list order. Sort large background frames to the front of the list (see the `kit.scene.sort` line at the end of the examples); otherwise they cover arrowheads.

## Automatic checks (scripts/lint_figure.py)

`build.py` runs it and writes `figure_lint.txt`. It reports the smallest text size in print, text wider or taller than its box, overlapping labels, labels crossing a frame, lines drawn through a label, arrowheads ending under a later filled shape, and anything off the canvas. Text widths are measured in each label's own font (Arial or Helvetica, or Times) when the font file is found, otherwise estimated, so a finding within a few percent is a prompt to look, not proof. With `--venue` it also reports text below the venue's minimum or above its maximum (`[venue]`). An empty report does not mean the figure is good.

## Things that are easy to get wrong

- **Illustrative content must be labelled.** If values, scores or rankings in the figure are made up for illustration, say so and suggest the word "schematic" in the caption. Do not present a stand-in image as the paper's real example.
- **Images.** Use a real image from a dataset the paper evaluates on, cut crops from that same image, embed at source resolution. Check licences and tell the user about watermarks, personal data or no-derivatives terms. Say so when an image was generated.
- **Fonts.** LibreOffice replaces Times New Roman and Arial with metric-compatible fonts when they are not installed, so the PDF can differ slightly from the file opened in PowerPoint. Say which font the PDF embeds.
- **Verification limits.** `check_drawio.py` re-renders the draw.io XML; it is not the draw.io app.
- **Files in the user's environment.** If you cannot reach their repository or server, say so and hand over the file.

## Dependencies

`python-pptx`, `lxml`, `Pillow`; `pymupdf` to crop the PDF (skipped with a notice if missing); LibreOffice for PDF export; `pdftoppm` and `pdftocairo` (Poppler); `rsvg-convert` is optional for viewing `drawio_check.svg`.
