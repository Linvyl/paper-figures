# Image sources

No image was cropped from the paper. Every map in the figure is computed by `toy.py` on a synthetic shape drawn by us
(two touching instances, one with a thin neck), using the paper's definitions:

| Map | How it is made | Definition from |
| --- | --- | --- |
| Boundary map | 1 inside, 0 on a 4-pixel boundary; one 24-pixel gap at the A-B contact stands for a small prediction error (schematic) | Sec. 2.1, Fig. 1b |
| DT | OpenCV Euclidean distance transform per instance, normalised to [0, 1] | Sec. 2.1 |
| SDT | Eq. 2 with α = 0.8, ε = 1e-6; skeleton by Zhang-Suen thinning after Gaussian smoothing (the paper uses Lee et al. [8]) | Eq. 2, Sec. 2.1, Sec. 3.1 |
| Instances | seeds = connected components of E > 0.7; priority-flood watershed on the reversed energy | Sec. 2.2 |

Numbers: Table 1 of Lin, Wei, Gupta, Liu, Sun, Pfister, "Structure-Preserving Instance Segmentation via Skeleton-Aware
Distance Transform", MICCAI 2023, arXiv:2310.05262, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
