# Review log

Session: /paper-figures, method figure. Round 1 answers: remake the method figure; show options; Nature 7.2 in; emphasise "ask first". Round 2: layout 2 (overview with a zoomed inset of the gate), palette A (navy, coral, sand). Plan approved.

Build: `build.py method_figure.py build --width-in 7.2 --venue nature`

## Round 1: correct?
- Every label checked against SKILL.md, venues.json and labels.csv (notation_table.md).
- Fixed: review "3 rounds" → "2–3 rounds" (SKILL.md says two or three).
- Fixed: style cards are offered in round 1 (question 3), not only round 2. The library box now says "style cards, ranked options".

## Round 2: readable and clean?
- Fixed: question cards were left-aligned with padding that the preview renderer ignores, so the text touched the left edge. They are now centred.
- Greyscale: gate coral (lightness about 149), sand (about 208) and navy read as three distinct greys; the chosen option thumbnail stays visible.
- Lint: text 5.4–7 pt, within Nature. One finding left open: density 15 labelled blocks against about 14 advised. The plan kept the inset whole rather than cutting its content.

## Round 3: what the user asked
1. A method figure to compare with the infographic: blocks and labelled arrows, no charts. Yes.
2. Emphasis on asking first: step a is the only coloured step and is zoomed into the largest region. Yes.
3. Nature, 7.2 in: yes. 4. English: yes. 5. Palette A: yes. 6. Lint clean: one advisory density finding, reported above.

## Not verified
- No PDF or SVG (no LibreOffice on this machine); the preview is the .drawio drawn by check_drawio.py and Quick Look.
- Text widths in the lint are measured with the Arial file found on this Mac.
