# Notation table: nnU-Net Revisited results chart

Source: Isensee et al., "nnU-Net Revisited", MICCAI 2024, arXiv:2404.09556, **Table 1, page 7** (DSC in %, VRAM in GB, runtime in A100 GPU hours).

| Item in the figure | Meaning | Source |
| --- | --- | --- |
| Method names (19) | exactly as in Table 1 row headers, reference numbers dropped | Table 1, p. 7 |
| BTCV, ACDC, LiTS, BraTS, KiTS, AMOS | the six datasets, column headers of Table 1 | Table 1, p. 7 |
| DSC (%) | Dice Similarity Coefficient, percent | Table 1 caption |
| nnU-Net (org.) | the original nnU-Net, the reference line | Table 1, first row |
| CNN U-Net in nnU-Net / Transformer in nnU-Net / Mamba in nnU-Net | Arch. column = CNN / TF / Mam, nnU column = Yes | Table 1 |
| Auto3DSeg | nnU column = No; the A3DS rows ("A3DS": Auto3DSeg) | Table 1 caption |
| Training time (A100 GPU hours) | "RT": runtime in GPU hours on A100 40GB PCIe | Table 1 caption |
| GPU memory (VRAM) | VRAM [GB] column | Table 1 |
| **Mean DSC over the six datasets** | **computed by us**: unweighted mean of the six DSC values of a row; the paper does not print it | derived from Table 1 |
| **DSC difference to nnU-Net (org.)** | **computed by us**: DSC of a method minus DSC of nnU-Net (org.) on the same dataset | derived from Table 1 |
| Line in variant C | the non-dominated set (least time for a given mean DSC), computed by `pareto_frontier` | derived |

All 19 rows of `table1_dsc.csv` (6 DSC values, VRAM, runtime) were checked by a script against the token sequence of the PDF's page 7: 0 mismatches.

Means used in variants A and C (two decimals; the figure prints one):

| Method | Mean DSC (%) |
| --- | --- |
| MedNeXt L k5 | 88.16 |
| MedNeXt L k3 | 88.12 |
| nnU-Net ResEnc XL | 87.58 |
| nnU-Net ResEnc L | 87.56 |
| nnU-Net ResEnc M | 87.14 |
| No-Mamba Base | 87.07 |
| U-Mamba Bot | 87.05 |
| STU-Net L | 86.90 |
| nnU-Net (org.) | 86.77 |
| U-Mamba Enc | 86.59 |
| STU-Net B | 86.53 |
| STU-Net S | 86.00 |
| CoTr | 85.82 |
| SwinUNETRV2 | 85.30 |
| A3DS SegResNet | 84.97 |
| SwinUNETR | 83.74 |
| nnFormer | 83.05 |
| A3DS DiNTS | 77.60 |
| A3DS SwinUNETR | 75.93 |

Statements in the titles, checked against these numbers:

- A: 7 of the 8 methods above nnU-Net (org.) are CNN U-Nets in nnU-Net (the other is U-Mamba Bot, 87.05); all four Transformers and all three Auto3DSeg rows are below nnU-Net (org.).
- B: the largest gain over nnU-Net (org.) on any dataset is +2.63 (nnU-Net ResEnc XL on KiTS: 88.67 − 86.04).
- C: the best mean at or below 12 GPU hours is 87.14 (ResEnc M, 12 h); the best mean at any cost is 88.16 (MedNeXt L k5, 233 h): +1.02.
