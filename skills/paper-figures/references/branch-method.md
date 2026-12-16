# Branch: method, architecture, pipeline and framework figures

For figures that explain **how the method works**. Pass the gate in `intake-ask-first.md` first. Tooling is in `part-a-diagrams.md`; general diagram rules are in `diagram-discipline.md` and `method-design-rules.md`.

## 1. Questions for this figure

Ask what is not already known:

1. Is this the main overview, a detail of one module, or a training-versus-inference figure?
2. What is the paper's claim about the method in one sentence? Which block carries it?
3. Which stages exist, in the paper's own names? Which are new and which are standard?
4. What goes in and what comes out, with shapes or units where the paper gives them?
5. What is trained, what is frozen, what is used only in training?
6. Which losses or objectives must appear, and where do they attach?
7. Which equations must the figure agree with? Which symbols must be shown?
8. Is the codebase available, for anything the paper leaves open?
9. One column or two? Is there a companion figure that this one must match?

## 2. Build the notation table before any layout

Every symbol, module name, shape, number and unit that will appear, with its source (section, equation, page, or file and line). Rules in SKILL.md section 2 and `notation-and-sources.md`. No table, no drawing.

## 3. Choose the layout pattern

| The method is... | Pattern | Start from |
| --- | --- | --- |
| A chain of stages | One row, left to right, inputs at the left edge | `example_pipeline.py` |
| Inputs or conditioning above, method below | Two bands | `example_two_panel.py` |
| Several parallel streams that merge | Parallel rows meeting at a fusion block; step names in the gap between streams | `example_two_panel.py` |
| Data, model, evaluation as separate concerns | Three lanes with tags a, b, c | `example_medical_pipeline.py` |
| Hierarchical or temporal decoding | Nested bars with zoom guides | `example_surgical_video.py` |
| Encoder and decoder around a bottleneck | Mirror layout, bottleneck in the middle | `example_pipeline.py` |
| A loop (self-training, iterative refinement) | A cycle of three or four steps, step names on the connectors | `row()` and `polyline()` |
| Training and inference differ | Two panels with identical geometry; only the differing blocks change | `example_motivation.py` geometry |
| One module in detail | Overview first with the module marked; the detail as a second figure or an inset joined by zoom guides | two scripts |

One reading direction per figure. If two patterns seem needed, the figure is two figures.

**What published figures say about these patterns** (`figure-library-findings.md`): a single plain row of boxes is the most common method layout and one of the least often kept (10% left to right, 4% top to bottom). Grouped structures were kept far more often: chevron stage banners (50%), an overview with a zoomed inset (30%), a/b/c panels (29%), titled columns such as data, model, evaluation (28%). When the method is a chain, still group the chain: titled columns, tinted bands per stage, or chevron banners. Offer these first among the layout options; `python scripts/style_library.py cards --type M` gives examples.

## 4. Decide what each visual channel means

Write this down before drawing and keep it for every figure of the paper:

- **Fill colour**: the role of a block (data, proposed module, standard module, output, loss). Not its position.
- **Accent colour**: the one or two blocks that carry the contribution. Nothing else.
- **Line style**: solid for the forward path, dashed for training-only or optional paths.
- **Outline**: dashed outline or lighter tint for frozen; solid for trained. Say which in the legend.
- **Shape**: rectangles for operations, small squares for tokens or features, images for data. Add a shape only when it carries a distinction.
- **Text style**: math italics for symbols, upright for names, exactly as in the paper.

## 5. Draw in this order

1. Canvas at the final aspect ratio. Decide the print width now (`--width-in`).
2. Place the spine: the main blocks on a grid (`row`, `col`, `spread`), equal heights within a row, gaps from a small set of values.
3. Inputs and outputs as real data where possible: de-identified thumbnails, token rows, a small plot.
4. Connect along the spine with `connect`. Then side paths with right-angle elbows. No slanted arrows unless the slant means something.
5. Group with a frame only where the paper names the group. A frame needs a title.
6. Label arrows with what flows (a symbol and, where the paper gives it, a shape). A label sits beside its line with a gap, never on it.
7. Legend for every encoding used, inside the figure, in a bottom strip or a free corner. Nothing in the legend that is not in the figure.
8. Panel tags in the style the user chose.

## 6. Level of detail

- Overview: five to nine blocks. Each block is one idea. Two blocks that always travel together are one block.
- Detail figure: one module, down to the operations the equations name.
- A number appears in the figure only if it is in the notation table.
- Above about fourteen blocks or eighteen arrows the lint raises `[density]`: merge, or split into overview plus detail.
- Remove test before finishing: can a block, an arrow or a label go without loss? Then it goes.

## 7. Checks

Run `build.py`, read `figure_lint.txt`, look at the preview and the greyscale image, then `method-consistency-checklist.md`. In particular:

- Every symbol matches the notation table and the equations.
- The order of blocks matches the order of operations in the paper and, if available, in the code.
- Trained, frozen and training-only parts are marked and agree with the text.
- The accent is on the contribution, on at most two blocks.
- The smallest text is 6 pt or more at print width (or the user accepted less).
- The figure can be read without the caption, and the caption defines every abbreviation.

## 8. Common failures

Every block the same colour and size; colour by position instead of role; arrows crossing labels; a loss floating without an attachment point; a symbol used for two things; module names that differ from the text; decoration (icons, gradients, shadows) the user did not ask for; a figure that restates the equations box by box without showing the idea.

## 9. Deliver

`figure.pptx`, `figure.drawio`, `figure.pdf`, the script, the notation table, the theme file, and a plain statement of what was not verified.
