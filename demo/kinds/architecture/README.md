# Architecture figure: ICAL (ICDAR 2024)

![ICAL architecture, the picked variant](best/figure_preview.png)

A new model-architecture figure for **ICAL**, a handwritten-math recogniser, built with the paper-figures skill from the paper alone. One message: a standard encoder–decoder reads the expression, and ICAL's two new modules **correct** it by also predicting the implicit characters `^ _ { }` and fusing them back in.

**Picked: C, three titled columns** (Encode · Decode · Correct). Compared with the other two ([compare.png](compare.png)):

- the column titles tell the story in three words, before any box is read;
- the whole contribution sits in one framed, coloured column, so the eye lands there first; everything else is quiet;
- the two token rows are aligned chip for chip, so the reader sees at once that the ICCM keeps only `_ { }` and blanks the rest;
- titled columns were kept about three times as often as a plain row of boxes in the skill's style library.

A (one panel, left to right) is the cleanest but its message is in the subtitle, not the layout. B (overview + token map) explains the ICCM's target best but takes two panels for one idea.

| Variant | Layout | Palette (Color Hunt) | Lint at 4.8 in, ICDAR |
| --- | --- | --- | --- |
| A | one panel, left to right | `15133C 73777B EC994B F1EEE9` | 0 findings |
| B | (a) overview, (b) token map | `364F6B 3FC1C9 F5F5F5 FC5185` | 0 findings |
| **C** | three titled columns | `2B3467 BAD7E9 FCFFE7 EB455F` | 0 findings |

Files: [best/](best/) (`figure.pptx`, `figure.drawio`, preview, greyscale, lint), [variants/](variants/), [notation_table.md](notation_table.md), [image_sources.md](image_sources.md), [review_log.md](review_log.md).

Rebuild:

```bash
S=../../../skills/paper-figures/scripts
for v in A B C; do python3 $S/build.py ical_architecture.py /tmp/ical/out_$v --width-in 4.8 --venue icdar $v; done
python3 make_compare.py /tmp/ical
```

(`build.py` exits 1 without LibreOffice after writing the .pptx, .drawio, lint and preview; that is expected.)

## What is real and what is ours

- **From the paper:** every module name, symbol, equation, layer count and loss; the `B _ { m + 1 }` example and its implicit sequence (Sec. 3.3); the handwritten input image (cropped from the authors' Fig. 2).
- **Ours:** the layout, the colours (Color Hunt palettes), the token chips and the wording of the column titles. This is not the authors' figure and does not trace it.
- `‹s›` stands for the paper's `<s>` (the `<space>` token).

## Not verified

No PDF was made (no LibreOffice on the build machine); the .pptx and .drawio were not opened in PowerPoint or draw.io; lint text widths are estimates; no code was read. The paper names ARM two ways and spells the loss names two ways; see [notation_table.md](notation_table.md).

## Credit

Jianhua Zhu, Liangcai Gao, Wenqi Zhao. "ICAL: Implicit Character-Aided Learning for Enhanced Handwritten Mathematical Expression Recognition." ICDAR 2024. [arXiv:2405.09032](https://arxiv.org/abs/2405.09032). Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The input image is cropped from the paper's Fig. 2; the figure itself is new. This demo is not affiliated with or endorsed by the authors.

Palettes: [Color Hunt](https://colorhunt.co) (Gal Shir and its users); not affiliated.
