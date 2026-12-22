# Review log: ICAL architecture, three variants

Venue ICDAR (Springer LNCS, 4.8 in, text at least 6 pt, legible in black and white). Canvas 720 pt, scale 0.480.

| Round | Found | Fixed how | Still open |
| --- | --- | --- | --- |
| 1. Correct? | Losses drawn as italic L; paper uses calligraphic ℒ with italic subscripts (Eq. 11). **F** and **f**<sub>att</sub> drawn italic; paper sets them bold (Eq. 9–10). | Switched to ℒ, bold **F**, bold **f** with italic *att*. | ARM name and loss-name spelling differ inside the paper; listed in notation_table.md. |
| 1. Correct? | Every block, symbol and token row checked against Sec. 3.1–3.5, Eq. 7–11 and the Sec. 3.3 example. ICCM feeds the Fusion Module and predicts the implicit sequence (as in Fig. 2). | none needed | |
| 2. Readable? | First lint: A 11 findings (‹s› chips 17 pt wide for 21 pt of text, legend past the canvas), B 2 (output box text, legend overlap), C 9 (chips, E label across column frames). check_drawio crashed on the canvas overflow, so no preview. | Chips widened to 26 pt; token rows given their own column; legends moved onto their own lines; C's E label moved under the decoder. | |
| 2. Readable? | `<s>` showed as `&lt;s&gt;` in the preview. | Drawn as ‹s›; cause reported (check_drawio.py escapes text that is already escaped). | |
| 2. Readable? | A: "new" tag on the ICCM collided with the E label; ×3 under the decoder detached the arrow. | Tag moved left, ×3 moved above the decoder, arrow starts at the decoder. | |
| 2. Readable? | Greyscale: the accent and standard fills both turn mid-grey in A. | Kept: the "new" tags, thicker outlines and (in C) the framed column still mark the new parts. | |
| 3. What was asked? | Eye-catching, clean, easy to read; one message; strong focal point. | C picked: titled columns tell the story in three words, the whole "Correct" column is the focal point, the two aligned token rows show what the implicit characters are. | |

Final lint: A, B and C each `0 finding(s)`; smallest text 6.0 pt in print.

Not verified: no PDF (no LibreOffice); the previews come from check_drawio.py + Quick Look, and the .pptx and .drawio were not opened in PowerPoint or draw.io. Text widths in the lint are estimates. ℒ is not in Arial; renderers fall back to another font for that glyph. No codebase was read, so nothing was checked against the code.
