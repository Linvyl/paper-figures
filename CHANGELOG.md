# Changelog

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
