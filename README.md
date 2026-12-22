# paper-figures

[![check and release](https://github.com/Linvyl/paper-figures/actions/workflows/ci.yml/badge.svg)](https://github.com/Linvyl/paper-figures/actions/workflows/ci.yml) [![release](https://img.shields.io/github/v/release/Linvyl/paper-figures)](https://github.com/Linvyl/paper-figures/releases/latest) [![licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)

**A Claude skill that makes the figures of your research paper with you, not for you.** Method and architecture diagrams, Figure 1 teasers, motivation figures, qualitative comparisons and result charts. It asks about your taste first, follows your venue's rules, checks every label against your paper and your code, reviews its own work, and hands you files you can edit.

![A method figure made with the skill: how a session runs](demo/method/build/figure_preview.png)

<sub>Made with the skill, about the skill: how a session runs, with the "ask first" step opened in a zoomed inset. Nature double column (7.2 in), Arial 5.7–7 pt, lint clean. Editable files: [`.pptx`](demo/method/build/figure.pptx), [`.drawio`](demo/method/build/figure.drawio).</sub>

## Why use it

- **Your taste, not the tool's.** At most four questions in one message, then 3–5 options to pick from, then a plan you approve. Nothing is drawn before your yes.
- **Learned from 7,992 published figures.** 1,773 medical-AI figures from Nature-family and IEEE journals, and 6,219 figures from papers accepted at **MICCAI, ICCV and ICDAR**. Every figure was reviewed for keep or drop, kind, layout and colour. The skill suggests styles by how often each one was kept, with the sample size and a 95% interval.
- **Venue rules built in.** Nature, IEEE, MICCAI and ICDAR (Springer LNCS), and ICCV (CVF): width, font, text size, greyscale. The lint flags any label too small or too large in print. Any other venue gets the closest family's rules.
- **No invented labels.** Every symbol, name and number goes into a notation table with its source: a section of your paper, or a file and line of your code. If the paper and the code disagree, it stops and asks.
- **Files you can edit.** Diagrams come as native shapes in `.pptx` and `.drawio`, plus a vector PDF. Charts come as a Matplotlib script that reads your result files.
- **It checks its own work before you see it.** Three rounds: correct, readable (lint plus a greyscale check), and what you asked for.

## What it makes

One starting template per kind of figure. The skill adapts it to your paper, your palette and your venue. The grey boxes and placeholders here are filled with your content.

| | |
| --- | --- |
| ![Figure 1 teaser](docs/gallery/teaser.png) **Figure 1 teaser:** input, method, what it enables, and the headline result | ![Motivation figure](docs/gallery/motivation.png) **Motivation:** where the existing approach fails and what replaces it |
| ![Method figure in two panels](docs/gallery/method.png) **Method or architecture:** inputs, encoder, fusion, head; data flow and training-only paths | ![Qualitative comparison](docs/gallery/qualitative.png) **Qualitative comparison:** cases × methods, the proposed column marked, the same region boxed in every column |
| ![Participant flow](docs/gallery/participant_flow.png) **Participant flow:** counts at each step and a patient-level split with an external cohort | ![Video method](docs/gallery/video_method.png) **Video or time-series method:** a nested timeline that zooms from step to sub-steps |

**Result charts**, built from your result files with the features that separate kept charts from dropped ones (direct labels, your method highlighted, light axes):

![Chart styles](skills/paper-figures/assets/chart_visual_examples.png)

**Infographics with charts inside**, made with the skill, about how the skill was made:

![Infographic: how the skill was made](demo/infographic/build/figure_preview.png)

## You choose, from real options

Round 2 shows layouts and palettes side by side, each with how often that style was kept in published figures. You pick, or mix ("layout 2 with palette A").

![Options sheet: four layouts and three palettes](demo/method/options_round2.png)

## Learned from published figures, per venue

| Library | Papers | Figures reviewed | Kept as worth learning from |
| --- | --- | --- | --- |
| Medical AI, Nature-family and IEEE journals | open access | 1,773 | 228 |
| MICCAI 2023–2025 | 589 | 1,959 | 623 |
| ICCV 2021, 2023, 2025 | 396 | 3,121 | 792 |
| ICDAR 2017–2025 | 208 | 1,139 | 341 |

Ask for a MICCAI method figure and the skill answers from MICCAI's own papers: which styles were kept, how large the printed text really is, and the best examples, with links to arXiv. For example, rounded cards with soft fills are kept most often for architecture figures, and charts are the weakest kind everywhere: only one in six to one in ten is kept. The full findings, the method and the agreement between reviewers are in the [guide, section 1](docs/GUIDE.md#1-what-the-skill-learned-a-short-report).

## Install

- **Claude app or claude.ai:** download `paper-figures.skill` from the [latest release](https://github.com/Linvyl/paper-figures/releases/latest). Upload it under **Settings → Capabilities → Skills**, with code execution turned on.
- **Claude Code:** run `/plugin marketplace add Linvyl/paper-figures`, then `/plugin install paper-figures@paper-figures-marketplace`. For PDF and SVG output, also install LibreOffice and Poppler; the [guide, section 5](docs/GUIDE.md#5-installation) has the commands.

## Try it

Attach your paper (and the code, if you have it), then ask:

> Draw the method figure for my paper. I'm submitting to MICCAI.

> Make Figure 1 for this paper, in the colours of the reference I attached.

> Plot results.csv as a chart for ICCV, our method highlighted.

> Check this figure against the paper: do the symbols match?

The skill asks what kind of figure and which venue, shows options, states its plan and waits for your yes. Then it builds, reviews and delivers. Fifteen worked use cases are in the [guide, section 3](docs/GUIDE.md#3-use-cases-one-by-one).

## Honest limits

- **Each figure is a script.** A large layout change means a new build, so choose the layout in the options round.
- **No illustrations.** It draws boxes, arrows, text, charts and your images, not anatomy, icons or 3D artwork.
- **The labels come from AI reviewers**, not checked by a person. On the kind of figure two reviewers agree well (κ about 0.9); on keep or drop, moderately (κ 0.6–0.7). Treat the rates as strong hints.
- **Some kinds have few examples**, for example MICCAI teasers and most kinds in ICDAR. The skill says so and uses pooled findings.
- **Not yet tested by outside users on real papers.** An [issue](https://github.com/Linvyl/paper-figures/issues) about what worked is the most useful contribution.

## More

| | |
| --- | --- |
| [docs/GUIDE.md](docs/GUIDE.md) | The full guide: library report, strengths and weaknesses with evidence, 15 use cases, input and output, refining, venues, themes, medical papers, troubleshooting |
| [skills/paper-figures/](skills/paper-figures/) | The skill: `SKILL.md`, `references/`, `scripts/`, `assets/` |
| [data/](data/README.md) | Review labels of all 7,992 figures, without images or captions |
| [figure_collector_kit/](figure_collector_kit/) | The scripts that collected and reviewed the libraries |
| [CHANGELOG.md](CHANGELOG.md), [CONTRIBUTING.md](CONTRIBUTING.md) | Versions; how to add a venue, a theme or an example |

This repository contains **no figure and no caption from any paper**. The figures were reviewed, not copied: the labels describe them in our own words and link each paper. Code, skill text and labels are MIT ([LICENSE](LICENSE)). Third-party credits are in [`skills/paper-figures/THIRD_PARTY.md`](skills/paper-figures/THIRD_PARTY.md) and in the [guide, section 16](docs/GUIDE.md#16-credits-licences-and-disclaimer).
