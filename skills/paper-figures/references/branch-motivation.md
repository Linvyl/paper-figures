# Branch: motivation figures

For the figure that shows **what is wrong with the current way, and that the proposed idea addresses it**. It sits in the introduction or at the start of the method section. Pass the gate in `intake-ask-first.md` first.

## 1. Questions for this figure

1. What is the problem, in the paper's words?
2. What is the evidence for it: a failure example, a measurement, an analysis? Where is it in the paper or the results?
3. Is the problem about quality, cost, data, robustness, or a mismatch between how models are trained and how they are used?
4. What is the one idea that addresses it?
5. Does the paper show that the idea removes the problem, or only that results improve? (The figure may claim only what is shown.)
6. Is the comparison with one named prior method, a family of methods, or common practice?
7. Would a real example or a measured plot make the point better than a schematic?

If there is no evidence for the problem, say so before drawing. A motivation figure without evidence is an assertion; suggest the measurement or example that would support it.

## 2. Pick the type

| The argument is... | Figure | Layout |
| --- | --- | --- |
| Existing pipeline fails at one step | Existing against proposed, same geometry, the failing step marked | Two rows; `example_motivation.py` |
| Existing output is visibly wrong | Real example: input, existing output with the error marked, ours | Three image panels |
| A quantity behaves badly (drops, saturates, grows) | The measured plot with the bad region marked and named | One chart with one annotation |
| A hidden assumption does not hold | The assumption against what the data show | Two small panels: assumed, observed |
| Two goals conflict | A trade-off plot with prior work on a curve and the target region marked | One scatter |
| A gap between training and use | What the model sees in training against what it meets at test time | Two rows, the differing element marked |
| Existing methods waste something | A bar or strip showing where the cost goes | One chart; proportions from real profiling |

## 3. Rules

- **Same geometry on both sides.** In a before-and-after figure, every block that does not change stays in the same place with the same size and colour. The eye then finds the one thing that changed.
- **Mark the problem where it happens**, with the accent colour, and name it in words next to the mark.
- **Mark the same spot in the proposed version**, in the method's colour.
- **Be fair to prior work.** Draw the existing approach as its authors would recognise it. Name the method or family it stands for. Do not draw a weaker version than the one the experiments compare against.
- **Evidence is real.** A failure example comes from actual model output; a curve comes from measured values. A schematic that stands in for evidence is labelled "schematic" in the figure or the caption.
- **Claim only what is shown.** If the paper shows better results but not that the named failure disappears, the figure says "improves", not "solves".
- **One problem per figure.**

## 4. Draw in this order

1. Write two sentences: the problem, and the idea. Everything in the figure serves one of them.
2. Draw the existing approach first, complete, on the grid.
3. Copy it for the proposed approach (`shift` or the same `row()` call with a new y), then change only what the method changes.
4. Add the problem mark and its name; add the matching mark in the proposed row.
5. Add the evidence: the real example or the measured inset, with its source recorded.
6. Tags a and b (in the user's style) and titles "Existing" and "Proposed" in the paper's terms.

## 5. Checks

- A reader can say what the problem is after looking at panel a alone.
- The difference between a and b is found within a second or two.
- Every failure shown is documented in the paper or its results; every number has a source.
- The existing approach is named and fairly drawn.
- Wording matches the strength of the evidence.
- Colours agree with the method figure: the proposed block has the same colour in both.

## 6. Common failures

A strawman baseline; changing the layout between a and b so the difference is lost; several problems at once; invented failure examples; a red cross on prior work with no explanation; a motivation that the experiments never return to.

## 7. Deliver

The figure files, the script, the two sentences, the source of each piece of evidence, and a note on anything the figure claims that the user should make sure the paper supports.
