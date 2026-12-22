# Dataset and study flow: SSc mortality prediction (MICCAI 2025)

![Study data, variant B](best/figure_preview.png)

The data behind a real MICCAI 2025 paper, drawn with the paper-figures skill as a study-flow figure for 4.8 in (MICCAI, one column):

1. one registry patient over three years (the paper's own CT scans);
2. registry → quality check → **2,125 CT scans analysed**;
3. the label per scan at 1, 3 and 5 years (181, 326, 428 scans), with the class imbalance visible at a glance;
4. the split by patient: 5-fold GroupKFold for deep learning, 64 / 16 / 20 % for radiomics.

Every number and step comes from the paper, with page and section in [notation_table.md](notation_table.md). What the paper does not report (patients, scans excluded) is marked "not reported" or left out, never estimated.

## Three variants, one pick

![Three variants side by side](compare.png)

| Variant | Layout | Palette (Color Hunt) | Lint at MICCAI size |
| --- | --- | --- | --- |
| A | vertical CONSORT-style spine, exclusion at the right | f5f5f5f0545430475e121212 (slate, coral) | 0 findings |
| **B, picked** | four bands: patient strip, flow, labels, split | eee2deea906cb313122b2a4c (navy, red, blush) | 0 findings |
| C | two columns: headline number and two patients; labels and split | 753422b05b3bd79771ffebc9 (earth) | 0 findings |

B won because it opens on real images, has one dark focal box and one accent colour (deaths, year 3), and is the only one that keeps every step the paper reports. Why the other two lost: [review_log.md](review_log.md).

Files: [best/](best/) (`figure.pptx`, `figure.drawio`, preview, greyscale, lint), [variants/](variants/), the script [ssc_data.py](ssc_data.py) and [make_variants.py](make_variants.py) (`python make_variants.py`).

## Credit

Paper: Alec K. Peltekian, Karolina Senkow, Gorkem Durak, Kevin M. Grudzinski, Bradford C. Bemiss, Jane E. Dematte, Carrie Richardson, Nikolay S. Markov, Mary Carns, Kathleen Aren, Alexandra Soriano, Matthew Dapas, Harris Perlman, Aaron Gundersheimer, Kavitha C. Selvan, John Varga, Monique Hinchcliff, Krishnan Warrior, Catherine A. Gao, Richard G. Wunderink, G. R. Scott Budinger, Alok N. Choudhary, Anthony J. Esposito, Alexander V. Misharin, Ankit Agrawal and Ulas Bagci, "Imaging-Based Mortality Prediction in Patients with Systemic Sclerosis", MICCAI 2025, [arXiv:2509.23530](https://arxiv.org/abs/2509.23530), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

- **From the paper:** the CT images (Fig. 1, patients P3 and P1, extracted unchanged; see [image_sources.md](image_sources.md)), every count, percentage, step and term.
- **Ours:** the layout, the colours, the bars drawn from the reported counts, and the fold grid (a schematic of GroupKFold: which patient groups a fold holds out is not reported).
- This demo is not affiliated with or endorsed by the authors. The scans are from the Northwestern Scleroderma Registry, shown as published in the paper.

## Not verified

- No PDF was made: this machine has no LibreOffice. The preview comes from `render_preview.py` (macOS Quick Look), and the `.drawio` file was not opened in draw.io.
- Text widths in the lint are estimates.
- The counts were checked against the paper's text, not against the authors' data or code (none is linked in the paper).
