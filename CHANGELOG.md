# Changelog

## v1.2.0 (2026-12-22)

- **Reference palettes:** 923 Color Hunt palettes (of 2,356 collected) that pass figure checks: CIEDE2000 distance for normal and colour-blind vision (protan and deutan), a dark and a light end, no neon; pastels kept as fill-only sets. Grouped into seven moods. `assets/library/palettes.json`, `scripts/palettes.py` (`list`, `sheet`, `theme`, `build`); `palettes.py theme CODE` maps a palette onto the theme roles of `themes.custom(...)`.
- **Intake:** with no reference, offer palette sheets by mood and show the same draft in three or four palettes.
- **Demos:** one figure in eight colour templates, and one palette in four layouts (`demo/palettes/`); all 12 variants lint clean at MICCAI size.
- **Collector kit:** `collect_colorhunt.py`.
- **One demo per kind of figure** (`demo/kinds/`): teaser, motivation, architecture, qualitative, results chart and study data, each built for a real CC BY 4.0 paper accepted at MICCAI, ICCV or ICDAR, in three linted variants with the best one picked; credits in every folder.
- **New README images** (`demo/hero/`): the session hero, a gallery of every kind, paper to figure, three venues, one figure in many palettes.
- **Fixes found while building the demos:**
  - the lint now flags a label sitting half on a filled shape without a frame (a bar, a swatch, an image) and a label hidden under a shape drawn after it;
  - `check_drawio.py` no longer escapes text twice (`&lt;s&gt;` showed as `&amp;lt;s&amp;gt;` in previews), and reports a shape outside the page instead of failing an assert, so the preview still renders;
  - `figkit.add("line", pts=...)` without `src` and `dst` no longer crashes the .pptx export;
  - `themes.apply_to_charts()` keeps the venue's font after `apply_venue()`, unless the theme was built with an explicit `font=`.

## v1.1.0 (2026-12-21)

- **Three venue branches: MICCAI, ICCV, ICDAR.** Rules in `venues.json` and `venue-specs.md` (Springer LNCS for MICCAI and ICDAR, CVF for ICCV), with sources and the date checked.
- **Venue libraries:** 6,219 figures from 1,193 accepted papers (arXiv versions) reviewed, 1,756 kept; every rate with its n and 95% interval, a second reviewer on about 10% (kappa reported), printed text size measured from the PDFs. `references/venue-findings.md`, `assets/library/venue_figures.csv`, `assets/library/venue_stats.json`.
- **`style_library.py venue`:** rules, keep rates, measured text sizes, top styles, style cards and best examples for one venue and one kind of figure; falls back to pooled findings when a kind has fewer than 20 kept figures.
- **Intake:** round 1 now offers the kind of figure and the venue as choices; a venue not in the list gets the closest family's rules and the pooled findings.
- **Lint:** warns when a figure is wider than the venue's widest figure.
- **Collector kit:** `collect_arxiv_venue.py`, `extract_pdf_figures.py`, `make_review_sheets.py`, `build_venue_library.py`.

## v1.0.0 (2026-12-17)

First public release. Replaces the earlier `paper-figures-share` and `paper-method-figure` skills.

- **Gate:** at most four questions, then 3–5 options, then a plan to approve; `--final` refuses while answers are missing.
- **Branches:** method, teaser, motivation, qualitative, charts, medical, minimal fix.
- **Venues as data:** Nature and IEEE in `venues.json`; the lint checks text size against the venue.
- **Style library:** labels and keep rates of 1,773 published medical-AI figures (228 kept); `style_library.py` for cards, rates and chart features.
- **Self-review in three rounds,** with `review_log.md`, `notation_table.md` and `image_sources.md` for every figure.
- **Previews on macOS without LibreOffice** (`render_preview.py`).
- **Fixes:**
  - the lint measures each label in its own font;
  - `check_drawio.py` runs on Python 3.9;
  - the IEEE Transactions tier is mapped correctly.
- **Packaging:** Claude Code plugin and marketplace; `tools/package_skill.py`; CI that lints, builds every example and attaches the `.skill` file to each release.
