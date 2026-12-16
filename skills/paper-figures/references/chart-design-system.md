# Publication-Figure Design System

## Source-derived grammar

Generalized from the user's reference `style.py`, `make_figures.py`, and screenshot. This preserves the visible/technical style without binding it to particular benchmarks or models.

The sizes and the serif font below are the style without a venue (an ML conference look). For a journal, `apply_venue()` replaces them: Nature takes Arial or Helvetica at 5-7 pt and no background grid; IEEE takes about 9-10 pt (`venue-specs.md`).

| Element | Default | Role |
| --- | --- | --- |
| Double-column width | 6.30 in | Broad comparison figures with 3 to 5 panels |
| Single-column width | 3.03 in | Trends, paired panels, dense single charts |
| Typeface | Times -> Times New Roman -> STIXGeneral fallback | Scholarly but readable typography |
| Math font | STIX | Symbols match running text |
| Default text | 7.5 pt | Scaled for actual publication width |
| Titles | 8 pt | Quiet, compact editorial hierarchy |
| Axis labels | 7.5 pt | Units and variable names remain readable |
| Tick/legend text | 6.5 pt | Secondary information |
| Number labels/annotations | roughly 5.5 to 6 pt | Precise but unobtrusive |
| Frame and major tick lines | 0.6 pt | Fine hairlines |
| Grid | #e6e6e6, 0.5 pt | Low-priority alignment aid |
| Explanatory note | #f7f6f1 fill, #b5b5b5 border | Second reading layer, off-white card |
| Export | 300 dpi PNG plus PDF, SVG optional | Readable in slides and manuscript |

## What makes this style recognizable

1. **Information-rich, deliberately restrained.** Small chart geometry with very fine lines. White space is functional; no thick borders, giant titles, rounded cards around every subplot, drop shadows, or gradients.
2. **A consistent figure grammar.** Small multiples are aligned and often share y limits; panel titles sit close to axes; `(a)` and `(b)` tags are compact and bold. A method or model keeps the same color and marker across the paper.
3. **Semantic color rather than arbitrary decoration.** In the reference, correctness is encoded in a light/dark blue pair; leakage uses dark red plus salmon incremental area; process traps use blue/red/ochre; model identities use an Okabe-Ito-like categorical palette.
4. **Sparse, targeted annotation.** Put values at ends of divergence bars, and label important baseline/ideal points. Put a thin vertical baseline at zero. Show the efficient frontier in muted gray instead of drawing a flashy trendline through unrelated points.
5. **Embedded teaching.** The optional explanation card tells the reader what is measured, how to interpret encodings, what the data supports, and where the result fits the research question. This is particularly helpful for presentations and internal reviews.

## Color and contrast

- Cool correct/incorrect pair: `#7fb3d5`, `#1f4e79`. Use a dark baseline line at zero.
- Primary/additional leakage pair: `#b2182b`, `#f4a582`. The light band is **incremental**, between primary and total, so vertical heights are not double counted.
- Categorical color sequence: `#0072b2`, `#e69f00`, `#009e73`, `#d55e00`, `#cc79a7`, `#6a3d9a` with further muted colors.
- Failure-pattern triple: `#4f86c6`, `#d1495b`, `#edae49`.
- Baselines and frontiers: `#999999`; meaningful benefit region: `#2a9d8f` at ~7% opacity; explanatory accent: `#d4a017`.
- Add unique shapes and legend labels when mapping categories to colors. Check when converted to grayscale. Avoid relying solely on red/green.

## Spacing and hierarchy

- Keep chart titles short and factual. Put math, units, and measurement details on axes.
- Use 2 to 5 panels across a full-width figure. Three panels work well for benchmark comparisons, five for tiny aligned area charts. Do not force five panels with long tick labels or variable scales.
- Start subplot spacing around `wspace=0.08` to `0.18` and increase until labels no longer collide.
- Share y scales when comparing magnitudes of the same metric. Hide duplicate tick labels in later panels.
- For bar comparisons, use meaningful zero reference, especially if signed differences are plotted.
- Set plot limits to include extreme values and numeric annotations. If intentionally clipping to emphasize a main scale, mark outliers visibly with arrows and exact labels.
- Keep legends consolidated, with descriptive labels and no frame. Avoid large empty gaps between legend and charts.
- For annotated heatmaps, explicit missing values should appear in a neutral gray distinct from values near zero. Mark maxima in bold only when maxima are meaningful for the comparison.

## Explanatory card guidance

Use when figures need to stand alone for a collaborator, peer reviewer, or reader unfamiliar with the study. Include up to four statements:

- `What it shows`: define every axis, denominator, and unit; say how points/groups are aggregated.
- `How to read`: explain colors, markers, thresholds, shading, direction of improvement, or unusual geometry.
- `Takeaway`: one to two observations directly supported by plotted evidence. Do not claim significance without statistical evidence.
- `Used for`: research question or section, but omit when there is no such context.

Create the plot and note together via `paper_figure(..., notes=[...])`. The helper reserves a lower figure grid cell rather than drawing text over data. Write concise text. If the explanatory card dominates the chart, shorten it or move the explanation to a separate caption.

## Manuscript vs review variants

- **Review/teaching:** image contains both graph and note card.
- **Submission/camera-ready:** graph only, with interpretation written in the paper's caption. Generate separate clean export, not a crop that may discard labels.
- **Presentation:** keep panel logic and palette, but enlarge all typographic scales and strokes proportionally to physical display size.
