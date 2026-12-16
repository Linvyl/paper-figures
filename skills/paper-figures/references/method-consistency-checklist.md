# Figure vs. paper checklist

Run through this before calling a figure done, and report the results.

1. Every symbol in the figure appears in the paper with the same meaning and the same indices (for example N inputs vs. N + 1 tokens).
2. Each function call shows all its arguments as the paper writes them (prompt, query, view).
3. Dimensions add up and match the text (for example 64 + 64 = 128 channels).
4. Aggregations say over what they aggregate (mean/max over which set; which view a likelihood uses).
5. The training-only parts are visibly separate and the objective and labels are named.
6. Frozen vs. trained components match the paper.
7. Preprocessing shown in the figure matches the text (downscaling, window size, stride, grid formula).
8. Highlighted elements are consistent with each other (highlighted inputs lead to the highlighted output).
9. Anything illustrative is flagged; the caption should say "schematic" and explain icons and highlights.
10. Groupings or names introduced only in the figure are either added to the text or removed.
11. Caption and body text no longer refer to an older version of the figure.
12. Every image has a row in `image_sources.md` with source, licence and status; placeholders are marked on the image (`image-sourcing.md`).
13. A notation table exists, and every label in the figure has a row with a source (paper location or code file and line).
14. A quantity has one unit and one name across all figures of the paper.
15. Values taken from the codebase still match the file and line recorded; differences between paper and code were reported to the user.
16. The theme is the one the user chose, and colours mean the same thing as in the paper's other figures.
17. `figure_lint.txt` was read at the venue's limits (`--venue`), and the smallest text size at the print width is stated.
19. `review_log.md` records the review rounds (`self-review.md`) and what was not verified.
18. Medical or clinical paper: the extra checks in `medical-figures.md` were done (counts add up, patient-level split, reference standard shown, no identifiers in images, uniform colour maps).
