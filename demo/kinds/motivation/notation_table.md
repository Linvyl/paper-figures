# Notation table: SDT motivation figure

| In the figure | Meaning | Source in the paper (arXiv:2310.05262v1) |
| --- | --- | --- |
| Boundary map | binary map, 0 on the instance boundary, 1 inside; prone to false merges at contact pixels | Sec. 1; Sec. 2.1 ("E\|Γb = 0 and E\|Ω\Γb = 1"); Fig. 1b caption |
| Distance transform (DT) | E_DT(x) = d(x, Γb), distance to the instance boundary | Sec. 2.1 |
| Skeleton-aware DT (SDT) | E_SDT(x) = (d(x, Γb) / (d(x, Γs) + d(x, Γb)))^α | Eq. 2 |
| one maximum on the skeleton | E\|Γs = 1, the only global maximum of each instance | Eq. 1 and the text after it |
| low energy at the thin neck: A splits in two | DT gives low values for thin connections, several local optima, over-segmentation | Sec. 1 (p. 2), Sec. 1.1 |
| one gap at the contact: A and B merge | small errors at contact pixels break the boundary and merge instances | Sec. 1 (p. 1); Fig. 1b caption |
| α = 0.8 | curvature of the SDT energy used in the experiments | Sec. 3.1 (p. 7) |
| θ = 0.7 | threshold on the energy that gives skeleton seeds | Sec. 2.2 (p. 5) |
| instances | seeds by connected components, then watershed on the reversed energy | Sec. 2.2 |
| Hausdorff ↓ 45.42 / 160.35 | DCAN, Part A / Part B | Table 1 (p. 8) |
| Hausdorff ↓ 41.84 / 90.86 | DT, same training settings as SDT | Table 1; Sec. 3.1 (p. 7) |
| Hausdorff ↓ 32.29 / 82.40 | SDT | Table 1 |
| DCAN for boundary maps | DCAN predicts the boundary map of instances | Sec. 1.1 (p. 2) |
| A, B | two touching instances | Fig. 1a uses A and B for the same situation |
| Part A / Part B | the two test splits of the gland segmentation challenge (60 and 20 images) | Sec. 3.1 (p. 6) |

Not from the paper: the synthetic shape, and the choice of θ = 0.7 for thresholding DT (the paper gives θ only for SDT; DT is normalised to [0, 1] per instance here so the same threshold applies).
