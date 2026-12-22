# Review log: teaser

One sentence the figure must carry: *aligned maps of all of metropolitan France from four centuries, each segmented into the same four classes.*
Venue: ICDAR (Springer LNCS), 4.8 in, text ≥ 6 pt, legible in black and white.

## Round 1: correct?

- Every name and number checked against the paper (notation_table.md). 548,305 km², 22,878 km², the four collections and periods, the four classes: all found.
- Found: the paper disagrees with itself on the periods (Table 1 against Fig. 8) and on SCAN50's date (Table 1 against Sec. 3). Used Table 1, flagged in the notation table.
- Found: the first drafts said "labels" for the bottom-right halves. Fig. 1 does not say they are ground truth, and SCAN50 has no historical labels, so at least one is a prediction. Changed to "segmentation" in all three variants.

## Round 2: readable and clean?

- Draft lints: A clean; B 3 findings (legend and grid outside the canvas), C 1 (era pill overflow "21st c. Modern maps"). Fixed: pill width from its text, B's grid and legend moved, canvas made taller.
- Looked at the previews: in A the legend labels "hydrography" and "roads" touched (the lint did not catch it); spacing fixed. In B the legend sat on the bottom tiles; moved below.
- Greyscale: hydrography (2AC6EF) and roads (E07B39) give the same grey. They are the paper's class colours, so we kept them and drew roads as a line swatch (roads are lines on the maps), so the legend reads in black and white.
- Preview quantization had shifted the small swatches (cyan to teal, red to maroon); make.py now pins the class colours in the palette.
- Final lint at ICDAR limits (smallest text 6.5 pt):
  - A: `lint: 15 labels, 24 shapes, 1 arrows checked; 0 finding(s)`
  - B: `lint: 14 labels, 24 shapes, 0 arrows checked; 0 finding(s)`
  - C: `lint: 16 labels, 28 shapes, 0 arrows checked; 0 finding(s)`

## Round 3: what was asked (eye-catching, clean, easy to read)?

- Thumbnail test (preview shrunk to about 300 px): B's France silhouette is recognisable at once and says "country scale"; its four tiles say "four centuries". A reads well but its tiles are small at thumbnail size; C's numbers are clean but its title repeats the paper title and its focal point is split between grid and numbers.
- Pick: **B**. One focal point (the mosaic), one message, two counts, about 25 words outside the tile labels.
