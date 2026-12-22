# Review log: SSc study data

## Round 1, correct?
- Every count and label checked against the PDF text (notation_table.md): 2,125; 181 / 326 / 428 and 8.5 / 15.3 / 20.1 %; 64 / 16 / 20 %; 80 / 10 / 10 %; 2001–2023; LungMask R231; 1 mm.
- No derived numbers: the number of negatives per horizon, patients and exclusions are not printed. The exclusion box says "n not reported".
- Fold grid labelled as GroupKFold and described as schematic in the README and the notation table.
- P3 images verified to be in time order (baseline, 1, 2, 3) from their x positions in the PDF.

## Round 2, readable and clean?
- First build: variant A had 1 lint finding (the deep-learning note overlapped "fold 5"); fixed by moving the note above the grid.
- By eye: in A and B the legend of the label panel sat on the 5-year bar, which the lint does not check (it compares labels with labels); the panel was made taller and the legend moved below the bars.
- After the fixes: A, B and C have 0 findings at 4.8 in (MICCAI); smallest text 13 pt on the canvas = 6.2 pt in print.
- Greyscale (best/figure_gray.png): death bars dark against light rest; train / val. / test light, mid, dark; "year 3" is bold as well as red, so it still reads in black and white.

## Round 3, what was asked?
- Eye-catching: the real CT strip opens the figure; one dark focal box (2,125 scans analysed); one accent colour, used only for the deaths and year 3.
- Easy to read: four bands read top to bottom, one idea each: a patient, the data flow, the labels, the split.
- Pick: B. A is a correct CONSORT-style spine but leaves the top right empty and pushes the CT strip into a corner. C is the calmest, but drops the exclusions, the radiomics split and "confirmed by physicians", and its bar chart hides the denominator of 2,125.
