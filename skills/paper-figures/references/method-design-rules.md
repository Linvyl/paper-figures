# Design rules for method figures

Distilled from a survey of 100 well-regarded method figures and one long design session. Treat these as defaults with reasons, not laws.

## Layout
- Wide beats tall: the median aspect ratio of the surveyed figures was about 2.4 : 1, with most between 2.0 and 3.0. Stacked two-panel figures land near 1.4 : 1; go there when an advisor asks for a "squarer", fuller figure.
- One reading direction (left to right), one main spine of arrows. Side flows (auxiliary passes, training-only inputs) get a different line style and a three-line legend: solid, dashed, grey dashed.
- Panels: "(a) inputs" on top spanning the width, "(b) method" below. Frame both panels, put each caption inside its panel, centred. A frame turns leftover space into margin instead of emptiness.
- Fill whitespace by tightening, not decorating: move legends into gaps, put output labels under rather than beside their token.

## Colour
- The theme is the user's choice: ask, show the gallery, and follow their taste (SKILL.md section 1, `themes.md`). The points below hold inside whatever theme they pick.
- Every colour carries one meaning and keeps it everywhere. Reserve the theme's accent for the single thing the eye should land on (for example the returned answer).
- When the paper already has plots, a theme built from their colours makes figure and paper look like one piece: `themes.custom(None, categorical=[...], fills=[...])`.
- Frames need dark strokes to survive printing; pale strokes and pale fills vanish in grayscale. Very pale fills are the worst of both worlds: commit to a visible tint or stay white. Say so when a chosen theme has this cost.
- Do not add colour only to fill space. A user who asks for a vivid, full figure gets saturated fills on the blocks that carry meaning and tighter spacing, not decoration.

## Content
- Show real data flowing through: a real input image, real crops, tokens for answers. Highlight the crops that lead to the highlighted answer, not an arbitrary one.
- Expand lists that are the point (one token per view/candidate); stack or abbreviate lists that are not.
- No results or numbers in a method figure; those belong in tables and qualitative figures.
- Vector frozen/trained icons (snowflake, flame) are a recognised convention and worth adding. Decorative icons are not.
- Legends should look like the thing they explain (barcode-style strips for feature strips), and say what counts mean. Avoid legend swatches that resemble other elements.
- Prefer descriptive phrases over internal codes (R1/R2/R3) inside a figure.
- Keep detailed lists (all feature names, hyper-parameters) for the text; a figure can show families and counts.
