# paper-figures

[![check and release](https://github.com/Linvyl/paper-figures/actions/workflows/ci.yml/badge.svg)](https://github.com/Linvyl/paper-figures/actions/workflows/ci.yml) [![release](https://img.shields.io/github/v/release/Linvyl/paper-figures)](https://github.com/Linvyl/paper-figures/releases/latest) [![licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)

**A Claude skill that makes the figures of your research paper with you, not for you.** Method and architecture diagrams, Figure 1 teasers, motivation figures, qualitative comparisons and result charts. It asks about your taste first, follows your venue's rules, checks every label against your paper and your code, reviews its own work, and hands you files you can edit.

![Ask, pick, get an editable, venue-ready figure: a teaser for an ICDAR 2025 paper, made with the skill](demo/hero/options/hero_session.png)

<sub>A Figure 1 for a real ICDAR 2025 paper, "Segmenting France Across Four Centuries" ([López-Rauhut, Zhou, Aubry, Landrieu, arXiv:2505.24824](https://arxiv.org/abs/2505.24824), CC BY 4.0; maps by IGN), built with the skill from the paper's own maps and numbers: three lint-clean options at ICDAR size, the picked one delivered as [`.pptx`](demo/kinds/teaser/best/figure.pptx) and [`.drawio`](demo/kinds/teaser/best/figure.drawio). We played the authors; not affiliated with them. [Every kind of figure ↓](#every-kind-of-figure-from-real-papers)</sub>

## Why use it

- **Your taste, not the tool's.** At most four questions in one message, then 3–5 options to pick from, then a plan you approve. Nothing is drawn before your yes.
- **Learned from 7,992 published figures.** 1,773 medical-AI figures from Nature-family and IEEE journals, and 6,219 figures from papers accepted at **MICCAI, ICCV and ICDAR**. Every figure was reviewed for keep or drop, kind, layout and colour. The skill suggests styles by how often each one was kept, with the sample size and a 95% interval.
- **Venue rules built in.** Nature, IEEE, MICCAI and ICDAR (Springer LNCS), and ICCV (CVF): width, font, text size, greyscale. The lint flags any label too small or too large in print. Any other venue gets the closest family's rules.
- **No invented labels.** Every symbol, name and number goes into a notation table with its source: a section of your paper, or a file and line of your code. If the paper and the code disagree, it stops and asks.
- **Files you can edit.** Diagrams come as native shapes in `.pptx` and `.drawio`, plus a vector PDF. Charts come as a Matplotlib script that reads your result files.
- **It checks its own work before you see it.** Three rounds: correct, readable (lint plus a greyscale check), and what you asked for.

## Every kind of figure, from real papers

Seven papers accepted at MICCAI, ICCV and ICDAR, all CC BY 4.0, one figure of each kind: teaser, study data, qualitative comparison, results chart, architecture, motivation and method. For each of the six new ones, the skill built three different variants, linted them at the venue's size (all clean), and the best one is shown here. Scripts, notation tables, image sources, review logs and the three variants are in [demo/kinds/](demo/kinds/README.md).

![One figure of every kind, made with the skill from seven open-access papers](demo/hero/options/gallery_all_kinds.png)

It starts from your paper, not from a template: every name, number and image in the figure is taken from it, with its section, table or figure recorded.

![From the paper to the figure: what the skill took from the paper](demo/hero/options/paper_to_figure.png)

## How a session runs, step by step

A full session on a real MICCAI 2025 paper, CF-Seg ([Mehta et al., arXiv:2506.16213](https://arxiv.org/abs/2506.16213), CC BY 4.0), rebuilding its method figure from the paper and the authors' own Fig. 2. We played the authors, so the request, the answers and the picks are ours. The screens are drawn to show the conversation, and every number, colour, lint line and file on them comes from a real run of the skill's tools ([walkthrough files](demo/walkthrough/)).

**1. You ask, and attach what you have.** The paper, and your current figure if there is one. Code is optional.

![Step 1](demo/walkthrough/steps/step1_ask.png)

**2. Round 1: at most four questions, with choices.** Kind of figure, what it can read, your look, venue and images. What you already said is confirmed, not asked again.

![Step 2](demo/walkthrough/steps/step2_questions.png)

**3. It reads your inputs before it plans.** Colours from your figure, the venue's rules and what 500 MICCAI method figures show, and a notation table: every label with its source in the paper.

![Step 3](demo/walkthrough/steps/step3_reads.png)

**4. Round 2: real options.** Layouts first, then colours, each with how often that style was kept in the venue's papers. You pick or mix.

![Step 4](demo/walkthrough/steps/step4_options.png)

**5. The plan, then it waits for your yes.** Nothing is drawn before you approve.

![Step 5](demo/walkthrough/steps/step5_plan.png)

**6. It builds, then reviews its own work.** Labels against the notation table, the lint at the venue's sizes, a greyscale check, and your criteria. Here the review caught 5 lint findings in draft 1 and red and green masks that turn into the same grey.

![Step 6](demo/walkthrough/steps/step6_review.png)

**7. You get the figure and the files to change it yourself.** Then ask for changes, one at a time.

![Step 7](demo/walkthrough/steps/step7_result.png)

## Learned from published figures, per venue

| Library | Papers | Figures reviewed | Kept as worth learning from |
| --- | --- | --- | --- |
| Medical AI, Nature-family and IEEE journals | open access | 1,773 | 228 |
| MICCAI 2023–2025 | 589 | 1,959 | 623 |
| ICCV 2021, 2023, 2025 | 396 | 3,121 | 792 |
| ICDAR 2017–2025 | 208 | 1,139 | 341 |

![Three venues, three sets of rules, one skill](demo/hero/options/three_venues.png)

Ask for a MICCAI method figure and the skill answers from MICCAI's own papers: which styles were kept, how large the printed text really is, and the best examples, with links to arXiv. For example, rounded cards with soft fills are kept most often for architecture figures, and charts are the weakest kind everywhere: only one in six to one in ten is kept. The full findings, the method and the agreement between reviewers are in the [guide, section 1](docs/GUIDE.md#1-what-the-skill-learned-a-short-report).

## Colour templates from 923 curated palettes

With no reference figure, the skill shows palettes to pick from: 923 popular [Color Hunt](https://colorhunt.co) palettes (of 2,356 collected) that pass figure checks: distinct for colour-blind readers, a dark and a light end, no neon. Then it draws the same draft in three or four of them, so you choose on your own figure, not on swatches.

**One figure, many colour templates:** the CF-Seg figure in the authors' colours and in the top palette of each mood ([full-size sheet](demo/palettes/sheets/one_figure_many_palettes.png)).

![One figure, many colour templates](demo/hero/options/one_figure_many_palettes.png)

**One colour template, many layouts:** the same content and palette in four layouts.

![One colour template, many layouts](demo/palettes/sheets/one_palette_many_layouts.png)

<sub>All 12 variants lint clean at MICCAI size. Palettes: Color Hunt by Gal Shir and its users (hex codes and links only; not affiliated). The palette library sheet, the filter rules and the rebuild commands are in [demo/palettes/](demo/palettes/README.md).</sub>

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
| [demo/](demo/) | One figure of every kind ([demo/kinds/](demo/kinds/README.md)), the walkthrough above, the colour-template demos ([demo/palettes/](demo/palettes/README.md)), plus an infographic and a method figure made with the skill about itself |
| [docs/GUIDE.md](docs/GUIDE.md) | The full guide: library report, strengths and weaknesses with evidence, 15 use cases, input and output, refining, venues, themes, medical papers, troubleshooting |
| [skills/paper-figures/](skills/paper-figures/) | The skill: `SKILL.md`, `references/`, `scripts/`, `assets/` |
| [data/](data/README.md) | Review labels of all 7,992 figures, without images or captions |
| [figure_collector_kit/](figure_collector_kit/) | The scripts that collected and reviewed the libraries |
| [CHANGELOG.md](CHANGELOG.md), [CONTRIBUTING.md](CONTRIBUTING.md) | Versions; how to add a venue, a theme or an example |

The libraries contain **no figure and no caption from any paper**: the figures were reviewed, not copied, and the labels describe them in our own words and link each paper. The exceptions are the demos in [demo/walkthrough/](demo/walkthrough/README.md), [demo/kinds/](demo/kinds/README.md) and [demo/hero/](demo/hero/README.md), which reuse images and numbers from seven CC BY 4.0 papers with full credit in each folder. Code, skill text and labels are MIT ([LICENSE](LICENSE)). Third-party credits are in [`skills/paper-figures/THIRD_PARTY.md`](skills/paper-figures/THIRD_PARTY.md) and in the [guide, section 16](docs/GUIDE.md#16-credits-licences-and-disclaimer).
