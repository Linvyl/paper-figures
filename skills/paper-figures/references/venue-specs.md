# Venue specifications

The figure rules of the venues this skill knows (Nature portfolio, IEEE journals, MICCAI, ICCV, ICDAR), as data in `scripts/venues.json` and in words here. `lint_figure.py --venue`, `build.py --venue` and `research_figures.apply_venue()` read the JSON. The target journal's own guide wins over both; remind the user to check it.

## Journals: Nature and IEEE

| | Nature portfolio | IEEE journals and transactions |
| --- | --- | --- |
| Width | 89 mm single column, 183 mm double column | 3.5 in (88.9 mm) single, 7.16 in (182 mm) double; at most 7.16 × 8.8 in |
| Font | Arial or Helvetica | Recommended list: Helvetica, Times New Roman, Arial, Cambria, Symbol |
| Text size at final size | 5 pt minimum, 7 pt maximum | "approximately 9-10 point when viewed at full size" |
| Panel labels | 8 pt, bold, upright, lower case: **a**, **b** | No rule. (a), (b) is common practice: ask |
| Avoid | coloured text (use a key instead), background gridlines, drop shadows, superfluous icons and decorative elements | meaning carried by colour alone: use colour and shape |
| Other | | Check the figure reads from a greyscale printout. Raster images ≥ 300 dpi, line art ≥ 600 dpi |

Sources, read on 17 December 2026: Nature research figure guide, "Preparing figures: our specifications" and "Building and exporting figure panels" (research-figure-guide.nature.com/figures/); IEEE Author Center, "Create Graphics for Your Article", "File Formatting" and "Resolution and Size" (journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/). The current Nature guide gives no 1.5-column width; ask the journal if one is needed.

## Conferences: MICCAI, ICDAR (Springer LNCS) and ICCV (CVF)

| | MICCAI and ICDAR (LNCS, one column) | ICCV (also CVPR, WACV: two columns) |
| --- | --- | --- |
| Width | text block 12.2 × 19.3 cm: every figure at most **4.8 in (122 mm)** wide; half width about 2.35 in | column 3¼ in (LaTeX `\columnwidth` 3.281 in, 83.3 mm); full width **6.875 in (174.6 mm)**; gap 5/16 in |
| Body text | Computer Modern 10 pt | Times 10 pt |
| Captions | 9 pt, below the figure | 9 pt; subcaptions 8 pt |
| Lettering in figures | "not smaller than 6 pt (~2 mm)" after scaling; no maximum | no number given: "resize fonts in figures to match the font in the body text" |
| Lines | constant width; not too thin | "choose line widths that render effectively in print" |
| Colour | the printed volume is black and white: the figure must read without colour; no coloured text | "avoid relying only on color": add a second feature (shape, line style, label) |
| Files | vector preferred; line art at least 800 dpi (1200 preferred); alt text required | graphics centred; widths as a fraction of `\linewidth` |
| Pages | MICCAI 8 + up to 2 of references; ICDAR 15 excluding references | 8 + references |
| Also | MICCAI: no wrap figures, no shrinking of spacing (desk rejection); tables at least 8 pt and not images | panel labels (a), (b) |

What published papers do (measured in the PDFs of the venue libraries, printed sizes): see `venue-findings.md` and `python scripts/style_library.py venue --venue miccai --category method`. Those numbers say what accepted papers did, not what the venue requires.

Sources, read on 21 December 2026: Springer LNCS author instructions (resource-cms.springernature.com/springer-cms/rest/v1/content/19242230/data/v17) and the LNCS proceedings guidelines (springer.com/gp/computer-science/lncs/conference-proceedings-guidelines); MICCAI 2026 paper submission guidelines and desk-reject notes (conferences.miccai.org/2026/); ICDAR submission pages (sites.google.com/view/icdar/submission); ICCV 2025 author guidelines (iccv.thecvf.com/Conferences/2025/AuthorGuidelines) and the CVF author kit (github.com/cvpr-org/author-kit). ICDAR before 2021 was printed by IEEE in two columns; the ICDAR library includes some of those papers, marked by year.

## Any other venue

Use the closest family for the rules and say so: Springer LNCS venues (ECCV, MICCAI and ICDAR workshops) follow `miccai`; CVF venues (CVPR, WACV) follow `iccv`; IEEE conferences such as ISBI follow `ieee`; NeurIPS and ICLR are one column about 5.5 in wide and ICML two columns (about 3.25 and 6.75 in), none with figure rules beyond legibility: use `generic` at those widths; Elsevier, ACM and other journals: `generic` plus the journal's guide, which you read first if the user can give it. For the look, use the pooled findings of the three conference libraries (`style_library.py venue --venue all`) and the medical-AI library.

## How the venue is used

1. Ask the venue in the first round of questions (`intake-ask-first.md`): MICCAI, ICCV, ICDAR, Nature, IEEE or other. Until the user decides, use `generic` (6 pt minimum, Arial).
2. Defaults follow the venue: width, font, text size, panel labels (`--venue miccai`, `icdar`, `iccv`, `nature`, `ieee`). Confirm them in one line in the plan; do not ask each one separately.
3. Diagrams: `python scripts/build.py fig.py OUT --width-in 7.2 --venue nature`. The lint reports labels below the minimum and above the maximum in print (`[size]`, `[venue]`); panel tags may reach the venue's tag size.
4. Charts: `apply_paper_style()` then `apply_venue("nature")`, then `themes.apply_to_charts(th)`. This sets the sans-serif font, the text sizes (Nature 6.5 pt body and 6 pt ticks; IEEE 9 pt; the conference targets come from the measured papers), the column widths and, for Nature, no background grid.

## When the user wants something else

Text size, font, layout and colour theme are the four things users most often want to differ from the venue. The user's choice wins:

- **Larger text than Nature's 7 pt.** The default is the venue's 5-7 pt (build to 6-7 pt). If the user asks for larger text, do it and say the cost once: the journal may ask for resizing at submission, or the figure must be built wider and scaled down. Save their size as `text_pt` in the profile so it is not asked again.
- **A serif font for Nature, or a font outside IEEE's list.** Do it, say once that the journal may replace it, and keep one family across diagrams and charts.
- **Panel labels in another style.** Follow the user; for Nature, say that the journal will restyle them.

The lint still reports the departure each time; that is expected, and the review log says the user chose it.
