# Notation table: GeoDiff qualitative figure

Every name and number in the figure, with its source in the paper (Pham, Le, Xie, Mandt, "GeoDiff: Geometry-Guided Diffusion for Metric Depth Estimation", ICCV 2025, arXiv:2510.18291v1).

| In the figure | Meaning | Source |
| --- | --- | --- |
| GeoDiff (ours) | the proposed method; the paper labels it "Ours" in figures | title; Figs. 13–14 row label "Ours" |
| GT | ground-truth depth of the Booster scene | Fig. 13 row label "GT" |
| MiDas | baseline, spelled as in the paper (not "MiDaS") | Table 1; Fig. 14 row label |
| ZoeDepth, UniDepth | metric-depth baselines | Table 1; Figs. 13–14 |
| Booster | benchmark of specular and transparent objects | Sec. 5 (Experiments), "Dataset"; Figs. 13–14 captions |
| AbsRel | mean absolute relative error, lower is better | Sec. 5 (Experiments), "Evaluation metrics"; Table 1 |
| AbsRel 0.18, GT-aligned | MiDas on Booster, affine-invariant, aligned with GT | Table 1, MiDas row, GT-Aligned ✓ |
| AbsRel 7.37 | ZoeDepth on Booster, no alignment | Table 1 |
| AbsRel 4.55 | UniDepth on Booster, no alignment | Table 1 |
| AbsRel 0.11 | GeoDiff metric depth on Booster, no alignment ("Ours†") | Table 1, Ours† row |
| dashed box | the glass oven door; same region (x 0.30–0.76, y 0.33–0.96 of the image) in every panel and in the zoom row | drawn by us |

Not used: the aligned "Ours" result (AbsRel 0.04), because the comparison uses each method's own setting from Table 1 and the paper reports GeoDiff's metric result as its main one.
