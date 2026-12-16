# Contributing

Thank you for improving paper-figures. Most contributions are small and fall into one of the kinds below. Open an issue first if you plan something larger, such as a new branch or a change to the gate.

## Set up

```bash
pip install -r skills/paper-figures/requirements.txt
# for PDF and previews: LibreOffice and Poppler (macOS: brew install --cask libreoffice && brew install poppler;
# Linux: apt install libreoffice-impress poppler-utils)
```

To try your change in Claude Code before opening a pull request, add your clone as a local marketplace:

```
/plugin marketplace add /absolute/path/to/your/clone
/plugin install paper-figures@paper-figures-marketplace
```

## Add a venue

A venue is data, so most venues need no code.

1. Add an entry to `skills/paper-figures/scripts/venues.json`. Copy the `nature` or `ieee` entry and fill in:
   - `widths_in` and `widths_mm`: the column and double-column widths;
   - `fonts`;
   - `min_pt`, `max_pt` and `target_pt`: text size at final print size;
   - `panel_tag`: the panel letter's style, weight and size;
   - `avoid`;
   - `notes`;
   - `sources`: links to the venue's **official** author guide;
   - `checked`: the date you read those guides.
2. Add a section to `skills/paper-figures/references/venue-specs.md` in the same shape as the Nature and IEEE sections. Quote what the guide says, and mark anything the guide does not state as such. Do not guess sizes.
3. Check that the lint picks it up. Build any example with `--venue yourvenue` and read `figure_lint.txt`.

Values from an official guide only. If the guide is silent on something (a 1.5-column width, a maximum font size), leave it out and say so in `notes`.

## Add a theme

Themes live in `THEMES` in `skills/paper-figures/scripts/themes.py`. The same theme serves diagrams and charts through `themes.apply_to_charts`.

1. Give each colour a role: fill, accent, ink, muted.
2. Check that the theme reads in greyscale. Build an example and look at `figure_gray.png`.
3. Regenerate the gallery: `cd skills/paper-figures/scripts && python build.py theme_gallery.py /tmp/gallery`, then copy `/tmp/gallery/figure_preview.png` to `assets/theme_gallery.png`.

A theme taken from a journal or a package needs a line in `THIRD_PARTY.md`.

## Add or fix an example

Examples are starting points, not templates for one paper. Keep each one short, use only `figkit`, and make it lint clean:

```bash
cd skills/paper-figures/scripts
python build.py example_yours.py /tmp/out --width-in 7.2
cat /tmp/out/figure_lint.txt          # must end with "0 finding(s)"
```

Then name it in the branch file that should start from it, and in the Files list of `SKILL.md`.

## Change a rule or reference

- Rules that come from the style library must quote the numbers behind them. Use `python scripts/style_library.py rates ...` or `charts`, not memory.
- Keep `SKILL.md` short. Details go in `references/`, and `SKILL.md` says when to read them.
- The `description` in the frontmatter has a limit of 1,024 characters. `tools/package_skill.py` checks it.

## Before you open a pull request

```bash
python tools/package_skill.py                                   # validates and packs
(cd skills/paper-figures/scripts && python chart_self_test.py)
```

The CI runs these, builds every example and the infographic demo, and requires a clean lint. Say in the pull request what you could not check, for example "not opened in draw.io".

## Images and data

- Do not commit figures from papers. Even CC BY figures need a credit line next to every copy, and the skill learns from labels, not images.
- `data/` holds labels only. If you relabel figures, say how. The current labels come from AI reviewers and were not checked by people.
- Never commit personal data or images of patients.

## Releases

Maintainers tag a version (`git tag v1.1.0 && git push --tags`). The CI then builds `paper-figures.skill` and attaches it to a GitHub release. Bump `version` in `.claude-plugin/plugin.json` in the same commit, or Claude Code users will not see the update.
