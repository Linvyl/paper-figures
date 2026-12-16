# Part B: data charts (Matplotlib)

Create evidence-faithful figures with the compact editorial style found in well-designed ML and scientific research papers. Work from the user's data and question, not from a fixed study-specific template.

## Workflow

0. **Settle the look and the names first.** The theme is the user's choice (SKILL.md section 1). Method names, metric names and units come from the paper; values come from result files or the codebase (SKILL.md section 2).
1. **Establish evidence and plot purpose.** Inspect supplied data, script, table, or reference image. Identify the question, measured variables, units, comparison baseline, grouping, missing data, and most important pattern. Do not invent metrics or fill unknown values. Treat digitized/image-estimated values as approximate.
2. **Select visual grammar.** Consult [references/chart-patterns.md](chart-patterns.md) to choose a chart whose geometry matches the question. Use shared scales for fair small-multiple comparisons. Use different marks or panels when data cannot be compared on one scale.
3. **Apply the style.** Use `scripts/research_figures.py`, beginning with `apply_paper_style()`, then `themes.apply_to_charts(th)` with the theme the user chose (SKILL.md section 1) so charts and diagrams share colours. Preserve the same categorical color-and-marker assignments across all figures in a paper. Consult [references/chart-design-system.md](chart-design-system.md) for detailed sizes and intentional departures.
4. **Implement with reusable, separated code.** Prefer `data.py` or a checked input file for numbers, `style.py` or `research_figures.py` for global design, and `make_figures.py` for the actual plots. Keep findings and benchmark names configurable. Use simple figure-building functions, not one huge procedural script.
5. **Explain the chart if useful.** Use the `notes` argument of `paper_figure` to include a restrained, rounded off-white note card with `What it shows`, `How to read`, `Takeaway`, and optionally `Used for`. Compose takeaways from actual inputs; do not fabricate an interpretation. For manuscript-ready figures, normally export a clean version without the card and put interpretive text in the LaTeX caption.
6. **Export and verify.** Save a 300-dpi PNG and editable/vector PDF; add SVG when requested. Render and inspect the exports at the intended physical size. Fix overflow, labels, contrast, missing data, outlier clipping, and legend collisions. See [references/chart-quality-checks.md](chart-quality-checks.md).
7. **Deliver.** Give the figure(s) and the runnable source. Briefly state chart assumptions and anything approximate. Keep original source files intact unless explicitly asked to modify them.

## Core design defaults

- **Canvas:** clean white background; standard double-column width `6.30 in`, single-column `3.03 in`.
- **Typography:** set by the venue: call `apply_venue("nature")` (Arial or Helvetica, 6.5 pt text, 6 pt ticks, no background grid) or `apply_venue("ieee")` (sans-serif, about 9 pt) after `apply_paper_style()` (`venue-specs.md`). Without a venue, `apply_paper_style()` alone gives a STIX/Times-like serif with base `7.5 pt`, axes titles `8 pt`, ticks and legends `6.5 pt`, notes around `6.2 pt`: it suits ML conference papers, not Nature (7 pt maximum, sans-serif). Never bundle font files.
- **Strokes:** axes and ticks `0.6 pt`; plotted lines about `1.1 pt`; understated grids `#e6e6e6` at `0.5 pt`. Suppress top and right spines. Draw grid behind data.
- **Color:** the user's chosen theme first; within it, restrained semantic roles. Cool light/dark pairs encode outcomes, warm layered shades encode nested categories, distinct model/method identities use stable colors plus markers. Color must never be the only way to distinguish critical classes.
- **Composition:** tightly aligned small multiples, concise titles, shared axes where appropriate, one legend for the whole figure, readable panel tags `(a)`, `(b)`, and direct numeric labels when they add clarity.
- **Interpretation:** reference lines, difference-to-baseline bars, a Pareto frontier, a soft advantage region, a meaningful arrow or dot labels are better than unmotivated decoration.
- **Notes:** an optional neutral explanation card sits *below* the plots, not over data. Use simple analytical prose with no invented claims.
- **Accuracy:** preserve exact data; show missing cells explicitly; do not silently cap or repair values; mark clipped outliers; maintain comparable axes across panels.

## Bundled implementation

The main module is `scripts/research_figures.py` and requires `matplotlib` and `numpy`.

```python
import sys
sys.path.insert(0, "/path/to/paper-figures/scripts")

from research_figures import apply_paper_style, paper_figure, save_figure

apply_paper_style()
fig, axes = paper_figure(
    ncols=2, width="text", plot_height=1.9, sharey=True,
    notes=[
        ("What it shows", "A measured outcome across two cohorts."),
        ("How to read", "Both panels use the same vertical scale."),
        ("Takeaway", "Write a finding verified against the input data."),
    ],
)
# Fill axes[0, 0] and axes[0, 1] with actual data.
save_figure(fig, "output/figure_name", formats=("png", "pdf"))
```

API helpers include:

- `category_styles(names)` for an intentional reusable series legend mapping.
- `panel_label(ax, "(a)")` for consistent panel lettering.
- `paired_delta_bars(ax, labels, a, b)` for two outcomes against a zero baseline.
- `layered_area(ax, x, primary, total)` for nested categories with honest missing-value handling.
- `annotated_heatmap(ax, data, rows, cols)` for matrix values with explicit missing data and optional column maxima.
- `pareto_frontier(points)` and `draw_pareto_frontier(ax, points)` for minimize-x/maximize-y trade-offs.
- `dumbbell(ax, labels, before, after)` for paired comparisons.
- `save_figure(fig, stem, formats=("png", "pdf", "svg"))` for reproducible exports.

Consult `assets/chart_visual_examples.png` for the visual target. Run `python scripts/chart_demo.py --out /path/to/output` to generate a small gallery of synthetic examples and confirm the environment works. These illustrative numbers must never be passed off as research results.

## Conditional guidance

- If editing supplied Matplotlib code, *adapt it* instead of discarding analysis logic. Preserve numerical transformations, then change style and layout in a small diff.
- If starting from an image alone, first check whether the user wants **stylistic inspiration** or a **faithful visual reproduction**. Without the underlying data, digitize/approximate only when approved and label the result approximate.
- If the chart is very dense, prioritize precise encodings, coherent grouping, and legibility over fitting every label at 6-point size. Split panels or go wider before shrinking text.
- If a user wants a slide/dashboard rather than a paper, retain the hierarchy and semantic color logic but **enlarge type and spacing** appropriately. Do not blindly use print-scale fonts for a projector.
- If a paper specifies a different official figure width, font family, accessibility standard, or color convention, follow those requirements and retain the design principles.

## References

- [Design system](chart-design-system.md): visual tokens, layout, spacing, annotation rules and provenance from the reference code.
- [Chart patterns](chart-patterns.md): question-to-chart decision guide and implementation examples.
- [Quality checks](chart-quality-checks.md): rendering QA, edge cases, contrast, interpretation and reproduction.
