# Figures for medical and clinical papers

Read this when the paper is for a medical journal, a clinical audience, or a health-AI venue. It adds to SKILL.md; it does not replace it. The user's own reference figures and colours still come first (SKILL.md section 1), and notation still follows the paper (section 2).

## Where this guidance comes from, and its limits

- Journal figure specifications and reporting guidelines, linked under Sources.
- Journal-inspired colour palettes from the ggsci project.
- Conventions that recur in clinical AI papers.
- A survey of 1,773 published medical-AI figures from Nature-family and IEEE journals (December 2026), reviewed and labelled by type, design, layout and colour: `figure-library-findings.md`, queried with `scripts/style_library.py`.

## What medical readers expect that ML readers do not

1. **Who was studied comes before how the model works.** A participant flow diagram with counts at every step is expected in trials, diagnostic accuracy studies and prediction-model studies (CONSORT, STARD, TRIPOD and their AI extensions; CLAIM for imaging). Often it is Figure 1.
2. **Every box that holds people or images holds a count.** `n = ...` for patients, examinations, images or lesions, and say which unit. Counts must add up along the diagram; check the arithmetic.
3. **Exclusions are shown with reasons**, to the side of the main spine.
4. **The data split is by patient**, and the figure says so. External validation data is drawn visibly apart from development data.
5. **The reference standard is a named part of the figure**: who or what produced the ground truth.
6. **Intended use is shown**: where the model sits in the clinical pathway and who acts on its output.
7. **Results carry uncertainty**: confidence intervals, and subgroup results where the paper reports them.

## Figure types and how they are laid out

| Figure | Layout | Start from |
| --- | --- | --- |
| Participant flow and data split | Vertical spine, top to bottom; exclusions to the right; split into development and test sets at the bottom; external cohort set apart | `scripts/example_medical_flow.py` |
| Method overview | Horizontal lanes read left to right: (a) data and reference standard, (b) model, (c) evaluation and intended use; lane tags a, b, c | `scripts/example_medical_pipeline.py` |
| Study design or timeline | A time axis left to right with enrolment, index test, reference standard and follow-up marked | `row()` and `polyline()` in figkit |
| Clinical workflow with the AI in it | The current pathway as a row; the AI step inserted and marked with the accent colour; the human decision that follows it shown | `scripts/example_pipeline.py` |
| Qualitative examples | A grid of real images: input, reference, model output, error cases; one row per case | `add("img", ...)`; see rules below |
| Performance charts | ROC or precision-recall curves with CI bands, calibration plots, forest plots of subgroups, Bland-Altman plots | Part B, `research_figures.py` |

Flow goes one way. Do not mix top-to-bottom and left-to-right inside one panel except for the side exclusions of a flow diagram.

## Style

- **Background white, flat shapes.** Nature's guide asks authors to avoid background gridlines, superfluous icons and decorative elements, drop shadows and patterns, and to avoid coloured text.
- **Font**: a standard sans-serif (Arial or Helvetica), embedded, not outlined. Nature asks for text between 5 and 7 pt at final size; other journals ask only for legibility. Follow the target journal; if it sets no number, keep the smallest text at 6 pt or above.
- **Width**: build to the journal's column widths. Nature: 89 mm for one column, 183 mm for two (the current guide gives no 1.5-column width). IEEE: 3.5 in and 7.16 in. Pass the width to `build.py --width-in` and the venue to `--venue` (`venue-specs.md`).
- **Panel tags**: lower-case bold a, b, c in Nature-family journals; upper-case A, B, C in many clinical journals. Use what the journal uses.
- **Restraint**: one accent colour for the thing that matters (the external test set, the AI step, the primary outcome). Clinical journals read saturated multi-colour diagrams as informal.
- **Abbreviations** are spelled out in the caption, every figure, even when the text defines them.

## Colour

Bundled medical themes (`themes.get(...)`), all on white with thin frames and sans-serif type:

| Theme | Colours | Typical home |
| --- | --- | --- |
| `med-nature` | vermilion, sky blue, teal, navy | Nature Medicine, npj Digital Medicine, Nature Communications |
| `med-nejm` | brick red, clinical blue, amber, green | NEJM, NEJM AI, general medicine |
| `med-lancet` | deep navy, red, green, teal | Lancet family, Lancet Digital Health |
| `med-jama` | slate, ochre, cyan, muted red | JAMA Network journals |

These palettes are the ggsci project's palettes "inspired by plots in" each journal. They are not official journal styles; a journal's own figure guide wins.

Meanings that clinical readers already attach to colours. Use them or avoid them deliberately:

- Red and blue for arterial and venous, or oxygenated and deoxygenated blood.
- Red for abnormal, positive or high risk; green for normal. Never rely on red against green alone: add a label, a symbol or a pattern of line style.
- For continuous maps (saliency, perfusion, risk), use a perceptually uniform colour map (viridis, cividis, batlow) or a single-hue ramp. Rainbow and jet maps distort the data and are unreadable for many colour-blind readers; do not use them for new figures, and flag them in figures you are asked to fix.
- Greyscale stays greyscale for CT, MRI and radiographs. Overlays go on top with partial transparency and a colour bar with units.

## Images of patients and scans

- Remove every identifier: burned-in names, dates, accession numbers, institution text in DICOM overlays, faces (including 3-D renderings of head CT or MRI). Say that the images shown are de-identified.
- State the source and licence of every image, and whether consent or ethics approval covers publication.
- Keep radiological conventions (for example the patient's left on the image right) and say which is used when it matters. Add a scale bar to microscopy and pathology images.
- Window and level, stain and magnification belong in the caption.
- Do not alter clinical images beyond uniform contrast adjustment, and say what was adjusted.
- **Generated images**: many publishers do not accept AI-generated images. Anatomy drawn by an image generator can be wrong and cannot be checked. Draw anatomy as simple vector schematics, or use licensed medical illustrations with credit, and disclose any generated image.

## Checks to add for a medical figure

1. Every count in the figure matches the text and the tables, and the counts add up. (Published participant-flow diagrams are usually crude: none of 39 in the style library was kept. Build the flow from this file, not from a typical example.)
2. The unit of each count is stated (patients, examinations, images, lesions).
3. The split is by patient, and the external cohort is separate.
4. The reference standard and who produced it appear.
5. No identifiers are visible in any image.
6. Colour maps are perceptually uniform, with a colour bar and units.
7. Abbreviations are defined in the caption.
8. The figure satisfies the reporting guideline the paper follows (CONSORT-AI, STARD-AI, TRIPOD+AI, CLAIM). Ask the user which one applies.
9. Size, font and file format match the target journal's figure guide.

## Putting numbers under this: surveying published figures

`scripts/figure_survey.py FOLDER --label "..."` measures a folder of figure images: aspect ratios, backgrounds, number and saturation of colours, dominant hues, the most common colours, and a theme proposed from them.

Collecting the figures is the user's step, on a machine with open network access. This outline was run in December 2026 for medical AI (Europe PMC search, figures from the PMC open-access dataset on AWS; 1,773 figures; results in `figure-library-findings.md`). For another field, repeat it:

1. Search an open-access index for the field (for example Europe PMC, restricted to open-access articles with a reuse licence such as CC BY) with terms like "deep learning" or "artificial intelligence" plus the specialty.
2. For each article, fetch the open-access package and keep the figures whose captions mention overview, pipeline, architecture, framework, workflow, flowchart or study design.
3. Record source and licence for each figure. Keep the collection private: the survey measures figures; it does not redistribute them, and no figure is copied into this skill.
4. Run the survey, read `survey_report.md`, preview `survey_theme.json` with `theme_gallery.py`, and look through a sample of fifty figures for the things the script cannot measure: reading direction, panel count, legend placement, icon use.
5. Update the theme and this file with what was found, and say how many figures the numbers rest on.

A few hundred figures already give stable colour statistics; a thousand is better for comparing specialties.

## Sources

- Nature research figure guide: https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications and https://research-figure-guide.nature.com/figures/building-and-exporting-figure-panels/
- Nature guide to preparing final artwork: https://nature.com/documents/nature-final-artwork.pdf
- CONSORT-AI extension: https://pmc.ncbi.nlm.nih.gov/articles/PMC7490784
- STARD-AI reporting guideline: https://pure-oai.bham.ac.uk/ws/files/282528526/STARD_AI_accepted.pdf
- TRIPOD+AI statement: https://ora.ox.ac.uk/objects/uuid:414e5fb8-5575-4b67-b94d-a0833a7cc58a/files/smp48sf448
- CLAIM 2024 update: https://pmc.ncbi.nlm.nih.gov/articles/PMC11304031
- Crameri, Shephard and Heron, The misuse of colour in science communication: https://www.nature.com/articles/s41467-020-19160-7
- Nature feature on visualisation and AI-generated images: https://media.nature.com/original/magazine-assets/d41586-024-03477-0/d41586-024-03477-0.pdf
- ggsci palettes: https://github.com/nanxstats/ggsci
