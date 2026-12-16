# Branch: introduction and teaser figures (Figure 1)

For the figure on the first page: it tells a reader in a few seconds **what the paper does and why it is worth reading**. It is not the method figure. Pass the gate in `intake-ask-first.md` first.

## 1. Questions for this figure

1. In one sentence, what should a reader who sees only this figure remember?
2. Which kind of opening does the paper make: a new capability, a better result, a new task or dataset, a new finding?
3. Which single result does the paper lead with? Give the number, metric, dataset and comparison, and where it is in the paper.
4. Is there a striking real example (input and output) that can be shown? Is it typical or a best case?
5. Who is the reader: specialists of this subfield, or a broad audience?
6. One column beside the abstract, or full width at the top of the page?
7. How much of the method may show? (Default: one block.)
8. Does the venue or the user have a habit for Figure 1 (Nature-family papers open with what the system does and its capabilities; vision papers often open with a result or a comparison)?

## 2. Pick the teaser type

| The paper opens with... | Teaser | Layout |
| --- | --- | --- |
| A new capability | Input, the method as one block, the outputs it enables | Three columns; `example_teaser.py` |
| A better result | Ours against the strongest baseline on one real example, plus the headline number | Two image panels side by side and one number |
| A better trade-off | One scatter: quality against cost, prior work as points, ours highlighted, the frontier drawn | One chart; `branch-charts.md` |
| A new task or dataset | What one sample looks like, the scale, what makes it different | Example cards and two or three counts |
| A new finding | The one plot that shows the finding, with the reading written on it | One chart with a one-line annotation |
| A unified system | Many tasks around one model | Hub and spokes, or one model with a column of task outputs |
| A problem others missed | Existing behaviour against desired behaviour | Two rows with identical geometry; see `branch-motivation.md` |

When the user is unsure, sketch two types as rough plans in words and let them choose.

## 3. Rules

- **One message.** If the figure needs two sentences to summarise, cut it.
- **The method is one block**, named as in the paper. Internals belong to the method figure.
- **Real examples over icons.** A real input and a real output persuade; a pictogram does not. State whether the example is typical or selected.
- **At most one number**, with metric, dataset and comparison. It comes from the results tables, with its location recorded.
- **Readable alone**: a reader must understand it without the caption and before the introduction.
- **Same visual language as the rest of the paper**: the method block has the same colour here as in the method figure; the proposed method has the same colour as in the charts.
- **Less text than any other figure.** Around fifteen to twenty-five words in total.
- **Largest type of the paper's figures**: it is read first and often at thumbnail size. Check it at half width too.

## 4. Draw in this order

1. Write the one sentence. Put it at the top of the script as a comment; everything in the figure must serve it.
2. Place the three zones (what goes in, the method, what comes out) or the two panels being compared.
3. Put the real example in place (`add("img", ...)`), cropped to what matters.
4. Add the headline result, if any, as a short strip or a single annotation.
5. Add the fewest labels that make it readable. Remove every label a reader does not need.
6. Check it at thumbnail size: shrink the preview to about 300 px wide. Is the message still there?

## 5. Checks

- The sentence from step 1 can be read off the figure by someone who has not read the paper. Ask the user to try it on a colleague.
- Every claim in the figure is supported in the paper: the number is in a table; the example is in the results or the supplement.
- Nothing is implied that the paper does not show (a capability not evaluated, a comparison not run).
- Colours match the method figure and the charts.
- No internals leaked in.

## 6. Common failures

A shrunken method figure used as a teaser; three messages at once; a best-case example presented as typical; numbers without metric or dataset; decorative icons for "AI", "data" and "user"; text too small because the figure was designed at full width and placed in one column.

## 7. Deliver

The figure files, the script, the one sentence it is meant to convey, the source of every number and example, and a suggested caption of one or two sentences.
