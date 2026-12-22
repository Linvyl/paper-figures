# Walkthrough: one method figure, step by step

A full session with the skill on a real paper: the method figure of **CF-Seg** (MICCAI 2025), rebuilt for MICCAI from the paper and the authors' own Fig. 2. We play the authors: the request, the answers and the picks on the screens are ours. Every other number and output on the screens comes from a real run: `palette_from_image.py` on the reference, `style_library.py venue --venue miccai --category method`, the lint of draft 1 and of the final build, and the notation table.

| Folder or file | What it is |
| --- | --- |
| `input/reference_fig2.jpg` | the authors' Fig. 2, as published (the "before") |
| `images/` | the X-rays used in the figure, cropped from the paper's Fig. 1 and Fig. 2 (only the parts visible in the published figures) |
| `cfseg_method.py` | the figure script: layout A, the authors' colours |
| `build/` | the delivery: `figure.pptx`, `figure.drawio`, previews, `figure_lint.txt`, `notation_table.md`, `review_log.md`, `image_sources.md` |
| `make_walkthrough.py`, `steps/` | the step screens of the README, rendered from HTML with headless Chrome |

Rebuild:

```bash
cd demo/walkthrough
python ../../skills/paper-figures/scripts/build.py cfseg_method.py build --width-in 4.8 --venue miccai
python make_walkthrough.py        # needs Google Chrome
```

## Credit and licence

The paper, its Fig. 2 and the X-ray images are from:

> Raghav Mehta, Fabio De Sousa Ribeiro, Tian Xia, Mélanie Roschewitz, Ainkaran Santhirasekaram, Dominic C. Marshall, Ben Glocker. **CF-Seg: Counterfactuals meet Segmentation.** MICCAI 2025. [arXiv:2506.16213](https://arxiv.org/abs/2506.16213), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Fig. 2 is shown unchanged. The rebuilt figure is an adaptation: the layout and the drawing are new, the labels and images come from the paper, and the images were cropped. The chest X-rays come from the public datasets the paper uses (MIMIC-CXR and PadChest) and are shown as published in the CC BY article; anyone reusing them outside this demo should also check the dataset's own terms. This demo is not affiliated with or endorsed by the authors.
