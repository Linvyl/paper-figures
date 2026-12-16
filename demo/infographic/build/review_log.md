# Review log

Build: `build.py infographic.py build --width-in 7.2 --venue nature`

## Round 1: correct?
- Checked every number against labels.csv and stats.json (notation_table.md). Totals add up: 1,773 = sum of the years; 185 + 43 = 228; 1,270 + 503 = 1,773.
- Fixed: card e-d said "~20 questions". The roadmap gives 13 for the old gate (about 20 was the estimate for all the planned steps). Now "13 questions up front".

## Round 2: readable and clean?
- First build had 1 lint finding: overflow in card a. Shortened it to "419 papers · 2022–2026".
- Preview: empty space under every column and the check/fix arrows floating in panel d. Panels shortened by 36 pt, band raised, canvas 596 → 556 pt; the arrows now span the gap.
- Takeaways shortened to one line each.
- Final lint: 0 findings; smallest text 5.7 pt, largest ≤ 7 pt (Nature).
- Greyscale: series still tell apart by lightness; the focus cards (b, d) stay visible.

## Round 3: what the user asked
1. English: yes.
2. An infographic of the skill's own making: collect, review, classify, teach, refine.
3. Vivid: chevrons, four charts, two highlighted cards, palette B.
4. Statistical charts inside the one figure: four (years, tiers, colours, chart features).
5. Nature rules: 7.2 in (183 mm), Arial, 5.7–7 pt, lower-case bold tags.

## Not verified
- No PDF or SVG: LibreOffice is not installed. The preview is the .drawio drawn by check_drawio.py and rasterised by qlmanage, not draw.io or PowerPoint.
- Text widths in the lint are estimates from the Arial metrics.
- The charts are 600 dpi PNGs inside the .pptx/.drawio; vector PDFs are in `charts/`.
