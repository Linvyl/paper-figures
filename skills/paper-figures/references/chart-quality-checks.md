# Render-and-Verify Checklist

## Before plotting

1. Check units, values, finite/missing values, and group order.
2. Check whether the comparison baseline is zero, the original method, an ideal reference, or another real observation.
3. Decide whether cross-panel shared axes are required to avoid misleading comparisons.
4. Define colors and markers *once per full paper*; keep the mapping stable for subsets.

## Before publishing

1. Render 300 dpi PNG and PDF/SVG and inspect at **actual physical width**, not only at 300% zoom.
2. Inspect every panel for clipped or cropped labels, note-card overlap, figure-level legend collisions, and space lost to too-long titles.
3. Check all data points fit intended axes. When an intentionally clipped outlier exists, include a conspicuous arrow with its true numeric value.
4. Check heatmap foreground text contrast; low values need dark text, high values often need white text.
5. Verify exact labels and annotation values against source arrays. Ensure interpretation notes reflect plotted values and include enough context to read without the full paper.
6. Convert to grayscale mentally or with an image export; make sure distinguishing markers, styles, or direct labels remain usable.
7. For scientific figures, prefer PDFs with embedded TrueType text (`pdf.fonttype=42`), not rasterized plots inside PDF.
8. Store plotting code, raw data, and rendered figures separately so that figures regenerate after data updates.

## Common failure modes and fixes

| Symptom | Fix |
| --- | --- |
| Tiny labels illegible in paper | Reduce panels or abbreviate labels before reducing font below 6 pt |
| Notes overlay data | Use `paper_figure(..., notes=...)` or expand reserved note area |
| Color changes between figures | Build `category_styles` mapping once using *all* category names |
| Legend overlaps titles | Put a single figure legend outside plot region or inside a large panel's empty area |
| Zero indistinguishable from missing | Use neutral gray for NaN and label missing explicitly |
| Heatmap has inconsistent meaning | Fix `vmin`/`vmax` across comparable panels |
| Small multiple panels look misleading | Share axes and enforce equivalent limits, tick sets, and normalizations |
| Text is fuzzy in submission | Export PDF or SVG and embed fonts when allowed |
| Attractive chart but unclear conclusion | Add exact baseline, arrows, annotations, or an honest explanatory card |
| Note card has too much text | Shorten prose or export a graph-only manuscript variant |

## Verification command

```bash
python scripts/chart_demo.py --out /tmp/figure-demo
```

Requires Python with `matplotlib` and `numpy`. Validate all sample figures exist, then inspect the PNGs. For each real use, rerun generation from the supplied data and compare numerical annotation values to inputs.
