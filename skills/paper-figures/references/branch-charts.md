# Branch: data visualisation (charts and plots)

For figures that show **measured numbers**. Pass the gate in `intake-ask-first.md` first. Tooling is in `part-b-charts.md`; patterns in `chart-patterns.md`; the design system in `chart-design-system.md`; clinical patterns in `clinical-ai-figure-patterns.md`.

## 1. Questions for this figure

1. What is the claim this chart supports, in one sentence?
2. Where are the numbers: result files, logs, a table in the paper? (Ask for the files. Never read values off a picture, and never type numbers from memory.)
3. What is one data point: a run, a seed, a fold, a case, a dataset?
4. How many runs or folds, and what spread should be shown: standard deviation, standard error, a 95% interval, all points?
5. Which comparison matters most: ours against one baseline, against all, across settings, over time?
6. Which metric, which direction is better, what unit, what natural range?
7. Does the proposed method already have a colour in the other figures?
8. One column or two; a single chart or panels?
9. Any chart habits of the venue or the user (bars against dots, legends against direct labels, grid or no grid)?

## 2. From claim to chart

| The claim is about... | Use | Avoid |
| --- | --- | --- |
| Ours against baselines on a few benchmarks | Grouped bars, or small multiples with the proposed method highlighted | A table drawn as a chart with twenty bars |
| The same methods across many datasets | Small multiples sharing a y axis; or a heat map with values | One crowded grouped bar chart |
| A paired change (before and after, with and without) | Dumbbell or slope chart; paired delta bars | Two separate bar charts |
| A trend over a continuous setting (data size, steps, ratio) | Line with markers and a spread band; log axis when the setting spans decades | Bars for a continuous x |
| A trade-off (quality against cost) | Scatter with the Pareto frontier; label points directly | A double y axis |
| A distribution | Box with points, violin with points, or a strip plot; histogram for one group | Bars of means alone |
| Ablation | Dots per run with the mean marked and a zero line; or delta bars against the full model | A long table of means without spread |
| Classifier quality | ROC or precision-recall curves with spread, AUC in the legend; calibration plot | Accuracy alone when classes are unbalanced |
| Errors by class | Confusion matrix in one hue, normalised, values in the cells | A rainbow matrix |
| Parts of a whole | Sorted horizontal bars; a stacked bar for one or two wholes | Pies with more than four slices; 3-D |
| Many metrics for a few models | Small multiples, one metric each; radar only when the claim is balance across axes of the same scale | Radar with unlike scales |
| Agreement between two measures | Scatter with the identity line; Bland-Altman plot | Correlation coefficient alone |
| Something over time in a sequence (phases, events) | A ribbon: reference above prediction, colour per class | Line plot of class indices |
| Subgroup effects | Forest plot: point and interval per subgroup, a reference line | Bars without intervals |

If a sentence or a small table says it as well, do not draw a chart.

## 3. Build in this order

1. **Load the real numbers** from the user's files into one tidy table: one row per observation, with columns for method, dataset, setting, seed, value. Keep the loading code in the script.
2. **Reproduce a number from the paper** (a mean in a table) from the files before plotting. If it does not match, stop and ask.
3. **Decide the encoding**: what is on x, on y, in colour, in facets. The most important comparison gets position on a common axis; the next gets colour.
4. **Style**: `apply_paper_style()`, then `themes.apply_to_charts(th)` so fonts and colours match the diagrams.
5. **Draw the data**, then the spread, then the reference lines.
6. **Label**: axis titles with units; direct labels on lines or points when there are few series; a legend otherwise, ordered as the series appear.
7. **Highlight**: the proposed method in its paper-wide colour; comparators quieter. One annotation for the reading the caption states, at most.
8. **Size**: set the figure size to the print width in inches and the text to the venue: `apply_venue("nature")` (6-7 pt, Arial) or `apply_venue("ieee")` (about 9 pt). No venue yet: 6.5 to 8 pt. Do not rely on scaling in LaTeX.
9. **Save** as PDF (vector) and PNG at 300 dpi or more with `save_figure`.
10. **Look at it at print size**, in colour and in grey.

## 4. Rules

**Honesty**

- Bars start at zero. A truncated axis is used only for lines or points, and is visibly marked or stated.
- Spread is always shown when there is more than one run, and the caption says what it is and over how many.
- A single run is stated as a single run.
- Axes shared across panels when the panels are compared; independent axes are stated.
- No smoothing without saying so. No dropped points without saying so.
- No double y axes.
- Log scales are labelled as such.

**Colour**

- Categories: the theme's categorical colours, at most about six. More categories means small multiples or direct labels.
- Ordered settings: one hue from light to dark.
- Diverging quantities (gain against loss): two hues meeting at a neutral midpoint, centred on zero.
- Continuous maps: perceptually uniform (viridis, cividis, magma). No rainbow.
- The same method has the same colour in every figure. Decide the mapping once and store it in the script.
- Do not rely on red against green alone; add markers or line styles.

**Text**

- One font family, the same as the diagrams.
- Axis titles say what and in which unit: "Accuracy (%)", "Training videos (thousands)".
- Tick labels horizontal where possible; rotate category names rather than shrink them; prefer horizontal bars for long names.
- Numbers on bars only when there are few bars and the exact values matter; never overlapping.
- Titles inside the figure are short labels ("Dataset 1"), not conclusions; conclusions go in the caption.

**Layout**

- Panels aligned on a grid; tags in the user's style at the top left.
- Legend once for the whole figure when panels share it, outside the data.
- Remove top and right spines, heavy grids and boxes that carry no information, unless the user or venue wants them.
- White background.

## 4b. Defaults measured in published charts

In 542 Nature Medicine and Nature Biomedical Engineering chart figures (`figure-library-findings.md`), these features separated the kept charts from the dropped ones. Use them as defaults unless the user or venue wants otherwise:

- Balanced density: one claim per panel, a few panels (67% of kept, 18% of dropped). Split a figure of many tiny panels.
- Top and right spines removed (46% against 21%); a full box frame around every axis is the commonest trait of dropped charts (54%).
- Series named directly at line ends or on bars (32% against 4%); a boxed legend does not distinguish kept from dropped.
- One shared legend and shared axes across compared panels (20-21% against 0-3%).
- The proposed method in the strong colour, the others grey or light (16% against 2%).
- One hue from light to dark for an ordered setting (24% against 3%); light/dark pairs for paired data such as internal and external validation (15% against 2%).
- ROC, Kaplan-Meier and grouped bars are common and usually plain: give them the most care (highlight, direct labels, shared axes, AUC with its interval in the label).

`python scripts/style_library.py charts` prints the full table; `cards --type D` gives examples.

## 5. Checks

Go through `chart-quality-checks.md`, and in addition:

- A number recomputed from the files matches the paper.
- The chart type matches the claim (section 2).
- Spread shown and explained; n stated.
- Colours match the other figures and work in grey.
- Text within the venue's limits at print size (`venue-specs.md`); with no venue, 6 pt or more.
- The caption can state the reading in one sentence and the chart shows it.

## 6. Common failures

Default Matplotlib styling next to polished diagrams; values typed by hand; means without spread; truncated bar axes; legends covering data; ten colours; pies; value labels on every bar in 4 pt type; panels with different y ranges that look comparable; a chart that shows everything and argues nothing.

## 7. Deliver

The plotting script with the data-loading code, the figure as PDF and PNG, the tidy table of plotted values (CSV), what the spread is and over how many runs, and a statement of what was checked against the paper.
