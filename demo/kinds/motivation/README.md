# Motivation figure: SDT (MICCAI 2023)

![SDT motivation figure, picked variant](best/figure_preview.png)

**What it shows.** Why instance segmentation of glands needs a new representation: a boundary map merges two touching
glands after one small error at their contact, the distance transform splits a gland at its thin neck, and the
skeleton-aware distance transform (SDT) keeps one maximum along the skeleton, so A stays whole and B stays separate.
Under each column is the paper's own Hausdorff distance (Table 1, lower is better).

**Three variants, one pick** ([compare.png](compare.png)):

| Variant | Layout | Palette | Lint at MICCAI 4.8 in |
| --- | --- | --- | --- |
| A | two rows with the same geometry: energy, seeds, instances | the authors' Fig. 1 colours | 0 findings |
| B | the energy along the skeleton of A as a profile chart, results below | Color Hunt cool `1b262c0f4c753282b8bbe1fa` | 0 findings |
| **C (picked)** | three equal columns: boundary map, DT, SDT, each with its instances, a verdict and its number | Color Hunt warm `eee2deea906cb313122b2a4c` | 0 findings |

C won because it reads at thumbnail size: three identical columns, so the eye goes straight to what differs; one verdict
per column; the SDT column tinted as the focal point; real numbers right under each claim. B explains the mechanism best
but leaves an empty corner; A's maps are small at 4.8 in.

**Real and drawn.** The numbers are the paper's (Table 1). The maps are ours: computed with the paper's definitions
(Eq. 2, α = 0.8, θ = 0.7) on a synthetic shape, and the gap in the boundary map is a schematic error. The figure says so.
No image is copied from the paper. Details: [notation_table.md](notation_table.md), [image_sources.md](image_sources.md),
[review_log.md](review_log.md).

**Files.** `best/figure.pptx` and `best/figure.drawio` (editable), preview and greyscale PNGs, lint report.
Rebuild: `python build_all.py && python make_compare.py` (writes `out/`, ignored by git, and the maps in `images/`).

**Not verified.** No PDF: this machine has no LibreOffice, so previews come from `render_preview.py` (macOS Quick Look);
text widths in the lint are estimates; the .drawio file was not opened in draw.io. The skeleton uses Zhang-Suen thinning,
not the Lee et al. algorithm of the paper; thresholding DT at θ = 0.7 after per-instance normalisation is our choice
(the paper gives θ only for SDT).

**Credit.** Zudi Lin, Donglai Wei, Aarush Gupta, Xingyu Liu, Deqing Sun, Hanspeter Pfister, "Structure-Preserving
Instance Segmentation via Skeleton-Aware Distance Transform", MICCAI 2023,
[arXiv:2310.05262](https://arxiv.org/abs/2310.05262), licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Redrawn in our own layout with the paper-figures skill; not
affiliated with or endorsed by the authors. Palettes from [Color Hunt](https://colorhunt.co).
