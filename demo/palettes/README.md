# Colour templates: one figure, many palettes; one palette, many layouts

Two demos of the reference palettes the skill now carries (`skills/paper-figures/assets/library/palettes.json`).

| Sheet | What it shows |
| --- | --- |
| [one_figure_many_palettes.png](sheets/one_figure_many_palettes.png) | The CF-Seg method figure (layout A) in the authors' own colours and in the top-ranked Color Hunt palette of each mood: pastel, muted, cool, warm, earth, vivid, dark. One script; only the four colours change. |
| [one_palette_many_layouts.png](sheets/one_palette_many_layouts.png) | One palette (`#1B262C #0F4C75 #3282B8 #BBE1FA`, [colorhunt.co/palette/1b262c0f4c753282b8bbe1fa](https://colorhunt.co/palette/1b262c0f4c753282b8bbe1fa)) on the same content in four layouts: one tinted panel; two rows comparing the standard way with CF-Seg; panels a/b/c; an overview with a zoomed inset. |
| [palette_library.png](sheets/palette_library.png) | The top 8 kept palettes of each mood, with likes and whether the four colours also differ in greyscale. |

Every variant (12 in total) was exported as `.pptx` and `.drawio` and linted at MICCAI size (4.8 in); all 12 have 0 findings (`manifest.json`). The previews come from `render_preview.py`, which uses macOS Quick Look; this machine has no LibreOffice, so no PDF was made.

## How the palettes were chosen

`figure_collector_kit/collect_colorhunt.py` read Color Hunt's public feed (popular palettes, plus 16 tags; 3 s between requests): 2,356 unique palettes. `palettes.py build` kept the 923 that work in a figure:

- no neon, no colour with chroma above 95;
- distinct to normal vision and to protan and deutan simulation (CIEDE2000, Machado et al. 2009 matrices);
- for most palettes: a dark and a light end (lightness range ≥ 35), so there is an ink, a fill and an accent; min ΔE ≥ 12, colour-blind ΔE ≥ 7;
- for pastel palettes, which only serve as fills under a dark ink: min ΔE ≥ 10, colour-blind ΔE ≥ 5, lightness range ≥ 12.

They are ranked by likes, with a bonus for colour-blind and greyscale distance. "Beautiful" here means popular with Color Hunt users and passing these checks; nobody hand-graded them.

## Use them in the skill

```bash
python skills/paper-figures/scripts/palettes.py list --mood cool --grey-safe --n 10
python skills/paper-figures/scripts/palettes.py sheet palettes.png --mood earth      # pick by number; prints the codes
python skills/paper-figures/scripts/palettes.py theme 1b262c0f4c753282b8bbe1fa --json my_theme.json   # roles for themes.custom(...)
```

## Rebuild the demos

```bash
cd demo/palettes && python3 make_demos.py   # needs Chrome for the sheets; writes out/ (ignored by git), sheets/, manifest.json
```

## Credits

- Palettes: [Color Hunt](https://colorhunt.co), created by Gal Shir, palettes submitted by its users. Only hex codes, like counts and links are stored. This project is not affiliated with Color Hunt.
- Figure content and X-ray crops: CF-Seg, Mehta, De Sousa Ribeiro, Xia, Roschewitz, Santhirasekaram, Marshall and Glocker, "CF-Seg: Counterfactuals meet Segmentation", MICCAI 2025, [arXiv:2506.16213](https://arxiv.org/abs/2506.16213), CC BY 4.0. See [../walkthrough/README.md](../walkthrough/README.md) for the full credit and the dataset note. Not affiliated with or endorsed by the authors.
