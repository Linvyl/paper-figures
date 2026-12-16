# Branch: qualitative figures

For figures that show **real inputs and real outputs**: comparisons between methods, predictions against the reference, attention or attribution maps, generated samples, question-and-answer examples, failure cases. Pass the gate in `intake-ask-first.md` first.

## 1. Questions for this figure

1. What should the reader see: that ours is better, where it is better, how it behaves, or where it fails?
2. Which methods are compared, and in which order do they appear in the tables?
3. How were the examples chosen: at random, by a rule (best, median, worst by a metric), or by hand? The caption must say.
4. How many cases, and is a failure case of the proposed method included?
5. Where are the files: inputs, references and each method's outputs, at source resolution?
6. What must be marked on the images: boxes, masks, zoom regions, error regions?
7. For medical or personal data: are the images de-identified, and is their use permitted?
8. Does text go with each image (a question, an answer, a score)?
9. One column or two; how many columns of images must fit?

The skill does not select examples by itself to make a method look good. If the user asks for a selection, apply a stated rule and report it.

## 2. Pick the type

| Showing... | Layout | Notes |
| --- | --- | --- |
| Methods compared on the same cases | Grid: rows are cases, columns are input, reference, baselines, proposed last | `example_qualitative.py` |
| Prediction against reference on one image | Overlay with two line styles or colours, a score tag in a corner | One row per modality or class |
| Detail that decides the comparison | Each image with a marked region and a magnified inset of that region | Same region and magnification in every column |
| Attention, saliency, attribution | Original beside the map, or a blended overlay, with a colour bar | Perceptually uniform or single-hue map |
| Behaviour over time (video) | A strip of frames with timestamps; selected frames outlined | Even sampling unless stated |
| Text outputs (VQA, captions, reports) | One card per case: image, question, then one answer per method in a fixed order | The decisive words in one highlight colour |
| Generated samples | A grid of samples, stated as random or curated | Same seed or prompt across methods when compared |
| Failure analysis | A small grid grouped by failure type, each named | Failures of the proposed method |

## 3. Rules

**Fair comparison**

- Same case, same crop, same size, same scale, same colour mapping for every method in a row.
- Methods in the same order as in the tables; the proposed method last (or first), marked once by a frame or a bold header, not by a louder colour on its images.
- Include at least one failure of the proposed method when space allows.
- Say how the cases were chosen.

**Images**

- Place at source resolution; never upscale. Fix the aspect ratio; crop, do not stretch.
- No enhancement applied to one method and not another. Any global adjustment (contrast, window) is stated.
- Thin, even gaps between images; no borders unless images are light on a white page.
- Greyscale stays greyscale for scans; overlays are semi-transparent with a legend.

**Marks**

- One meaning per mark: one colour for the reference, one for the prediction, one for "look here".
- A zoom inset shows the same region in every column, with the region outlined on the full image.
- Arrows or boxes pointing at errors are few, and the caption says what they point at.
- Colour bars carry units or a range.

**Text with images**

- Column headers once, at the top. Row labels once, at the left.
- Long outputs are shortened with an ellipsis and the full text goes to the supplement.
- Scores next to an image state the metric.

**Privacy and provenance**

- Remove names, dates, identifiers, faces. Say the images are de-identified.
- State the dataset and licence of every image. Generated images are disclosed.

## 4. Draw in this order

1. Collect the files into a table: case, column, path. Check that sizes and crops agree within a row.
2. Set the grid: number of columns from the width and the smallest readable image (about 2.5 cm wide in print for natural images, larger for fine detail).
3. Place images with `add("img", ...)` on the grid; headers and row labels as text.
4. Add marks and insets, the same in every column of a row.
5. Mark the proposed column once.
6. Add the legend for marks and the colour bar.
7. Build, then check the preview at print width: can the difference the caption claims be seen?

## 5. Checks

- The difference the caption describes is visible at print size without zooming.
- Rows are comparable: same crop, scale and colour mapping.
- The selection rule is known and goes in the caption.
- No identifiers; sources and licences recorded.
- Marks are explained; there is a colour bar where a map is shown.
- File size is reasonable: downsample images that are far above 300 dpi at print size.

## 6. Common failures

Cherry-picked cases presented as typical; different crops per method; the proposed method's images sharpened or brighter; images too small to show the claimed difference; rainbow maps; marks in five colours; long paragraphs of model output in tiny type; no failure case.

## 7. Deliver

The figure files, the script, the table of cases with paths and sources, the selection rule, and a suggested caption that states the rule and explains the marks.
