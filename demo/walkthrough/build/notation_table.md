# Notation table: CF-Seg method figure

Every label in the figure, with its source in the paper: Mehta et al., "CF-Seg: Counterfactuals meet Segmentation", MICCAI 2025, arXiv:2506.16213v1 (CC BY 4.0). No symbol or name was added.

| Label in the figure | Meaning | Source |
| --- | --- | --- |
| CF-Seg | the proposed framework | title; Sec. 3.2 |
| segment a pseudo-healthy counterfactual instead of the diseased image | the idea of the method, in the paper's words | Fig. 2 caption: "Instead of directly segmenting the diseased image, we first obtain a pseudo-healthy CF" |
| Observation, pleural effusion | the input chest X-ray, a subject with pleural effusion | Fig. 2 labels; Sec. 4.2 (the study focuses on pleural effusion) |
| DSCM | deep structural causal model that generates the counterfactual (HVAE-based mechanism of [5]) | Sec. 3.1; Fig. 2 |
| 1 Abduction, 2 Action, 3 Prediction | the three steps of counterfactual inference | Sec. 3.1, (i)–(iii) |
| *do*(Healthy) | the intervention on the disease attribute | Fig. 2 label; Sec. 3.1 *do*(X<sub>i</sub> := x); Sec. 3.2 "intervening on the disease attribute" |
| Counterfactual | the pseudo-healthy counterfactual image | Fig. 2 label; Sec. 3.2 |
| U-Net | the segmentation network | Sec. 3.2; Sec. 4.2 |
| trained as usual; no changes needed | the U-Net is a standard U-Net trained on CheXMask masks; CF-Seg needs no change to it | Sec. 4.2 "we follow the standard U-Net architecture ... utilize the segmentation masks provided by CheXMask"; Sec. 3.2 "No changes are required for the employed segmentation model" |
| Segmentation; R right lung (red), L left lung (green) | lung masks and their colours | Fig. 1 caption "(red - right lung, green - left lung)"; Fig. 2 "Lung Segmentation" |
| Why it helps: subject with pleural effusion (paper, Fig. 1) | the evidence strip shows panels (c)–(e) of Fig. 1 | Fig. 1 |
| Expert, U-Net, CF-Seg | expert segmentation; U-Net on the observation; U-Net on the counterfactual (CF-Seg) | Fig. 1 (c), (d), (e) and caption |
| on the counterfactual, the same U-Net comes closer to the expert | the claim of Fig. 1 | Fig. 1 caption: "(e) automatic segmentation becomes more similar to (c) expert segmentation" |
