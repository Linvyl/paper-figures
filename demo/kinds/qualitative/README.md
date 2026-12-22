# Qualitative comparison: GeoDiff on a glass oven door

![The picked variant](best/figure_preview.png)

**What it shows.** One Booster scene with a glass oven door. A large input photo gives the eye a place to start. To its right are the full depth maps of the ground truth, three baselines and GeoDiff. Below each map is the same dashed region, cropped at the same place and scale. In the crops, MiDas and ZoeDepth break the door into a separate region, while GeoDiff keeps one smooth surface, like the ground truth. Each method's AbsRel on Booster (Table 1) sits under its crop. The figure is sized for ICCV double-column width (6.875 in), and its text is at least 6.6 pt in print.

**Variants** ([compare.png](compare.png)): all three lint with 0 findings at ICCV limits.

| | Layout | Verdict |
| --- | --- | --- |
| A | grid, two scenes × six columns | complete, but at 1 in per image the door break is small, and the kitchen row adds little: the differences there are slight |
| **B** | **large input, full maps, and the same region zoomed for every method** | **picked**: the zoom row makes the difference obvious even at thumbnail size; it has one headline, one framed column and one mark |
| C | large input, GT beside GeoDiff, baselines below, numbers in a card | strong focal point, but the reader has to match tiles across two rows, and the card competes with the images |

**Files:**
- `geodiff_qualitative.py` draws the figure (`A`, `B` or `C`).
- `build_variants.py [PICK]` builds all three variants, lints them, renders previews and writes `compare.png` and `best/`.
- `best/` holds `.pptx`, `.drawio`, preview, greyscale and lint.
- Also included: `notation_table.md`, `image_sources.md` and `review_log.md`.

## Credit

Images and numbers are from **Tuan Pham, Thanh-Tung Le, Xiaohui Xie, Stephan Mandt, "GeoDiff: Geometry-Guided Diffusion for Metric Depth Estimation", ICCV 2025**, [arXiv:2510.18291](https://arxiv.org/abs/2510.18291), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The scenes come from the Booster benchmark, as shown in the paper's supplementary Figs. 13–14. The AbsRel values are from Table 1. This demo is not affiliated with or endorsed by the authors.

**What is real and what is ours:**
- **Real:** every depth map and photo, which are the paper's own images, only resized and cropped; every number; every method name.
- **Ours:** the layout, the headline, the dashed region and its crops, the footer text, and the choice of this scene among the two the authors show.

**What was not verified:**
- **Setting of the GeoDiff map:** the paper does not say whether the GeoDiff maps in Figs. 13–14 are its metric (Ours†) or GT-aligned output.
- **Colour scale:** no scale is given for the colour map, so the figure has no colour bar.
- **MiDas comparison:** the MiDas number is GT-aligned and so is not directly comparable with the other numbers, which are metric. The figure says so.
- **Rendering:** no PDF was made, because there is no LibreOffice on this machine. The preview comes from macOS Quick Look, and the `.drawio` file was not opened in draw.io.
- **Failure cases:** there is no failure case of GeoDiff. The paper's figures show none, and in the kitchen scene (variant A) GeoDiff's pan differs in colour from the ground truth at the rim, which we could not interpret without a scale.
