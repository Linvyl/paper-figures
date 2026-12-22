# Image sources

All images come from one paper, under its licence:
López-Rauhut, M., Zhou, H., Aubry, M., Landrieu, L. "Segmenting France Across Four Centuries." ICDAR 2025.
arXiv:2505.24824 (https://arxiv.org/abs/2505.24824). Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), as listed in the arXiv metadata.
The maps themselves are IGN map collections (Cassini, Carte d'État-Major, SCAN50, modern vector maps), which the paper says IGN distributes freely (Sec. 3). We took them only from the paper's PDF.

| File | Taken from | Our changes |
| --- | --- | --- |
| images/split_18th.jpg | Fig. 1 (p. 2): 18th-century map tile and its segmentation (embedded images, 2185 × 1907 px) | centre-cropped to a square, resized to 560 px, the two joined along the diagonal with a white line |
| images/split_19th.jpg | Fig. 1: 19th-century tile and segmentation | same |
| images/split_20th.jpg | Fig. 1: 20th-century tile and segmentation | same |
| images/split_21st.jpg | Fig. 1: 21st-century tile and segmentation | same |
| images/france_etat_major.png | Fig. 8 (p. 15): État-Major whole-France mosaic (embedded image, 738 × 717 px) | white page made transparent, colours reduced to 255 |

`prep_images.py` reproduces every file from the PDF. Real images, real segmentations; no image was generated or retouched.
