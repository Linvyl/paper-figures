# How published clinical and surgical AI papers build their figures

Read this with `medical-figures.md` when the paper is clinical AI, surgical video, medical imaging or a medical vision-language model. `medical-figures.md` says what journals and reporting guidelines ask for; this file says what authors actually draw. For counts over many papers (1,773 figures: which designs, layouts, colours and chart styles were kept), see `figure-library-findings.md`; this file keeps the close reading of ten papers, with font sizes measured from vector PDFs.

## What this rests on

A close reading of every figure in ten papers the skill's author collected (about seventy figures), with font sizes, fonts and fill colours measured from the PDF vector data where the figures are vector:

| Short name | What it is | Venue |
| --- | --- | --- |
| EVLF-FM | Clinical vision-language foundation model | Nature Medicine, 2026 |
| SAIS | Vision transformer decoding surgeon activity | Nature Biomedical Engineering, 2023 |
| Halsted | Vision-language platform mapping surgical video | arXiv preprint, 2026 |
| SurgTEMP | Temporal-aware surgical video question answering | Medical Image Analysis, 2026 |
| SurgFormer | Dataset and multi-task surgical workflow framework | Medical Image Analysis, 2025 |
| Surgical-DINO | Adapter learning for depth estimation | Springer journal template |
| Handover | Event-level instrument handover detection | CVPR workshop, 2026 |
| EgoSurgery-Phase | Surgical phase dataset with gaze | Conference paper |
| VideoMAE | Masked video autoencoders (general vision) | NeurIPS |
| CLEVR | Diagnostic VQA dataset (general vision) | CVPR |

Ten papers is a sample, not a survey: treat the patterns as good precedents, not as rules, and never as statistics about the field. Nothing from these papers is copied into the skill: no images, no figure layouts traced, only observations and colour values. Do not redraw any of their figures for a user; use the patterns.

## Measured facts

- **Label size**: median 5.5 to 6.7 pt in every paper whose labels are vector text (Nature Medicine 5.5, Nature BME 6.5, Halsted 6.7, CLEVR 6.7, SurgTEMP 6.3). One paper has plot labels with a median of 2.7 pt after scaling: they cannot be read in print. Build to 6 pt or above at final width.
- **Fonts**: always sans-serif inside figures, even when the body text is serif. The Nature-family papers use the journal's own sans face throughout. Five of the ten papers show Matplotlib's default font (DejaVu Sans) in charts next to another font in diagrams. Mixed fonts are the commonest visible flaw: set one family for diagrams and charts (`themes.apply_to_charts`).
- **Width**: overview figures span both columns (about 16 to 18 cm). Single charts sit in one column (about 8 to 9 cm).
- **Fills**: every method diagram uses three or four fill colours plus a light grey. Measured sets are listed under Colour below.

## Which figure goes where

- **Nature-family papers** open with *what the system does*: Figure 1 is input, model as one box, and the kinds of output, plus the clinical capabilities. The architecture comes late (in Methods), after the results figures. Results figures follow the order of claims: internal validation, external validation, human evaluation, qualitative examples.
- **Vision and medical-imaging journal papers** open with the architecture, then module detail, then dataset figures, then charts, then qualitative comparisons.
- **Dataset papers** spend the first figures on the data: example frames per class, class distribution, annotation scheme, then the model.

Ask the user which of these the paper is before planning Figure 1.

## Method and overview diagrams

Patterns that recur, with where they were seen:

1. **Real data enters the diagram as real data.** Video frames or scans are shown as small thumbnails at the entry point (as a film strip for video), never as an icon of a camera. Seen in nearly every paper. Use `add("img", ...)` with de-identified frames.
2. **The model is one calm colour.** SAIS draws every model block in one green and every output in cream; data is grey. Colour marks the *role* of a block, not its position in the sequence.
3. **Nested timeline for video.** Procedure bar, one segment picked out, dashed guide lines fanning down to the next bar that shows the segment's contents, repeated for a finer level. SAIS and Halsted both build their first figure on this. Start from `scripts/example_surgical_video.py`.
4. **Lanes with header bands.** EVLF-FM stacks three boxed stages (architecture, second training stage, applications), each with a full-width coloured header band and white title text. SurgTEMP's data-curation figure uses four vertical lanes with a tinted background each. Start from `scripts/example_medical_pipeline.py`.
5. **Numbered steps named beside the flow.** SAIS writes "Step 1 ... Step 4" as plain text in the gap between two parallel streams, so the boxes stay short. EVLF-FM numbers its data-curation list with circled digits.
6. **Trainable against frozen is marked on the block.** Two papers use a small flame and snowflake; explain the marks in a legend inside the figure. A dashed outline or a lighter tint does the same job without icons and survives greyscale.
7. **Tokens are rows of small squares**, coloured by modality, with a legend. Tensor names sit next to arrows in math italics and match the equations.
8. **One representation, many heads.** Multi-task models end in a column of small head blocks, each a different category colour, each with its task name to the right (SurgFormer, Handover).
9. **Same architecture, different task** is shown by repeating a small column three times with a double arrow and the words "same architecture" between them (SAIS), not by one diagram with three outputs.
10. **Self-training loops** are drawn as a four-step cycle with a rotate glyph in the middle and step names on the connectors (Halsted).

Arrow style differs by venue: thick block arrows in the model's colour for the main spine in Nature-family figures; thin black arrows in vision papers. Keep one style per figure.

## Dataset figures

- **Example grid**: one frame per class in a row or two, class name under each. Nothing else. (EgoSurgery-Phase, SurgFormer.)
- **Modality list with counts**: thumbnail, name and a horizontal bar with the count at its end, sorted from largest to smallest (EVLF-FM). This replaces a pie and reads faster.
- **Task taxonomy as cards**: a grid of cards, each with a header band coloured by level, an example question, frames and an answer (SurgTEMP). The caption repeats the colour key in words.
- **Class distribution**: bars with the count printed above each bar. Three of the ten papers use pies, one with twelve slices: prefer sorted bars; pies with more than four slices are hard to compare.
- **Duration and length distributions**: overlaid density curves, one small panel per task, shared axis label (Halsted).
- **Hard cases**: a 2 by 3 grid of frames, each labelled with the difficulty it shows (smoke, blur, occlusion) (SurgFormer).

## Result charts

| Pattern | How it is built | Seen in |
| --- | --- | --- |
| ROC curves across sites | One panel per test site, title "Train: A → Test: B", shaded band for spread over repeated runs, AUC values written in the legend, sorted high to low | SAIS |
| Bars with the raw points | Bars for the mean, error bar, individual runs as dots over the bar | Halsted |
| Highlight bars in small multiples | One small panel per dataset; every comparator in one colour, the proposed model in a contrasting dark colour; no per-model legend needed | EVLF-FM |
| Ordered settings as a ramp | Zero-shot to 64-shot drawn in one hue from light to dark; the zero-shot baseline in a separate warm colour | EVLF-FM |
| Ablation as dots | One row per removed part, a dot per run, the mean as a diamond, a dashed zero line; x axis is the change against the full model | SAIS |
| Box with strip | Two or three systems, every sample visible | SAIS |
| Rating scales | One row per criterion, box plus mean and CI on a 1 to 5 axis, criterion marked with a coloured initial | EVLF-FM |
| Radar | Many datasets or tasks, three or four models; used when the claim is "balanced across tasks" | EVLF-FM, SurgTEMP |
| Confusion matrix | One sequential hue, values printed in cells, normalised when classes are unbalanced | Handover, SurgFormer |
| Embedding map | UMAP coloured by category, dashed boxes around the clusters the text discusses, example frames below with matching coloured tags | Halsted |
| Timeline ribbon | Reference above prediction, colour per phase, shared time axis; or one row per class with a tick per event | SAIS, SurgFormer |
| Attention over time | A strip of cells in one hue from low to high importance, with the most important frames pulled out and outlined | SAIS |

`scripts/chart_clinical_demo.py` draws five of these with synthetic numbers (ROC with band, highlight bars, ablation dots, ordered ramp, timeline ribbon). Copy the panel you need.

Rules these charts share: the y axis starts at zero for bars; the same model keeps the same colour in every figure of the paper; spread is always shown and the caption says what it is (standard deviation, standard error or a 95% interval) and over what (runs, folds, cases); panels are tagged a, b, c in bold lower case at the top left.

## Qualitative figures

- **Grounding examples**: scan with reference and predicted boxes in two line styles, the overlap score in a corner tag, the model's text beside the image in a light grey card (EVLF-FM). Rows by modality, the modality name at the far left.
- **Answer comparisons**: one column per question; frames on top; then one card per model in a fixed order, each model with its own pale background, the proposed model last; the decisive words coloured (SurgTEMP). Keep the highlight to one colour and say in the caption what it marks.
- **Attribution maps**: original frame beside the map; a single-hue or perceptually uniform map (magma, viridis). One paper overlays a rainbow map: do not copy that.
- **Depth or segmentation comparisons**: a strip with the input first, the methods in columns, names under the columns, the proposed method last (Surgical-DINO).
- **Privacy**: faces in open-surgery frames are blurred in the figures (Handover, EgoSurgery-Phase). Do the same and say so.

## Colour, as measured

Fill colours read from the vector data. Colour values are facts, not designs; the bundled themes below are built from them.

| Theme | Roles | Source of the values |
| --- | --- | --- |
| `clin-green-cream` | model `71C59D`, data `F2F2F2`, outputs `FFF2CC`, pastel categories `DEEBF7` `DEC8EE` `E99675`, black outlines | SAIS |
| `clin-teal-violet` | data side `286C5F`, prediction side `513D96`, bridge `FFDB8D`, cards `F0F0F0`; categories from the ColorBrewer Set2 palette | Halsted |
| `clin-amber-navy` | comparators `FFA600`, proposed `003F5C`, header bands `8064A2` and `376092`, ordered ramp `C6DBEF` to `3182BD`, baseline red `D73027` | EVLF-FM |

Shared habits: white page; one or two saturated colours and the rest pale; grey for anything that is context; category colours are pastel in diagrams and mid-saturation in charts; the proposed model is the darkest or most saturated mark in a chart.

## What not to copy from these papers

Published does not mean good. Seen in this set, and to be avoided:

- Labels far below 6 pt after scaling; value labels printed over each other on crowded grouped bars.
- Pies with many slices; three-dimensional or shadowed pies.
- Red against green as the only difference between two lines.
- Rainbow heat maps over images.
- Charts in one font and diagrams in another; default Matplotlib styling next to polished diagrams.
- Cartoon mascots and emoji as stand-ins for a model or a user. They date a figure quickly and clinical journals read them as informal; a labelled box is enough.
- Several highlight colours inside running text in one figure.
- Screenshots of a dark-themed product interface as a figure: unreadable at column width. Crop to one panel or redraw the layout.

## Using this in a session

1. Ask which kind of paper it is and which figure is being made (overview, architecture, dataset, results, qualitative).
2. Pick the matching pattern above and the example script to start from.
3. The user's own reference figures and colours still come first (SKILL.md section 1). The three `clin-` themes are offered like any other theme.
4. Run the checks in `medical-figures.md` and the lint.
