# Teaser (Figure 1): Segmenting France Across Four Centuries

![The pick: hero map and four split tiles](best/figure_preview.png)

A first-page figure for a real ICDAR 2025 paper, built with the skill's teaser branch at ICDAR size (Springer LNCS, 4.8 in, text at least 6 pt). The paper opens with a new dataset, so the teaser shows what one sample looks like and the scale, in about 25 words. The message is **aligned maps of all of metropolitan France from four centuries, each segmented into the same four classes.**

![Three layouts, one pick](compare.png)

| Variant | Layout | Palette | Lint (ICDAR) |
| --- | --- | --- | --- |
| A | four split tiles on a time arrow, legend and counts below | Color Hunt earth `f0e3caff8303a357091b1a17` | 0 findings |
| **B (pick)** | the whole-France mosaic beside a 2 × 2 grid of split tiles | tones of the État-Major map | 0 findings |
| C | a 2 × 2 grid beside three headline counts | Color Hunt cool `27374d526d829db2bfdde6ed` | 0 findings |

**Why B.** At thumbnail size the France silhouette is recognised at once and carries "country scale". The four tiles carry "four centuries" without a single arrow. There is one focal point and two numbers. A is the clearest story of time, but its tiles are small. C is tidy, but its attention is split between the grid and the numbers.

A *split tile* is one tile of the paper's Fig. 1: the map at top-left and the paper's segmentation of it at bottom-right, joined along the diagonal. The layout is ours. The authors' Fig. 1 is a two-row grid with a France outline, and we did not trace it.

## Files

- `teaser.py` draws the three layouts (`python teaser.py OUT A|B|C`).
- `make.py` builds, lints and renders all three, keeps the pick in `best/`, and draws `compare.png`.
- `prep_images.py` crops the images from the paper's PDF.
- `best/` holds `figure.pptx` and `figure.drawio` (editable), `figure_preview.png`, `figure_gray.png` and `figure_lint.txt`.
- `variants/` holds a preview of each layout.
- `notation_table.md` gives the source of every word and number.
- `image_sources.md` gives the source of every image.
- `review_log.md` records the three review rounds.

## What is real and what is ours

- **Real, from the paper:**
  - the map tiles and their segmentations (Fig. 1);
  - the État-Major mosaic of France (Fig. 8);
  - every number (548,305 km², 22,878 km²);
  - every name and period (Table 1, Sec. 3);
  - the class colours.
- **Ours:**
  - the layouts;
  - the diagonal join of map and segmentation;
  - the wording of the short phrases;
  - the palettes of the figure frame.

## Not verified

- No PDF was made, because this machine has no LibreOffice. The previews come from `render_preview.py` (macOS Quick Look), and the `.drawio` was re-rendered by `check_drawio.py`, not opened in draw.io.
- Text widths in the lint are estimates.
- The paper does not say which model produced the segmentations in Fig. 1. The figure calls them "segmentation", not ground truth.
- The paper gives two sets of dates for its collections (see `notation_table.md`). We used Table 1.

## Credit

López-Rauhut, M., Zhou, H., Aubry, M., Landrieu, L. "Segmenting France Across Four Centuries." *ICDAR 2025.* [arXiv:2505.24824](https://arxiv.org/abs/2505.24824). Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The images are cropped and recombined as described in `image_sources.md`. The maps are IGN collections, as described in the paper. This demo is not affiliated with or endorsed by the authors.
