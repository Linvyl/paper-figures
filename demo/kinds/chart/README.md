# Data chart: results of a benchmark paper

![Picked variant](best/figure_preview.png)

**What it shows.** The benchmark of nnU-Net Revisited (MICCAI 2024): 19 3D segmentation methods on six datasets, ranked by their mean Dice score, with each family in its own colour and marker. One message: CNN U-Nets trained in nnU-Net lead; Transformers and Auto3DSeg trail the original nnU-Net.

**Three variants, one picked** ([compare.png](compare.png)):

| Variant | Form | Palette (Color Hunt) | Lint at MICCAI (4.8 in, ≥ 6 pt) |
| --- | --- | --- | --- |
| **A, picked** | ranked lollipop of the six-dataset mean, values on the points | [364F6B 3FC1C9 F5F5F5 FC5185](https://colorhunt.co/palette/364f6b3fc1c9f5f5f5fc5185) | 0 findings |
| B | per dataset, difference to nnU-Net (org.), best method named on the right | [111D5E C70039 F37121 FFBD69](https://colorhunt.co/palette/111d5ec70039f37121ffbd69) | 0 findings |
| C | mean DSC against training time (log), marker area = VRAM, Pareto line | [F0E3CA FF8303 A35709 1B1A17](https://colorhunt.co/palette/f0e3caff8303a357091b1a17) | 0 findings |

**Why A.** It reads at thumbnail size: one sorted list, every number printed beside its point, no legend box to decode (the key is a line of coloured words), and only two bold rows: the best method and the reference. B carries more but needs a closer look (18 points per row); C has the most surprising message (compute buys about 1 point) but needs its labels and key to be read.

**Files.** `table1_dsc.csv` (the data), `make_chart.py` (all three variants), `make_compare.py` (side-by-side sheet and `best/`), `variants/<name>/` (PDF, SVG, preview, greyscale, lint), `best/`, `notation_table.md`, `review_log.md`.

```bash
python3 make_chart.py && python3 make_compare.py
```

**Real and ours.** Every DSC, VRAM and runtime value is the paper's Table 1 (page 7), checked by script against the PDF text. The six-dataset mean, the difference to nnU-Net (org.), the family grouping into four colours, the Pareto line, the titles and the layout are ours. The paper prints no mean; it argues that BTCV, BraTS and LiTS are less suitable for benchmarking, so an unweighted mean over all six is a simplification for this demo, not the paper's analysis.

**Not verified.** The lint's text extents come from Matplotlib's renderer, not from a PDF viewer; the PDF was not opened in Acrobat; the figure was not printed. Fonts: Arial (MICCAI allows Helvetica or Arial).

## Credit

Data: Fabian Isensee, Tassilo Wald, Constantin Ulrich, Michael Baumgartner, Saikat Roy, Klaus Maier-Hein, Paul Jäger, "nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation", MICCAI 2024, [arXiv:2404.09556](https://arxiv.org/abs/2404.09556), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The numbers are reused from Table 1; the chart is a new design, not a copy of any figure in the paper. This demo is not affiliated with or endorsed by the authors.

Palettes: [Color Hunt](https://colorhunt.co) (Gal Shir and its users); not affiliated.
