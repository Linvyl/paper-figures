# Chart Selection and Figure Patterns

## Choose by analytical question

| Analytical purpose | Recommended pattern | Critical details |
| --- | --- | --- |
| Difference from a common baseline for two outcome strata | Paired diverging horizontal bars | Explicit zero; light/dark pair; signed numeric labels; consistent panel x limits |
| Nested/overlapping rates across position/time | Layered area small multiples | Dark primary + light incremental total-minus-primary; same y range; missing values unfilled |
| Quality or accuracy versus computational cost | Scatter with Pareto step frontier | Lower x and higher y favorable; annotate reference/ideal; do not include inaccessible ideal in deployable frontier |
| Large method × model or domain matrix | Annotated heatmap | Shared color normalization; NaNs shown as dashes; mark true maxima; keep exact cell numbers |
| Population average trend versus individual reversals | Trend line + dumbbell panel | Distinct subsection titles; hollow/filled dots; precise legend |
| Categories of failure + how often/how harmful | Stacked bars and scatter with iso-damage contours | Keep prevalence and conditional failure conceptually separate; iso-lines only when products are meaningful |
| Experimental condition comparison | Faceted line or scatter | Fixed encodings and comparable scales; avoid invented smoothing |

The examples below assume `from research_figures import *` and call `apply_paper_style()` first. Supply actual series from the user's dataset.

## 1. Signed difference with two outcomes

```python
fig, axes = paper_figure(ncols=3, width="text", plot_height=2.0, sharey=True)
for ax, dataset in zip(axes[0], data_by_dataset):
    paired_delta_bars(ax, method_names, dataset["correct_delta"],
                      dataset["incorrect_delta"],
                      colors=CORRECTNESS_COLORS)
    ax.set_title(dataset["name"])
    ax.set_xlim(-45, 15)  # Only when this fixed range includes all observations
axes[0, 1].set_xlabel("Difference from control (score points)")
```

If two bars encode correct and incorrect samples, differentiate with direct legend entries and use **the same baseline for both**. Order rows by model groups or another interpretable hierarchy, not in arbitrary order.

## 2. Nested area small multiples

```python
for ax, group in zip(axes[0], grouped_data):
    layered_area(ax, group["x"], group["primary"], group["total"])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)  # Only if 50 is a valid and honest cap
```

Mathematically, filled height for the light area is `total - primary`. If primary is 20 and total is 35, the light increment is 15, **not** 35. Handle total smaller than primary as a data error, not with a silent `max` clamp. If data exceeds the plotted range, show labeled clipping arrows or expand limits.

## 3. Pareto frontier with reference and oracle gap

```python
observations = {"Method A": (25, .58), "Method B": (42, .66), "Method C": (65, .72)}
frontier = draw_pareto_frontier(ax, list(observations.values()))
for name, (cost, quality) in observations.items():
    ax.scatter(cost, quality, s=22, label=name)
ax.set_xlabel("Computation (% of reference)")
ax.set_ylabel("Accuracy")
```

The frontier uses the nondominated envelope: smaller cost is better and larger quality is better. Do not include hypothetical/oracle estimates in the deployable frontier. Compute an oracle gap only when a meaningful comparator exists at the same or smaller budget. Use a subtle translucent green rectangle/band for a genuinely superior region, not as an ungrounded highlight.

## 4. Three-domain matrix heatmap

```python
image = annotated_heatmap(ax, matrix, methods, model_names, vmin=0, vmax=.5)
ax.set_title("Domain name")
# Reuse vmin/vmax across all domain panels; use one shared colorbar.
```

Masked cells should be explicitly marked as missing. Zero is data, missing is absence of data. Use an annotation dagger or other symbol only when its meaning is explained in the caption. Do not apply an automatic maximum-highlighting rule if the goal is distance from a target rather than maximizing the raw number.

## 5. Paired trajectory discrepancies

```python
dumbbell(ax, benchmarks, expected, observed, color="#0072b2")
ax.set_xlabel("Normalized discrepancy")
```

A hollow endpoint and filled endpoint are often easier to compare than a cluster of paired bars. Where the same label sequence appears in multiple models, group rows and add subtle separators or whitespace.

## 6. Error decomposition and iso-lines

Use horizontal stacked bars to show contributors to a total failure share, then separately scatter **prevalence x conditional failure**. Iso-damage lines satisfy:

`overall_failure_percent = prevalence_percent * conditional_failure_percent / 100`

Display those lines only when the denominator definitions make the product mathematically valid. Use a logarithmic x-axis only where that improves interpretation and all x values are positive.

## Evidence rules

- Never convert missing samples to zero or silently interpolate.
- Label data that was traced from a screenshot as approximate; ask for original data when available.
- Do not insert confidence intervals, statistical significance markers, or explanatory arrows without source support.
- Verify that axes units, baselines, data transformations, denominators, and written takeaways refer to the same quantity.
- Preserve structural absences in heatmaps and masked inputs, even if they are visually less tidy.
