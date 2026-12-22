# Notation table: teaser for "Segmenting France Across Four Centuries"

Paper: López-Rauhut, Zhou, Aubry, Landrieu, ICDAR 2025, arXiv:2505.24824v1 (30 May 2025), CC BY 4.0.
Every word, name and number in the figure, with where it comes from. Nothing else appears in the figure.

| In the figure | Meaning | Source |
| --- | --- | --- |
| metropolitan France, 548,305 km² | area covered by the dataset, in every period | Abstract; Sec. 3 "Composition"; Table 1 (Extent) |
| every period aligned / the same tile in four aligned maps | four aligned tile sets of 10,952 tiles | Sec. 3 "Composition"; Fig. 1 caption ("aligned input maps of the same area") |
| 22,878 km² labelled by hand (of the 18th- and 19th-century maps) | manually annotated historical labels for Cassini and État-Major | Abstract; Sec. 3 "Historical Labels" (470 tiles) |
| 18th c. Cassini, 1750–1815 | collection and period | Table 1; Sec. 3 ("from 1750 to 1815") |
| 19th c. État-Major, 1820–1866 | collection and period | Table 1; Sec. 3 ("between 1820 and 1866") |
| 20th c. SCAN50, 1889–1922 | collection and period | Table 1 |
| 21st c. Modern maps, 2019 | contemporary vector maps from IGN | Table 1; Sec. 3; Fig. 1 labels "21st century" |
| 4 collections: Cassini, État-Major, SCAN50, modern | the four map collections | Sec. 3 ("we refer to the four map collections as Cassini, État-Major, SCAN50, and modern maps") |
| forest, hydrography, roads, buildings | the four classes | Fig. 1 legend and caption ("four classes") |
| segmentation (bottom-right half of each tile) | the paper's segmentation of that map | Fig. 1, bottom row ("semantic segmentation of each input map into four classes") |
| État-Major mosaic (19th c.) | whole-France map of the État-Major collection | Fig. 8, "Historical Map" column, État-Major row |
| class colours A1EC53, 2AC6EF, E07B39 (approx.), ED0127 | the paper's colours for forest, hydrography, roads, buildings | sampled from the Fig. 1 segmentations; roads are thin anti-aliased lines, so its value is approximate |

## Conflicts in the paper (not resolved by us; flagged)

- **Periods.** Table 1 and Sec. 3 give Cassini 1750–1815 and État-Major 1820–1866; Fig. 8 labels them 1747–1815 and 1817–1866. We used Table 1.
- **SCAN50.** Table 1 gives 1889–1922; Sec. 3 says it was "compiled in 1950 from map sheets produced during the first half of the 1900s". We used Table 1.
- **Segmentations in Fig. 1.** The caption does not say which model produced the bottom row. SCAN50 has no historical labels (Sec. 3), so at least that tile is a prediction, not ground truth. The figure therefore says "segmentation", never "ground truth" or "labels".
