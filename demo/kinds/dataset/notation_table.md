# Notation table: SSc study data (variant B)

Every label in the figure, with its source in the paper (arXiv:2509.23530v1). Page numbers are those printed in the arXiv PDF.

| Label in the figure | Meaning | Source |
| --- | --- | --- |
| Northwestern Scleroderma Registry, chest CT, 2001–2023 | where the scans come from, and when | Sec. 2.1 (p. 3); Sec. 3.1 (p. 6) |
| One registry patient (paper, Fig. 1, P3) | the patient P3 of Fig. 1 | Fig. 1 and caption (p. 4) |
| pre-existing ILD that rapidly worsened: fibrosis, honeycombing | the caption's description of P3 | Fig. 1 caption (p. 4): "pre-existing ILD that rapidly worsened … fibrotic remodeling and honeycombing" |
| baseline, year 1, year 2, year 3 | when the four P3 scans were taken | Fig. 1 caption (p. 4) |
| Registry CT scans, DICOM, 2001–2023 | scans stored as DICOM | Sec. 2.1 (p. 3) |
| Quality check | preprocessing for quality assurance (ITK-SNAP) | Sec. 2.1 (p. 3) |
| excluded: low resolution, too few slices (n not reported) | "Low-resolution scans and those with insufficient slice aggregation were excluded"; the paper gives no count | Sec. 2.1 (p. 3) |
| 2,125 CT scans analysed | the analysed set | Abstract (p. 1); Sec. 3.1 (p. 6); Sec. 3.3 (p. 8) |
| 1 mm isotropic, lung mask | resampled to 1 mm slice thickness; lungs segmented with LungMask R231 | Sec. 2.2 (p. 3) |
| Label per scan: death or lung transplant within the window after the scan | death and lung transplant treated as equivalent endpoints, at 1, 3 and 5 years of a CT scan | Sec. 2.1 (p. 3) |
| confirmed by expert physicians | | Abstract (p. 1) |
| 1 year 181 (8.5%), 3 years 326 (15.3%), 5 years 428 (20.1%) | scans from patients who died (or were transplanted) within the window | Sec. 3.3 (p. 8); counts also in the abstract |
| bar length | a bar spans all 2,125 scans; the red part is the count above | drawn from the counts above |
| Split by patient: no patient appears in both training and test | patient-level separation | Sec. 2.3 (p. 6) |
| deep learning: 5-fold GroupKFold, 80 / 10 / 10 % per fold | each fold holds out 20% of patients, split into validation (10%) and test (10%); every patient is in exactly one fold's holdout | Sec. 2.3 (p. 6) |
| radiomics: 64 / 16 / 20 % | patient-stratified train / validation / test split for the radiomics models | Sec. 2.3 (p. 6) |

## Ours, not the paper's

- The title "Study data", the band layout, the colours (Color Hunt palette eee2deea906cb313122b2a4c) and the arrow under the CT strip.
- The fold grid is a schematic: the paper says which share of patients each fold holds out, not which patient groups. Ten cells stand for ten equal patient groups.

## Not reported in the paper, so not drawn

- The number of patients (Fig. 3B shows a histogram of scans per patient but gives no total).
- The number of scans before the quality check and the number excluded.
- The numbers of scans in each split.

## Inconsistencies in the paper (not used in the figure, flagged for the record)

- The caption of Fig. 3 (p. 7) describes panel B as "survival times from the first ILD-confirmed CT scan to death", but panel B plots "CT Scan Frequency per Patient".
- Sec. 2.3 fine-tunes a "Swin Transformer"; Sec. 3.3 reports "Swin UNETR".
