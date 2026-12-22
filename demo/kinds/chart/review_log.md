# Review log: results chart (nnU-Net Revisited)

## Round 1: correct?
- Transcribed Table 1 (page 7) into `table1_dsc.csv`; a script matched every row's 8 numbers, in order, to the PDF text of page 7: 0 mismatches.
- Family per row from the Arch. and nnU columns (No-Mamba Base is CNN; A3DS SwinUNETR is TF outside nnU-Net, shown as Auto3DSeg).
- Title claims recomputed (see notation_table.md). Variant C's first title said "at most 1.1 DSC points" from rounded values; the exact gap is 1.02, so it now says "about 1 DSC point at most". Variant B's first title ("Few methods beat the original nnU-Net") was wrong: 9 of 18 beat it on LiTS. It now says "No method beats the original nnU-Net by more than 2.63 DSC points", which the data supports.

## Round 2: readable and clean?
- First build: all three came out in a serif font. `themes.apply_to_charts` takes the font of the theme, and a theme built from `palettes.theme_roles` has no font, so the default theme's Times replaced the venue's sans-serif. Fixed in this script by passing `font="Arial"` (MICCAI: Helvetica or Arial). Helvetica on this Mac lacks the arrow glyphs, hence Arial.
- Lint (text 6-8 pt at 4.8 in, overlaps, text outside the canvas): A had the title on top of the key; B had best-method labels outside the canvas and on "better"; C had overlapping point labels. All fixed; all three now report 0 findings.
- Looked at every preview and greyscale image: markers (circle, diamond, triangle, square) separate the families when colour is lost; text is dark enough in grey.
- B: off-scale Auto3DSeg points (down to −33.2 on KiTS) are drawn as arrows at −6 with a count and the lowest value under the dataset name, not dropped silently.

## Round 3: what was asked (eye-catching, clean, easy to read)
- A: one message, readable at thumbnail size, every value labelled directly, two bold rows (best and reference), no legend box. Picked.
- B: the most information (per dataset, best named), but 18 points per row need a closer look.
- C: the most surprising message (cost), but the point cloud needs labels and a key to read.
