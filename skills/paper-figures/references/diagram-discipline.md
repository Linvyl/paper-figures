# Diagram discipline, and working with the diagram-design skill

General rules for any diagram in a paper, and how this skill combines with **diagram-design** (github.com/cathrynlavery/diagram-design, MIT licence, by Cathryn Lavery).

Several rules below are adapted, in this skill's own words, from diagram-design's instructions as read on 16 December 2026: the gate that asks about style before the first diagram, colour as named roles, the focal rule, the remove test, the complexity budget, the connector rules, stating the plan before drawing, and the list of machine-made tells. diagram-design itself is not bundled here: it is a separate, much larger skill with its own design system and tools. See `THIRD_PARTY.md`.

## 1. Which tool for which output

| Needed | Use |
| --- | --- |
| A figure for a paper: editable .pptx and .drawio, vector PDF, paper notation | This skill |
| A data chart from result files, for a paper | This skill (Matplotlib) |
| A diagram for a web page, blog post, README, slide or documentation, as a self-contained HTML file with inline SVG | diagram-design, if the user has it installed |
| A diagram type this skill has no example for (sequence, state machine, ER, swimlane, Sankey, Gantt, git graph, Venn, treemap, and others) | diagram-design if installed; otherwise build it here from primitives and say that it is hand-built |
| Animation or an interactive diagram | diagram-design if installed |

If the user asks for diagram-design by name and it is not installed, say so and offer the nearest result this skill can produce. Do not imitate its house style and present the result as its output.

**Carrying the user's look across.** The user's taste comes first in both tools. When a figure moves to diagram-design, pass the answers from `figure_profile.json` and map this skill's theme to its colour roles:

| This skill's theme | diagram-design role |
| --- | --- |
| page background (white unless the user chose otherwise) | `paper` |
| `soft_fill`, `block_fill` | `paper-2` (container background) |
| `ink` | `ink` |
| `muted` | `muted` |
| `frame`, `block_line` | `rule` |
| `accent`, `accent_fill` | `accent`, `accent-tint` |
| `fills[1]` (a second strong colour) | `link` |
| `font` | its sans family for names |

diagram-design has its own first-run question about style. Answer it with the user's saved profile; do not let its defaults replace the user's choices, and do not ask the user the same questions twice.

## 2. Colour as roles

Name what each colour is for before drawing, and use it only for that: page, container, ink, muted, rule, accent, and the theme's role fills (data, proposed module, standard module, output). A colour that means "proposed module" in one figure means it in all of them.

**Focal rule.** The accent goes on one or two elements per figure: the contribution. If four things seem to deserve it, the figure has not decided what it is about.

Published figures bear this out: of 1,773 medical-AI figures reviewed, those with two or three harmonious hues or greys plus one accent were kept 16-29% of the time; saturated many-hue figures 2%, rainbow ones never (`figure-library-findings.md`).

## 3. The remove test

A diagram is finished when nothing more can be taken away.

- Can a block go, and the reader still understands?
- Do two blocks always travel together? Then they are one block.
- Is a relationship obvious from the layout? Then its arrow can go.
- Does colour or shape already say what a label says? Then the label can go.
- Would a paragraph or a three-column table teach the same thing? Then do not draw.

## 4. Complexity budget

A working budget for one figure; above it, split into an overview and a detail figure.

| What | Budget |
| --- | --- |
| Labelled blocks in an overview | about 9; up to about 14 for a full architecture |
| Arrows | about 12; up to about 18 |
| Accent elements | 2 |
| Callouts or annotations | 2 |
| Lanes | 5 |
| Nesting levels | 3 |
| Series in one line chart | 5 or 6 |
| Bars in one panel | about 8 |

Scientific figures sometimes need more than a product diagram does; the user decides. The lint raises `[density]` above 14 blocks or 18 arrows.

## 5. Connector rules

1. **Right angles.** Connectors between blocks that are not aligned use right-angle elbows. A slanted line is used only when the slant carries meaning (a zoom guide, a geometric relation). Lint: `[diagonal]`.
2. **Label gap.** An arrow label sits beside its line with a visible gap, on a clear background, never on the stroke. Lint: `[cross]`.
3. **No overlaps.** Two routes do not share a stroke; parallel routes are offset by a clear gap.
4. **Separate attach points.** Several connectors on one edge of a block each get their own point, spread along the edge (`spread()`).
5. **No passing behind blocks.** A connector does not run behind a block that is not one of its ends. Reroute. Lint: `[hidden]`.
6. **Draw order.** Frames first, then arrows, then blocks, then labels.

## 6. Layout

- Put structure on a grid: block positions, sizes and gaps from a small set of values (`row`, `col`, `spread`).
- Equal things look equal: same role, same size and fill.
- Unequal things look unequal: do not draw every block as the same box; size and weight show hierarchy.
- One reading direction.
- The legend is a strip along the bottom or sits in free space; it does not float over the diagram.
- No vertical text on arrows.

## 7. Tells of a machine-made diagram

Avoid these unless the user asked for them:

- Dark background with glowing cyan and purple.
- A monospace font for everything; monospace is for code, commands and paths only.
- Identical boxes for every node.
- Shadows, gradients and heavy rounding on blocks.
- The accent colour on every "important" block.
- Three equal summary cards under the figure.
- A legend floating in the middle of the diagram.
- Arrow labels sitting on their lines.
- Icons and emoji standing in for labelled blocks.
- An automatic layout copied from a graph tool, with long crossing edges.

Taste overrides this list: if the user's references use shadows or rounded blocks and they say they like that, do it.

## 8. State the plan before drawing

Before rendering, say in a short message: the kind of figure and layout pattern, the theme, the print width, the blocks or panels, and what the budget forces out. Draw after the user agrees or redirects. When nobody can answer, proceed on what the user has stated and list the assumptions next to the result.
