---
name: paper-figures
description: Build publication-quality figures for research papers, always asking the user for their taste first. Branches for method, architecture and pipeline diagrams, Figure 1 teasers, motivation figures, qualitative comparisons and data charts. Diagrams come from a script as editable .pptx and .drawio plus a vector PDF; charts are Matplotlib from the real result files. Offers style cards learned from thousands of reviewed figures (Nature, IEEE, MICCAI, ICCV, ICDAR) and follows those venues' figure rules, keeps every symbol consistent with the paper and the code, checks image licences, reviews each figure in up to three rounds, and covers medical papers. Use whenever the user asks to draw, redraw, restyle, fix or check a figure, diagram, chart or plot for a paper, thesis, poster or talk, including Vietnamese requests such as "vẽ figure method", "vẽ hình kiến trúc", "vẽ lại figure cho paper", "hình framework", "vẽ chart cho paper". Replaces paper-method-figure and paper-figures-share.
---

# Paper figures

Figures for one paper, in the look its author wants, with every label traceable to the paper or the code.

## 1. The gate: ask first, always

**Do not draw, restyle or plan a figure in detail before this gate is passed.** The look belongs to the user: not to this skill, its author, the bundled themes, the style library or your own taste. Read `references/intake-ask-first.md` at the start of every figure task.

1. Check what the user has already said (this conversation, saved preferences, `python scripts/style_profile.py show figure_profile.json`); confirm it in one line instead of asking again.
2. **Round 1, one message, at most four questions with tappable choices**: which kind of figure (teaser, motivation, method, architecture, qualitative, chart, dataset, participant flow, fix) and its one message; what content they can share (paper, description, codebase); their look (references, or style cards from the venue's library, plus dislikes); which venue they aim for (MICCAI, ICCV, ICDAR, Nature, IEEE, other) and width, and real images (own, search for open-licensed, schematic, placeholder).
3. **Round 2: 3 to 5 options** to pick from, layout first and then colour and style, every option lint-clean.
4. **State the plan and wait for a yes**: kind of figure, layout, theme, font and text size (from the venue unless the user said otherwise), width, blocks or panels, image choice, what is left out, the notation table and the numbered list of the user's criteria.
5. Ask again when the kind of figure changes; an answer for the method figure does not settle the charts.

At most two rounds of questions before the user sees a first draft. Never fill a missing answer with a guess: "you choose" gets options, not a silent default. Only when nobody can answer (an unattended run) use what the user stated before, the venue's rules, the default theme and a schematic for images, and say at the top of the result which choices were defaults.

Precedence: what the user says now; what they stated or approved earlier; the venue's requirements; a style card or bundled theme they picked; the default theme. If their choice costs legibility or breaks the venue's rule, do it and tell them the cost once.

Take style from a reference, never content: do not reproduce another paper's figure, layout or artwork, including the figures in the style library.

## 2. Notation and facts: the paper first, then the code

Before drawing, write a **notation table**: every symbol, module name, unit, dimension and number that will appear in the figure, with its meaning and its source (section, equation or page of the paper; the method description the user gave; or file and line in the code). Draw only from this table, and hand it over with the figure.

- Use the paper's symbols exactly: same letters, same indices, same style (italic, bold, upright), same names for modules and steps, same units. One symbol has one meaning in the whole figure.
- Add no notation of your own. If the figure needs a name the paper lacks, propose adding it to the paper and flag it.
- If the paper and the method description disagree, or the paper disagrees with itself, stop and list the conflict with its locations. Ask which is right. Do not pick one silently.
- If the user is unsure, or the paper does not settle a detail (layer counts, tensor shapes, hyperparameters, order of operations, loss terms, what is frozen or trained), **ask for the codebase**: the repository or at least the config, the model definition and the training script. Take the value from the code and record the file and line.
- The code shows what was run; the paper shows what is claimed. Report every difference between them to the user. Do not draw either version without telling them.
- With no codebase and no answer, leave the detail out or mark that part as schematic. Never guess a number.

Details, the table template and the order in which to read a repository: `references/notation-and-sources.md`.

## 3. Pick the branch

Each branch file is a full procedure: questions to ask, types to choose from, rules, drawing order, checks, common failures and what to deliver. **Read the branch file before planning the figure.**

| The figure... | Branch | Start from |
| --- | --- | --- |
| explains how the method works (method, architecture, pipeline, framework, training against inference) | `references/branch-method.md` | `example_pipeline.py`, `example_two_panel.py`, `example_medical_pipeline.py`, `example_surgical_video.py` |
| opens the paper: what it does and why it matters (Figure 1, teaser, introduction) | `references/branch-intro-teaser.md` | `example_teaser.py` |
| shows what is wrong with the current way and the idea that addresses it (motivation) | `references/branch-motivation.md` | `example_motivation.py` |
| shows real inputs and outputs (comparisons, predictions, attention maps, samples, failure cases) | `references/branch-qualitative.md` | `example_qualitative.py` |
| shows measured numbers (results, ablations, trends, trade-offs, distributions) | `references/branch-charts.md` | `chart_demo.py`, `chart_clinical_demo.py` |
| shows who or what was studied (participant flow, data split) | `references/medical-figures.md` | `example_medical_flow.py` |
| exists already as a PDF and needs a small fix | `references/minimal-fix.md` | |

If the user has not said which kind of figure it is, ask. A figure that mixes two branches (a diagram with a results inset) follows the branch of its main message; render the chart and place it with `add("img", ...)`.

Read with every diagram branch: `references/diagram-discipline.md` (colour as roles, the focal rule, the remove test, the complexity budget, the connector rules, tells of a machine-made diagram). It is adapted from the **diagram-design** skill and says when to hand a figure to that skill (web, slides and documentation diagrams as HTML and SVG, and diagram types this skill has no example for) and how to carry the user's theme across. The user's taste overrides its defaults too.

Tooling: `references/part-a-diagrams.md` for diagrams, `references/part-b-charts.md` for charts.

**Medical and clinical papers**: also read `references/medical-figures.md` before drawing. For clinical AI, surgical video, medical imaging or medical vision-language papers, read `references/clinical-ai-figure-patterns.md` too: it lists the figure patterns published papers in that area use (nested video timelines, lanes with header bands, ROC panels across sites, highlight bars, ablation dots, timeline ribbons, qualitative grids), what to avoid, and three themes measured from them (`clin-green-cream`, `clin-teal-violet`, `clin-amber-navy`); `example_surgical_video.py` and `chart_clinical_demo.py` are the starting points. Medical readers expect a participant flow with counts, a patient-level split with a separate external cohort, the reference standard, the intended use, restrained colour on white, and de-identified images. It has two starting examples (`example_medical_flow.py`, `example_medical_pipeline.py`) and four journal-inspired themes (`med-nature`, `med-nejm`, `med-lancet`, `med-jama`) as a fallback when the user has no reference of their own.

**Venue.** Specifications are data in `scripts/venues.json` and words in `references/venue-specs.md`: Nature (Arial or Helvetica, 5-7 pt, panel tags 8 pt bold lower case, 89 or 183 mm), IEEE (about 9-10 pt, 3.5 or 7.16 in), MICCAI and ICDAR (Springer LNCS, one column: at most 4.8 in wide, lettering at least 6 pt, legible in black and white), ICCV and other CVF venues (3.281 or 6.875 in, text close to the 10 pt body, never colour alone). A venue not in the list: use the closest family from `venue-specs.md` and the pooled findings, and say so. Text size defaults to the venue; if the user wants it larger, do it and state the cost once.

**Images.** Any real image needs a choice from the user and a licence check: `references/image-sourcing.md`. With no choice, draw a schematic.

**Style library.** When the user has no reference, or when choosing layouts and colours, use what 1,773 published medical-AI figures show: `references/figure-library-findings.md`, queried with `scripts/style_library.py` (cards, keep rates, chart features, examples with credit lines). For MICCAI, ICCV and ICDAR use the venue libraries instead (`references/venue-findings.md`, `python scripts/style_library.py venue --venue iccv --category qualitative`): figures from each venue's own papers, labelled by kind, with keep rates and the text sizes those papers print; `--venue all` pools them for any other venue. For colour, offer reference palettes too: `python scripts/palettes.py sheet OUT.png --mood pastel` shows popular Color Hunt palettes that pass figure checks (distinct for colour-blind readers, a dark and a light end, no neon), and `palettes.py theme CODE --json t.json` turns the one the user picks into theme roles for `themes.custom(...)`.

## 4. Build, check, deliver

One theme serves both toolkits: `th = themes.get(name)` or `themes.custom(...)` for diagrams, then `themes.apply_to_charts(th)` for charts, so a colour means the same thing in every figure of the paper.

Diagrams:

```bash
python scripts/build.py your_figure.py OUT_DIR --width-in 7.2 --venue nature [THEME]          # drafts and options
python scripts/build.py your_figure.py OUT_DIR --width-in 7.2 --venue nature --final --profile figure_profile.json
```

This writes `figure.pptx`, `figure.drawio`, `figure.pdf` (cropped to the drawing), `figure.svg`, `figure_preview.png`, `figure_gray.png`, `figure_lint.txt`, and starts `review_log.md` and `image_sources.md`. `--final` refuses while required answers are missing from the profile (`--unattended` when nobody can answer). Charts: `apply_paper_style()`, `apply_venue("nature")`, then `themes.apply_to_charts(th)`. Start from the example the branch names.

Then **review in two or three rounds before the user sees anything** (`references/self-review.md`):

1. **Correct?** Every label, symbol, number and unit against the notation table, the paper and the code; `references/method-consistency-checklist.md` (diagrams) or `references/chart-quality-checks.md` (charts). For an important figure, a separate agent that has not seen the build does this round. Fix everything before going on.
2. **Readable and clean?** `figure_lint.txt` at the venue's limits (smallest and largest text, overflow, overlaps, lines through labels, hidden arrowheads, slanted arrows, density); look at the preview and the greyscale image yourself (the lint does not replace looking); check for the failures that sank published figures: overloaded, crude, clashing colours, monotonous.
3. **What the user asked?** Each numbered criterion from the plan and the profile.

After the last fix, lint again and repeat a quick round 1. Record each round in `review_log.md`. Then show the user and ask what to change; change one thing per request, rebuild, re-run at least round 2, and say what changed. Save every remark about taste in the profile.

Deliver the figure files, the script, the notation table, `image_sources.md`, `review_log.md`, and a plain statement of what was not verified (for example: the .drawio file was re-rendered by `check_drawio.py`, not opened in draw.io; text widths in the lint are estimates; a value could not be confirmed in the code).

Rules that always hold:

- Never invent data. Illustrative or schematic content is labelled as such, and the caption says so.
- Real images come from the user, from an openly licensed source, or from a dataset the paper uses, at source resolution, with licence and source in `image_sources.md`. Unconfirmed images are marked as placeholders. Generated images are disclosed.
- Text within the venue's limits; with no venue, not below about 6 pt in print. State the smallest size.

## Files

- Gate: `references/intake-ask-first.md`, `scripts/style_profile.py`, `scripts/palette_from_image.py`, `scripts/theme_gallery.py`, `references/themes.md`, `assets/theme_gallery.png`
- Venue, images, review: `references/venue-specs.md` and `scripts/venues.json`; `references/image-sourcing.md`; `references/self-review.md`
- Style library: `references/figure-library-findings.md`, `references/figure-taxonomy.md`, `scripts/style_library.py`, `assets/library/kept_figures.csv`, `assets/library/stats.json`; venue libraries `references/venue-findings.md`, `assets/library/venue_figures.csv`, `assets/library/venue_stats.json`; reference palettes `scripts/palettes.py`, `assets/library/palettes.json`
- Branches: `references/branch-method.md`, `branch-intro-teaser.md`, `branch-motivation.md`, `branch-qualitative.md`, `branch-charts.md`
- Discipline and facts: `references/diagram-discipline.md`, `notation-and-sources.md`, `method-design-rules.md`, `method-consistency-checklist.md`, `chart-patterns.md`, `chart-design-system.md`, `chart-quality-checks.md`, `minimal-fix.md`
- Medical: `references/medical-figures.md`, `clinical-ai-figure-patterns.md`, `scripts/figure_survey.py`
- Diagram tools: `scripts/figkit.py`, `themes.py`, `build.py`, `lint_figure.py`, `check_drawio.py`, `render_preview.py` (macOS preview without LibreOffice), `venues.json`; examples `example_pipeline.py`, `example_two_panel.py`, `example_teaser.py`, `example_motivation.py`, `example_qualitative.py`, `example_medical_flow.py`, `example_medical_pipeline.py`, `example_surgical_video.py`
- Chart tools: `scripts/research_figures.py`, `chart_demo.py`, `chart_clinical_demo.py`, `chart_self_test.py`; `assets/chart_visual_examples.png`
- `THIRD_PARTY.md` credits; `requirements.txt`; diagrams also need LibreOffice and Poppler for the PDF and previews
