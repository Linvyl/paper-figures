# README images

Five images for the project README, rendered from HTML with headless Chrome by `make_hero.py`. Every figure in them was made with the skill (see [../kinds/](../kinds/README.md) and [../walkthrough/](../walkthrough/README.md)).

| Image | Shows |
| --- | --- |
| [hero_session.png](options/hero_session.png) | The README hero: ask, four questions, three options, the figure (ICDAR teaser) |
| [gallery_all_kinds.png](options/gallery_all_kinds.png) | One figure of every kind, from seven papers |
| [paper_to_figure.png](options/paper_to_figure.png) | The top of a paper's first page, what the skill took from it, and the figure |
| [one_figure_many_palettes.png](options/one_figure_many_palettes.png) | The CF-Seg figure in eight colour templates |
| [three_venues.png](options/three_venues.png) | Figures for MICCAI, ICCV and ICDAR with each venue's rules |

The images are kept lossless: 256-colour quantizing changed the small legend swatches.

## Credits

Each image carries its credit line. All sources are licensed CC BY 4.0; the images, names and numbers are the authors', the figure designs are ours, and this project is not affiliated with or endorsed by any of the authors.

- López-Rauhut, Zhou, Aubry, Landrieu, "Segmenting France Across Four Centuries", ICDAR 2025, [arXiv:2505.24824](https://arxiv.org/abs/2505.24824). The maps are IGN collections, as described in the paper. `paper_to_figure.png` shows the top of its first page.
- Mehta, De Sousa Ribeiro, Xia, Roschewitz, Santhirasekaram, Marshall, Glocker, "CF-Seg: Counterfactuals meet Segmentation", MICCAI 2025, [arXiv:2506.16213](https://arxiv.org/abs/2506.16213).
- Zhu, Gao, Zhao, "ICAL: Implicit Character-Aided Learning for Enhanced Handwritten Mathematical Expression Recognition", ICDAR 2024, [arXiv:2405.09032](https://arxiv.org/abs/2405.09032).
- Pham, Le, Xie, Mandt, "GeoDiff: Geometry-Guided Diffusion for Metric Depth Estimation", ICCV 2025, [arXiv:2510.18291](https://arxiv.org/abs/2510.18291).
- Isensee, Wald, Ulrich, Baumgartner, Roy, Maier-Hein, Jäger, "nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation", MICCAI 2024, [arXiv:2404.09556](https://arxiv.org/abs/2404.09556).
- Peltekian et al., "Imaging-Based Mortality Prediction in Patients with Systemic Sclerosis", MICCAI 2025, [arXiv:2509.23530](https://arxiv.org/abs/2509.23530) (full author list in [../kinds/dataset/README.md](../kinds/dataset/README.md)).
- Lin, Wei, Gupta, Liu, Sun, Pfister, "Structure-Preserving Instance Segmentation via Skeleton-Aware Distance Transform", MICCAI 2023, [arXiv:2310.05262](https://arxiv.org/abs/2310.05262). The maps in that figure are our illustration of the paper's method; only its numbers are reused.
- Palettes: [Color Hunt](https://colorhunt.co) (Gal Shir and its users); hex codes only, not affiliated.

## Rebuild

```bash
cd demo/palettes && python3 make_demos.py && cd ../hero && python3 make_hero.py   # the palette image needs palettes/out/
```
