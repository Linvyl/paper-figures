# Notation and sources

A figure is wrong when it disagrees with the paper, even if it looks right. This file says where each label comes from and what to do when the sources disagree.

## The notation table

Write this before drawing and deliver it with the figure.

| In the figure | Meaning | Style | Source | Checked against code | Confidence |
| --- | --- | --- | --- | --- | --- |
| `z_k` | observable vector at sample k | italic, subscript k | Sec. 3.2, Eq. (4) | `model.py:88` | paper and code agree |
| `0-360 deg` | range of the phase angle | upright | Fig. 2 axis | not in code | paper |
| `d = 256` | latent width | italic d | not in paper | `configs/base.yaml:12` | code only: told the user |
| `encoder` | first stage | upright | user's description, confirmed 17 Dec | no code | user description |

- One row for every symbol, module name, unit, dimension and number shown.
- "Style" records italic, bold or upright and the indices, because `x_k`, bold `x` and `x_i` are three different things to a reader.
- A row with no source does not go into the figure.
- "Confidence" says how far the row can be trusted, from what the user could share: paper and code agree; paper; code only; the user's description (rewrite it as a list of blocks and symbols and get it confirmed before drawing); or assumption, no source. An assumption is drawn only as schematic or left blank, and listed at the top of the result.

## Rules

1. The figure uses the paper's notation exactly: same letters, indices, style, module names and units.
2. One symbol has one meaning in the figure, and the same meaning as in the paper. If the paper itself reuses a symbol, tell the user; do not carry the clash into the figure.
3. A quantity is written in one unit everywhere. If one figure shows an angle in degrees and another shows it in seconds, that is a finding to report.
4. Numbers in the figure (sizes, counts, time steps, thresholds) match the text. If two figures or two sections imply different values, report it.
5. The figure and the text describe the same thing: same starting point, same order of steps, same inputs and outputs.
6. New names or symbols introduced only for the figure are proposed to the user for the paper text, never slipped in.

## When the sources disagree

- **Paper against itself, or paper against the user's method description:** stop, list each conflict with its location (page, section, equation, figure), and ask which is right. Offer your reading, labelled as a guess.
- **Paper against code:** report both, with locations. The code shows what was run; the paper shows what is claimed. The user decides which one the figure follows and whether the paper needs a fix.

## When to ask for the codebase

Ask when the user is unsure, or when the paper does not settle something the figure must show:

- number and order of layers or modules, and what connects to what
- tensor shapes and dimensions
- hyperparameters shown in the figure (window size, stride, number of tokens, time step)
- loss terms and where each is applied
- which parts are frozen and which are trained
- preprocessing steps and their order

Ask for the repository, or at least the config files, the model definition and the training script.

### Reading order in a repository

1. README and the config files (`*.yaml`, `*.json`, argparse defaults): names and values of hyperparameters.
2. The model definition: module names, their order in `forward`, shapes.
3. The training script: losses, optimiser groups, what has `requires_grad = False`.
4. The evaluation script and result files: what was measured, in which units.
5. The data pipeline: preprocessing shown in the figure.

Record file and line for each value in the notation table. Read the code; do not run training. If the default in the code differs from the value in a config used for the paper's runs, the config for the reported run wins, and both are noted.

## When nothing settles it

No paper statement, no code, no answer from the user: leave the detail out, or draw that part as schematic and say so in the caption. Never fill a gap with a plausible number.

## Final check in three directions

Before delivery, go through the notation table once in each direction:

- figure to paper: every label in the figure is in the table and in the paper
- paper to figure: every step the method section names appears, or its absence is deliberate
- figure to code: every value taken from code still matches the file and line recorded
