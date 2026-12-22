# Review log: SDT motivation figure

## Round 1: correct?
- Every label checked against the notation table and the paper text (Sec. 1, 2.1, 2.2, 3.1, Table 1).
- Hausdorff values copied from Table 1 and re-read: DCAN 45.42 / 160.35, DT 41.84 / 90.86, SDT 32.29 / 82.40. Fixed a display bug that printed 82.4 instead of 82.40 (numbers now kept as strings).
- The figure says "illustration, not model output" and "the gap is a schematic error": the maps come from the definitions on a synthetic shape, not from a trained model. The real evidence is Table 1.
- Fixed the segmentation step: OpenCV's watershed floods by colour difference, not by the energy, and gave square artefacts; replaced with a priority flood on the reversed energy. Results now: boundary map 1 instance (merge), DT 3 seeds / 3 instances (A split), SDT 2 / 2.
- "DCAN for boundary maps": the paper names U-Net and DCAN as boundary-map methods (Sec. 1.1); DCAN is the boundary-map method in Table 1.

## Round 2: readable and clean?
- Lint at MICCAI, 4.8 in: A 0, B 0, C 0 findings; smallest text 13 pt on the canvas = 6.2 pt in print.
- Fixed on the way: variant A ran past the canvas (columns narrowed); "E > θ" showed as "&gt;" in the preview (reworded "E above θ"); a formula collided with a caption (shortened); B's labels crossed the DT curve (moved under the dip, ring removed); C's footnote ran past the edge (shortened).
- Maps cropped tighter and saved with a transparent background, so they sit on the tinted SDT column without a white box.
- Greyscale: in C the orange A and purple B were the same grey; B darkened to #6F6D9E and every instance is also named on the map (A, B, A + B), so the merge and the split read without colour.

## Round 3: what was asked?
- Eye-catching at thumbnail size, one clear message, easy to read: C chosen. Three equal columns with the same geometry, one verdict each in the failure colour, the SDT column tinted as the focal point, and the paper's own number under each.
- B (energy profile) explains the mechanism best but has an empty corner and two levels of detail; A follows the classic two-row motivation layout but its maps are small at 4.8 in.
