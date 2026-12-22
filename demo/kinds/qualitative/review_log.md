# Review log: GeoDiff qualitative figure (ICCV, 6.875 in)

## Round 1: correct?
- Row labels of Figs. 13–14 checked by text position on the page (Input, GT, Ours, UniDepth / Input, Ours, ZoeDepth, MiDas); "Ours" in Fig. 13 and Fig. 14 are pixel-identical (mean difference 0.0), so both figures show the same run.
- Numbers checked against Table 1, Booster columns: MiDas 0.18 (GT-aligned), ZoeDepth 7.37, UniDepth 4.55, Ours† 0.11. Method order follows Table 1, proposed last.
- Names as in the paper, including "MiDas". No colour bar: the paper gives no scale for its maps, so the footer says so instead of inventing one.
- First wording described the blue patch as "far behind the glass"; the colour direction is not stated in the paper, so it now says "break the door into a separate region", which the images show.
- The main-paper Figs. 1 and 4 carry the authors' arrows inside the image tiles; we used the clean supplementary images instead.

## Round 2: readable and clean?
- Lint at ICCV limits, all three variants: 0 findings (smallest text 12 units = 6.6 pt at 6.875 in).
- Previews checked by eye. Greyscale: the break in the door still shows as a light patch in MiDas and ZoeDepth, so the message survives without colour. The dashed mark is drawn white under dark, so it shows on the dark photo and on the light maps.
- Previews first quantized without dithering showed banding on the wooden panel; switched to dithering.
- Variant B: added the UniDepth note to the footer (smooth door, but AbsRel 4.55) so the reader does not take "smooth" as "correct".

## Round 3: what was asked?
- Eye-catching at thumbnail size: B's zoom row makes the difference visible as two blue blocks among orange ones; one headline sentence; one framed column.
- Clean: one mark type, one accent colour, no arrows.
- Real content only, credited, CC BY 4.0.
