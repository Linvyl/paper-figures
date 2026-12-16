# Self-review: three rounds before the user sees a figure

The first build never goes to the user. Each round looks at the figure with a different question, fixes what it finds, rebuilds, and only then moves on. `build.py` starts `review_log.md` in the output folder; fill one row per finding.

| Round | Question | What to check | Tools |
| --- | --- | --- | --- |
| **1. Correct?** | Does the figure say anything wrong? | Every label, symbol, number and unit against the notation table; order of blocks against the paper and the code; trained and frozen parts; counts that add up; arrow directions; no orphan labels | notation table, `method-consistency-checklist.md` or `chart-quality-checks.md`, the paper |
| **2. Readable and clean?** | Can a reader read it at print size? | Lint clean at the venue's limits (`--venue`); preview at the print width and the greyscale image; colours by role, no scattered colours; alignment, white space, density; the remove test; the venue's rules (`venue-specs.md`); the common failures in the style library (below) | `figure_lint.txt`, `figure_preview.png`, `figure_gray.png`, `venue-specs.md` |
| **3. What the user asked?** | Does it meet every criterion the user gave? | Each numbered line of the criteria list from the plan and `figure_profile.json`: theme, layout, font, text size, dislikes, image choice, the one message | criteria list, profile |

## Rules

- **At least two rounds, at most three.** Round 3 may be merged into round 2 for a simple figure; a figure for submission gets all three.
- **Round 1 findings are all fixed** before round 2. Never trade correctness for looks.
- A fix in a later round can break an earlier one (a layout change shifts labels). After the last fix, run the lint again and repeat a quick round 1.
- For an important figure, round 1 is done by **another agent that has not seen the build**, given only the figure, the notation table and the paper, so the figure is not graded by its author.
- If problems remain after three rounds (the paper contradicts itself, a user criterion conflicts with the venue, information is missing), **do not hide them**: deliver the figure with the list of open problems and a specific question for each.
- Unattended runs still do all rounds, and list which choices were defaults.

## What round 2 looks for: failures measured in the style library

The reviewers of 1,773 published figures dropped most for these reasons (`assets/library/stats.json`): nothing to learn 965, overloaded 458, crude 409, clashing colours 317, monotonous 223, low resolution 145. Round 2 checks the four a build can cause:

- **Overloaded**: more blocks, panels or text than the message needs; text at the venue minimum everywhere; a wall of tiny panels.
- **Crude**: default shapes, uneven spacing, misaligned boxes, mixed fonts, default Matplotlib look next to polished diagrams.
- **Clashing colours**: many saturated hues with no role; rainbow colour maps. In the library, `multi.rainbow` figures were never kept and `multi.bold` almost never (3%).
- **Monotonous**: identical boxes or panels with no hierarchy; nothing tells the eye where to land.

## What goes back to the user

With the figure, a short table: what each round found, what was fixed, what could not be checked.

| Round | Found | Fixed | Still open |
| --- | --- | --- | --- |
| 1 | "N + 1 tokens" in the figure, "N tokens" in Eq. 3 | asked the user; figure now follows Eq. 3 | |
| 2 | 3 labels at 4.6 pt in print | enlarged to 6 pt | |
| 3 | user asked for no icons; one snowflake icon remained | replaced by dashed outline + legend | |
