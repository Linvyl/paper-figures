# Themes

A theme is a set of colours, line weights, corner radius and font that serves both the diagrams and the charts. The theme of a figure comes from the user it is made for: their reference figures and their favourite colours (SKILL.md, section 1). The bundled themes below are a fallback for a user who has neither.

## From the user's reference or palette

```bash
python scripts/palette_from_image.py reference.png --out my_theme.json   # colours of a figure they like
python scripts/build.py scripts/theme_gallery.py OUT_DIR my_theme.json    # preview it beside the bundled themes
```

- The script leaves out the background, lists the dominant colours with their share, and guesses the roles: darkest colour as ink, saturated colours as block fills, the most different hue as accent, a light tint as the soft fill.
- The guess is a starting point. Small accents are easy to miss and anti-aliasing blurs colours, so show the preview and correct the roles with the user. Edit the JSON by hand when needed.
- Colours are only half of a look. Also copy from the reference: filled blocks or outlines (`block_fill`, `fills`), stroke weight (`lw_block`, `lw_frame`, `lw_arrow`), corner radius (`radius`), dashed or solid panel frames (`dash_frames`), panel tint (`panel_fill`), and font (`font`).
- With several references that differ, ask which one wins for colour and which for shape.
- Take style only. Do not reproduce the reference's content, layout or artwork.

## When the user has neither: offer the bundled themes

1. Show `assets/theme_gallery.png`. Every theme draws the same small diagram, so the user compares like with like.
2. Give the one-line description and the "best for" line below.
3. Let the user pick one or ask for a mix ("these blocks but with warmer colours").
4. Confirm the choice in one line and keep it for every figure of the paper.

Rebuild the gallery after editing themes: `python scripts/build.py scripts/theme_gallery.py OUT_DIR`, then copy `figure_preview.png` to `assets/theme_gallery.png`.

## Bundled themes

| Name | Look | Best for | Watch out |
| --- | --- | --- | --- |
| `crest-print` | Calm teal and green on white panels, one orange accent, thin dark frames, dashed panel borders | Conference and journal papers read on paper | Can look quiet on a slide |
| `vivid-blocks` | Saturated solid blocks, heavy dark outlines, white text on dark fills, tinted panels, little empty space | Posters, talks, papers read on screen | Check the grayscale image: saturated colours can merge |
| `ink-mono` | Black, white and three greys with one red accent; structure from line weight | Grayscale printing, theory-heavy papers, many small labels | Looks austere; the accent is the only colour |
| `warm-editorial` | Cream panels, navy ink, terracotta and ochre blocks, rounded shapes | Survey and review chapters, interdisciplinary or medical audiences, books | Cream panels add ink on paper |
| `okabe-ito` | Colour-blind-safe Okabe-Ito colours on white, grey frames; same colours as the chart palette | Papers with many charts, accessibility requirements | Colours are fixed by the standard |
| `pastel-soft` | Light pastel fills, slate text, thin outlines, large rounded corners | Slides, tutorials, blog posts | Weak in print: pale fills fade in grayscale |

| `med-nature` | Vermilion, sky blue, teal and navy on white, thin frames, sans-serif | Nature Medicine, npj Digital Medicine, Nature Communications | Palette is "inspired by", not an official style |
| `med-nejm` | Brick red, clinical blue, amber and green on white; formal | Clinical trials and outcome studies; NEJM AI | Same |
| `med-lancet` | Deep navy with red, green and teal on white; strong contrast | Lancet family, cohort and diagnostic-accuracy studies | Same |
| `med-jama` | Slate, ochre, cyan and muted red on white; quiet and flat | JAMA Network journals, many small panels | Same |

| `clin-green-cream` | One mid-green for the model, grey data, cream outputs, pastel categories, black square outlines | Surgical-video and clinical AI overviews with timelines | Pastels need the black outlines to hold in print |
| `clin-teal-violet` | Deep teal data side, violet prediction side, warm yellow bridge, grey cards, rounded | Platform and vision-language overviews | Two dark colours: keep text on them white |
| `clin-amber-navy` | Amber for comparators, navy for the proposed model, violet and blue header bands | Benchmark-heavy papers with many small bar panels | Amber fills carry dark text only |

The three `clin-` themes use fill colours measured in published clinical AI figures; see `clinical-ai-figure-patterns.md`.

The four `med-` themes use the journal-inspired palettes of the ggsci project. For medical papers see `medical-figures.md`.

`crest-print` is the default, used only when the user declines to choose.

## The user's own palette

```python
import themes
th = themes.custom_from_file("my_theme.json")                             # from palette_from_image.py
th = themes.custom("vivid-blocks", accent="D7263D")                      # a bundled theme with one change
th = themes.custom(None, ink="111111", frame="111111",
                   fills=["FFB703", "219EBC", "8ECAE6", "023047"],
                   categorical=["219EBC", "FFB703", "FB8500", "023047"])  # built from their colours
```

Keys: `ink`, `muted`, `frame`, `panel_fill`, `block_fill`, `block_line`, `soft_fill`, `accent`, `accent_fill`, `arrow`, `fills` (block and token colours), `categorical` (series colours for charts), `lw_block`, `lw_frame`, `lw_arrow`, `radius`, `dash_frames`, `font`. Colours are hex with or without `#`.

## Rules that hold in every theme

- Every colour carries one meaning and keeps it in every figure of the paper.
- One accent colour is reserved for the single thing the eye should land on.
- Colour is never the only way to tell two things apart: add a label, a marker or a line style.
- Text on a dark fill is white, text on a light fill is the ink colour: `themes.text_on(fill, th)`.
- Same theme in charts: call `themes.apply_to_charts(th)` after `apply_paper_style()`.
