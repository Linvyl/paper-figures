# Venue specifications

The figure rules of the two venue families this skill knows, as data in `scripts/venues.json` and in words here. `lint_figure.py --venue`, `build.py --venue` and `research_figures.apply_venue()` read the JSON. The target journal's own guide wins over both; remind the user to check it.

## The two families

| | Nature portfolio | IEEE journals and transactions |
| --- | --- | --- |
| Width | 89 mm single column, 183 mm double column | 3.5 in (88.9 mm) single, 7.16 in (182 mm) double; at most 7.16 × 8.8 in |
| Font | Arial or Helvetica | Recommended list: Helvetica, Times New Roman, Arial, Cambria, Symbol |
| Text size at final size | 5 pt minimum, 7 pt maximum | "approximately 9-10 point when viewed at full size" |
| Panel labels | 8 pt, bold, upright, lower case: **a**, **b** | No rule. (a), (b) is common practice: ask |
| Avoid | coloured text (use a key instead), background gridlines, drop shadows, superfluous icons and decorative elements | meaning carried by colour alone: use colour and shape |
| Other | | Check the figure reads from a greyscale printout. Raster images ≥ 300 dpi, line art ≥ 600 dpi |

Sources, read on 17 December 2026: Nature research figure guide, "Preparing figures: our specifications" and "Building and exporting figure panels" (research-figure-guide.nature.com/figures/); IEEE Author Center, "Create Graphics for Your Article", "File Formatting" and "Resolution and Size" (journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/). The current Nature guide gives no 1.5-column width; ask the journal if one is needed.

## How the venue is used

1. Ask the venue in the first round of questions (`intake-ask-first.md`). No venue yet: suggest Nature or IEEE; until the user decides, use `generic` (6 pt minimum, Arial).
2. Defaults follow the venue: width, font, text size, panel labels. Confirm them in one line in the plan; do not ask each one separately.
3. Diagrams: `python scripts/build.py fig.py OUT --width-in 7.2 --venue nature`. The lint reports labels below the minimum and above the maximum in print (`[size]`, `[venue]`); panel tags may reach the venue's tag size.
4. Charts: `apply_paper_style()` then `apply_venue("nature")`, then `themes.apply_to_charts(th)`. This sets the sans-serif font, the text sizes (Nature 6.5 pt body and 6 pt ticks; IEEE 9 pt), the column widths and, for Nature, no background grid.

## When the user wants something else

Text size, font, layout and colour theme are the four things users most often want to differ from the venue. The user's choice wins:

- **Larger text than Nature's 7 pt.** The default is the venue's 5-7 pt (build to 6-7 pt). If the user asks for larger text, do it and say the cost once: the journal may ask for resizing at submission, or the figure must be built wider and scaled down. Save their size as `text_pt` in the profile so it is not asked again.
- **A serif font for Nature, or a font outside IEEE's list.** Do it, say once that the journal may replace it, and keep one family across diagrams and charts.
- **Panel labels in another style.** Follow the user; for Nature, say that the journal will restyle them.

The lint still reports the departure each time; that is expected, and the review log says the user chose it.
