# paper-figures: the full guide

The [README](../README.md) is the short version. This guide has everything: the library report, strengths and weaknesses with evidence, fifteen use cases, installation, how a session runs, refining, venues, themes, troubleshooting and credits. Paths below are relative to the repository root.

A Claude skill for making the figures of a research paper: method diagrams, the Figure 1 teaser, motivation figures, qualitative comparisons and data charts. It asks about your taste before it draws, follows the figure rules of Nature, IEEE, MICCAI, ICCV and ICDAR, keeps every symbol consistent with your paper, reviews its own work before showing it to you, and gives you files you can edit yourself.

Its style advice comes from a library of 1,773 published medical-AI figures from Nature-family and IEEE journals. Each figure was reviewed and labelled; 228 were kept as worth learning from. Since v1.1 it also has one library per conference: 6,219 figures from papers accepted at MICCAI, ICCV and ICDAR (1,756 kept), so a figure for one of these venues follows what that venue's own papers do well (section 1b).

This guide covers the venue libraries for MICCAI, ICCV and ICDAR (section 1b), what the skill is good and bad at (section 2), fifteen concrete use cases with what to give and what you get (section 3), installation in Claude (app, web and Claude Code), how a session runs, and how to refine a result. It replaces two earlier skills, `paper-figures-share` and `paper-method-figure`.

**Who it is for**

The method figure is the first thing a reviewer looks at, and often the last thing finished. This skill is for researchers, PhD and master's students, and anyone preparing a paper, thesis, poster or talk who would rather spend the week before a deadline on the science than on moving boxes. It helps most if:

- **You have lost evenings, and some goodwill from your neck and shoulders, to aligning boxes.** Nudging blocks a pixel at a time, recolouring them one by one, and starting over when the layout changes. The skill builds the figure from a script, so the layout is aligned and the colours are consistent from the first draft, and you still get `.pptx` and `.drawio` files to edit yourself.
- **Your notation changes from page to page.** $x_t$ in the figure, $\mathbf{x}^{(t)}$ in the text, `x_t` in the code. Every label is checked against the paper and the code, and a notation table records where each symbol comes from.
- **Your figure describes a model your code no longer runs.** A module that was removed, operations in the wrong order, a frozen encoder drawn as trainable. When the paper leaves a detail open, the skill asks for the codebase, takes the value from it and records the file and line. Without code or an answer, it leaves the detail out rather than guess.
- **You have tried to fix an AI-generated figure image.** Arrows that point nowhere, flows that loop back on themselves, misspelt labels, and every fix breaking something else. Here the figure is shapes and real text, not pixels: a lint checks for overlapping text, lines through labels, hidden arrowheads and slanted arrows, and a wrong label is a one-line change.
- **Your figures look like they came from different papers.** One palette, one font and one arrow style across every figure.
- **You submit to Nature-family or IEEE journals, or to MICCAI, ICCV or ICDAR,** and do not want to look up column widths and minimum font sizes again.
- **You work on medical or clinical AI**, where figures also need participant flows with counts, patient-level splits and properly licensed images.

It is not the right tool if you want a finished figure without describing your paper: it asks about your method and your preferences first, because a few questions up front cost less than a redraw (section 2).

**Install in one step**

- **Claude app or claude.ai:** download `paper-figures.skill` from the [latest release](https://github.com/Linvyl/paper-figures/releases/latest) and upload it under Settings → Capabilities → Skills.
- **Claude Code:** `/plugin marketplace add Linvyl/paper-figures`, then `/plugin install paper-figures@paper-figures-marketplace`.

Details in section 5.

**In this repository**

| Path | What it is |
| --- | --- |
| `skills/paper-figures/` | **The skill**: `SKILL.md`, `references/`, `scripts/`, `assets/` |
| `.claude-plugin/` | Makes the repository a Claude Code plugin and marketplace |
| `tools/package_skill.py` | Validates the skill and packs it as `dist/paper-figures.skill` |
| `demo/` | An infographic and a method figure about this skill, built with the skill itself (section 4) |
| `data/` | The review labels of all 1,773 journal figures and of the 6,219 conference figures (`data/venue_library/`), without images or captions (`data/README.md`) |
| `figure_collector_kit/` | The scripts that collected, reviewed and summarised the libraries (`collect_arxiv_venue.py`, `extract_pdf_figures.py`, `make_review_sheets.py`, `build_venue_library.py` for the venues) |
| `docs/` | The library reports and the roadmap with the decisions taken (`ROADMAP.vi.md`, in Vietnamese) |
| `CONTRIBUTING.md` | How to add a venue, a theme, an example or a rule |

---

## 1. What the skill learned: a short report

The style library behind the skill, counted from `data/figure_library*/labels.csv` (17 December 2026).

| | Nature Portfolio | IEEE | Total |
| --- | --- | --- | --- |
| Papers | 314 | 105 | 419 |
| Figures reviewed | 1,270 (72%) | 503 (28%) | 1,773 |
| Figures kept | 185 (15% of reviewed) | 43 (9% of reviewed) | 228 (13%) |
| Share of the kept figures | 81% | 19% | |

**Why Nature dominates.** The skill learned mostly from Nature Portfolio figures, for three reasons:

- The 542-figure chart collection comes only from Nature Medicine and Nature Biomedical Engineering. Without it, the general library is 728 Nature Portfolio figures (59%) against 503 IEEE figures (41%).
- Nature Portfolio here includes Scientific Reports (323 figures).
- Most IEEE Transactions papers are not open access, so only 97 IEEE figures come from Transactions. The rest are from IEEE Access (146), IEEE J Transl Eng Health Med (132), IEEE Open J Eng Med Biol (101) and IEEE J Biomed Health Inform (27).

**By journal tier**

| Tier | Journals | Reviewed | Kept | Keep rate |
| --- | --- | --- | --- | --- |
| Nature flagship | Nat Med 524, Nat Biomed Eng 84, Nat Methods 2 | 610 | 95 | 16% |
| Nature portfolio | npj Digit Med 160, Nat Commun 149, Commun Med 28 | 337 | 53 | 16% |
| Scientific Reports | | 323 | 37 | 11% |
| IEEE Transactions | TMI 55, TNSRE 24, TBME 18 | 97 | 22 | 23% |
| Other IEEE | Access, JTEHM, OJEMB, JBHI | 406 | 21 | 5% |

In the general library alone, Nature flagship figures were kept at 28%. The 16% in the table is lower because that row includes the chart collection.

**Other breakdowns**

- **By kind of figure**:

  | Kind | Reviewed | Kept |
  | --- | --- | --- |
  | Data charts | 969 | 101 |
  | Method | 396 | 69 |
  | Study and dataset | 186 | 23 |
  | Qualitative | 149 | 17 |
  | Concept and teaser | 53 | 18 |
  | Tables and photos | 20 | 0 |

- **By year**: 2022: 93, 2023: 149, 2024: 227, 2025: 357, 2026: 947. More than half are from 2026, so the library reflects current practice more than older papers.
- **Quality given by the reviewers** (1 = bad, 5 = exemplary): 360, 889, 387, 119 and 18 figures.
- **Why figures were dropped** (a figure can have several reasons):

  | Reason | Figures |
  | --- | --- |
  | Nothing to learn | 965 |
  | Overloaded | 458 |
  | Crude | 409 |
  | Clashing colours | 317 |
  | Monotonous | 223 |
  | Low resolution | 145 |
  | Off topic | 40 |

**How far to trust these numbers**

- **Who labelled.** AI reviewers looked at contact sheets of 8 figures. Each part was reviewed once, by one of several parallel reviewers, and no person has checked the labels yet. Strictness may differ between reviewers.
- **What a keep rate means.** It tells you which styles published authors use well, not what a reader prefers.
- **What it covers.** Medical AI only, in English-language open-access journals.

### 1b. The venue libraries: MICCAI, ICCV, ICDAR (v1.1)

A second library, built the same way but with the lessons of the first (section 2, weaknesses): 6,219 figures from 1193 papers accepted at three conferences, taken from the authors' arXiv versions, each reviewed for keep or drop, kind, design, layout and colour, with a second independent reviewer on about 10% to measure agreement. 1,756 were kept. Every rate carries its sample size and a 95% interval, and the skill states a choice as a rule only when it rests on at least 20 figures.

| Venue | Papers | Years | Figures reviewed | Kept (95% CI) | Agreement between two reviewers |
| --- | --- | --- | --- | --- | --- |
| MICCAI | 589 | 2023, 2024, 2025 | 1,959 | 623 (32%, CI 30–34) | κ 0.674 on keep, κ 0.896 on kind (n 194) |
| ICCV | 396 | 2021, 2023, 2025 | 3,121 | 792 (25%, CI 24–27) | κ 0.623 on keep, κ 0.929 on kind (n 307) |
| ICDAR | 208 | 2017, 2019, 2021, 2023, 2024, 2025 | 1,139 | 341 (30%, CI 27–33) | κ 0.652 on keep, κ 0.903 on kind (n 113) |

Kept figures per kind of figure (the target was 50; ✓ where reached):

| Kind | MICCAI | ICCV | ICDAR |
| --- | --- | --- | --- |
| teaser | 34 of 41 | 138 of 221 ✓ | 19 of 39 |
| motivation | 92 of 143 ✓ | 109 of 170 ✓ | 38 of 58 |
| method | 224 of 500 ✓ | 253 of 516 ✓ | 116 of 245 ✓ |
| architecture | 56 of 159 ✓ | 49 of 121 | 31 of 93 |
| qualitative | 110 of 590 ✓ | 146 of 1295 ✓ | 62 of 322 ✓ |
| chart | 73 of 405 ✓ | 67 of 653 ✓ | 22 of 177 |
| dataset | 32 of 117 | 29 of 138 | 49 of 193 |
| diagram | 406 of 843 ✓ | 549 of 1028 ✓ | 204 of 435 ✓ |

Where a kind has fewer than 50 kept figures, the venue simply publishes few of them (MICCAI papers rarely have a teaser; dataset figures are rare everywhere), or arXiv holds too few of the venue's papers (ICDAR: every main-conference paper on arXiv that says it was accepted at ICDAR 2017–2025 was used, plus workshop papers). The skill then says so and shows cards pooled over all diagram kinds of that venue, or over all three venues.

What changed in the method, compared with the first library:

- **Rates with intervals, and a minimum sample** (n ≥ 20) before anything becomes a rule.
- **Agreement measured**: a second reviewer labelled about 10% of every venue blind. Agreement on the kind of figure is high (κ about 0.9); on keep or drop it is moderate (κ about 0.6–0.7), so a keep rate is one careful opinion, not a fact.
- **Two separate judgements**: polish (`craft`, 1–5) and whether the figure teaches a reusable pattern (`teaches`).
- **Measured, not guessed**: printed text size, width and colour count are read from the PDFs. Typical printed text inside kept figures: MICCAI 5.9 pt, ICCV 7.0 pt, ICDAR 7.1 pt. Many accepted figures print text below 6 pt; the skill still builds to the venue's rule.
- **One source of truth**: `venue_stats.json`, from which `REPORT.md`, the skill's `references/venue-findings.md` and these tables are generated.
- **No images and no captions leave your computer**: the repository holds labels, measurements and arXiv links only (`data/venue_library/`).

Ask the skill for a figure for one of these venues and it uses that venue's own findings: `python scripts/style_library.py venue --venue miccai --category method`. For any other venue it uses the closest family's rules and the pooled findings, and says so.

## 2. Strengths and weaknesses

### Strengths, and the evidence for each

| Strength | Evidence you can check |
| --- | --- |
| **It asks before it draws.** At most four questions in one message, then 3–5 options, then a plan you approve. Your taste wins over the skill's defaults | `SKILL.md` §1 and `references/intake-ask-first.md`; the final build (`build.py --final`) refuses to run while required answers are missing |
| **Labels are traced, never invented.** Every symbol, name and number in the figure goes into a notation table with its source (paper section, code file and line) and a confidence level. Paper and code disagree → it stops and asks | `references/notation-and-sources.md`; every demo ships its `notation_table.md` |
| **Files you can edit.** Diagrams are native shapes in `.pptx` and `.drawio`, plus a vector PDF and SVG. Charts are a Python script that reads your result files | Open `demo/infographic/build/figure.pptx`: every box and label can be moved or retyped |
| **Venue rules as data.** Nature, IEEE, MICCAI, ICCV and ICDAR widths, fonts and text sizes are in `venues.json`; the lint flags any label below or above the limit at print size, and a figure wider than the venue allows | `skills/paper-figures/scripts/venues.json`, checked against the official guides on 17 and 21 December 2026 |
| **It reviews itself before you see anything.** Three rounds: correct, readable, what you asked. It also checks the greyscale version | `demo/*/build/review_log.md`: in the infographic, round 1 caught a wrong number and round 2 a text overflow |
| **Defaults backed by counts, not taste.** Layouts, colours and chart features are ranked by how often they were kept among 1,773 published medical-AI figures, and for MICCAI, ICCV and ICDAR among 6,219 figures of each venue's own accepted papers, with sample sizes and 95% intervals | Sections 1 and 1b; `python scripts/style_library.py venue --venue iccv --category teaser` |
| **Medical papers handled properly.** Participant flow with counts, patient-level split, external cohort, reference standard, reporting guidelines, de-identified images | `references/medical-figures.md`, `example_medical_flow.py` |
| **Image licences are checked.** Real images only from you, an openly licensed source or the paper's dataset, each logged with its licence; otherwise a schematic | `references/image-sourcing.md`; every figure ships `image_sources.md` |

### Weaknesses, what they mean for you, and what to do

| Weakness | What it means in practice | What to do |
| --- | --- | --- |
| **Each figure is a script with coordinates.** Layouts are not reusable templates yet | A new figure takes a few build-and-look cycles, not one click. Large changes ("swap the layout") mean a new script | Pick the layout in the options round, where it costs nothing; ask for one change at a time afterwards |
| **It cannot see the library figures while drawing.** It learned labels, lessons and counts, not the pictures | Advice like "titled columns are kept 28% of the time" is sound, but it cannot copy the feel of a specific figure it once saw | Attach 1–3 figures you like; it reads their colours and style from your files |
| **No illustrations.** It draws boxes, lines, text, charts and your images | No anatomy, organs, devices, icons, 3D renders or cartoon artwork | Supply the artwork as images (with licence), or draw it elsewhere and let the skill lay it out |
| **The style evidence is narrow.** The journal library is medical AI only, 81% of its kept figures from Nature Portfolio. The venue libraries cover three conferences, from arXiv versions; some kinds of figure have fewer than 50 kept examples (MICCAI teasers, ICCV architecture, most ICDAR kinds). All labels are by AI reviewers, not checked by a person (agreement between two reviewers: κ about 0.6–0.7 on keep, 0.9 on kind) | For other fields and venues the rules still apply but are less tailored. Treat percentages as strong hints, not laws; where a kind has fewer than 20 kept figures the skill says so and uses pooled findings | Give your own reference figures: they always win over the library |
| **The lint is a helper, not a judge.** Text widths are measured from font files when found, estimated otherwise; it does not see aesthetics | A clean lint does not mean a good figure; a density note does not always mean a bad one | Look at `figure_preview.png` and `figure_gray.png` yourself every time |
| **The bundled examples use one fixed text size.** They are above Nature's 7 pt and below IEEE's 9 pt | Starting from an example, the sizes must be set for your venue | The skill does this when you name the venue; charts adapt automatically through `apply_venue` |
| **Tooling on your machine (Claude Code).** Python packages, LibreOffice and Poppler are yours to install | Without LibreOffice: no diagram PDF or SVG. On a Mac you still get a PNG preview | Section 5 has the commands; the Claude app needs nothing |
| **Questions cost a round trip.** | Slower than "just draw something" | Say "use defaults and tell me what you assumed"; it lists every default at the top |

### How far it has been tested (honestly)

| Tested | Not yet tested |
| --- | --- |
| Every bundled example builds lint-clean; the chart self-test passes; the CI runs both on Linux for every change | No outside user has run it on a real paper yet |
| Three demo figures built with the skill, all about the skill itself; the infographic and the method figure went through the full gate (section 4) | No evaluation set comparing its figures with human-made ones |
| macOS, Python 3.9, in Claude Code | claude.ai and the Claude app (same skill, not yet tried there); Windows; the minimal-fix and figure-check procedures have no bundled test |

If you use it on a real paper, an issue telling what worked and what did not is the most useful contribution you can make.

---

## 3. Use cases, one by one

Maturity in the table: **Demonstrated**: built end to end in this repository, files in `demo/`. **Example**: a bundled example script builds lint-clean in the CI; your figure starts from it. **Procedure**: a written procedure the skill follows, with no bundled test.

| # | You want to... | Branch | Starts from | Maturity |
| --- | --- | --- | --- | --- |
| 1 | Draw a method, architecture or pipeline figure | method | `example_pipeline.py`, `example_two_panel.py` | Example |
| 2 | Redraw or restyle a figure you already have | method (or the branch of that figure) | your old figure as content | Example |
| 3 | Make the Figure 1 teaser | intro-teaser | `example_teaser.py` | Example |
| 4 | Show the problem and your idea (motivation) | motivation | `example_motivation.py` | Example |
| 5 | Compare methods on real images (qualitative) | qualitative | `example_qualitative.py` | Example |
| 6 | Plot results, ablations, trade-offs, distributions | charts | `chart_demo.py` | Example |
| 7 | Plot clinical results (ROC across sites, small multiples, ablation dots, timeline ribbons) | charts + medical | `chart_clinical_demo.py` | Example |
| 8 | Draw a participant flow or data split | medical | `example_medical_flow.py` | Example |
| 9 | Draw a clinical AI pipeline with data, model and evaluation lanes | method + medical | `example_medical_pipeline.py` | Example |
| 10 | Draw a video or time-series method (timelines, phases) | method + medical | `example_surgical_video.py` | Example |
| 11 | Make an overview or infographic that mixes diagram and charts | method, charts inset | `demo/infographic/` | Demonstrated |
| 12 | Fix a few wrong labels in a PDF figure without its source | minimal-fix | | Procedure |
| 13 | Check a figure against the paper | any | | Procedure |
| 14 | Make all figures of a paper look like one family | all | `figure_profile.json` | Example |
| 15 | Resize a figure for another venue, a poster or slides | any | `venues.json` | Example |

### 1. Method, architecture or pipeline figure

- **When:** your paper has a method section and needs its main diagram.
- **Give:** the paper draft or a method description. Add the codebase (config, model definition, training script) if layer counts, shapes, what is frozen or the order of operations matter. Add 1–3 figures whose look you like, and the venue.
- **Say:** "Draw the method figure for Section 3 of the attached paper. Nature Medicine, two columns. The contribution is the memory module."
- **You get:** `.pptx`, `.drawio`, PDF, SVG, PNG preview, greyscale preview, the script, the notation table, the review log.
- **Watch out:** it draws only what the notation table supports. If the paper does not say how many layers, the figure will not show a number until you point to the code. If the paper and the code disagree, it stops and asks you which one is right.

### 2. Redraw or restyle an existing figure

- **When:** you have a figure that is cluttered, off-brand or made in a hurry, and want it redone cleanly.
- **Give:** the old figure (image or PDF) **and** the paper. The old figure is read for content only; the paper decides the labels.
- **Say:** "Redraw Figure 2 in the style of the attached reference. Keep every block, fix the colours, make it fit 89 mm."
- **You get:** a new figure as native shapes, plus a list of every place where the old figure disagreed with the paper.
- **Watch out:** it does not trace a bitmap into shapes automatically; it rebuilds the figure from the content. Artwork inside the old figure (icons, organ drawings) comes back only if you give it as image files with a licence.

### 3. Figure 1 teaser

- **When:** the first figure must say in seconds what the paper does and why it matters.
- **Give:** the abstract and the one claim the reader should remember; any key result number with its source.
- **Say:** "Make a Figure 1 teaser: the input, our method as one block, and the headline result. One column."
- **Watch out:** a teaser tempts towards artwork. The skill keeps to boxes, real images and one result; illustrations must come from you.

### 4. Motivation figure

- **When:** you want to show what is wrong with the current approach and how your idea fixes it.
- **Give:** the failure of the existing approach in one sentence, and your idea in one sentence.
- **Say:** "Motivation figure: existing methods process frames independently and lose context; ours keeps a memory. Show both side by side."
- **You get:** the two approaches drawn with the same geometry, so the only visible difference is the one that matters.

### 5. Qualitative comparison

- **When:** you need to show real inputs and outputs: predictions against the reference, attention maps, generated samples, failure cases.
- **Give:** the image files at source resolution, the list of methods in the order of your tables, and how the cases were chosen (random, a rule such as the median Dice, or by hand).
- **Say:** "Qualitative grid: 4 cases × input, ground truth, 3 baselines, ours. Cases are the median by Dice. Add one failure case of ours. Zoom inset on the lesion."
- **Watch out:** it will not pick examples that flatter your method. If you ask it to select, it applies a stated rule and writes the rule in the caption. Patient images must be de-identified.

### 6. Result charts

- **When:** bars, lines, scatter plots, heatmaps, ablations, training curves, trade-offs, distributions.
- **Give:** the result files (CSV, JSON or logs), not a screenshot or a table typed from memory. Say which method is yours.
- **Say:** "Plot the ablation from `results.csv`: one row per removed component, dots for each of the five seeds, ours highlighted."
- **You get:** a Matplotlib script that reads your files, the chart as vector PDF and 300 dpi PNG, and a CSV of the plotted values. Defaults follow what separated kept from dropped published charts: direct labels instead of legends, no top or right spines, shared axes, one highlighted series.
- **Ready-made patterns:** paired differences, compute trade-off with a Pareto frontier, layered areas, annotated heatmap, trend plus dumbbell (`chart_demo.py`).
- **Watch out:** it refuses to read numbers off a picture. If a number has no file behind it, it is left out.

### 7. Clinical result charts

- **When:** results of a clinical or medical-imaging model across sites, datasets or time.
- **Give:** per-case predictions and labels per site or cohort, not only the summary numbers; per-run results for ablations.
- **Say:** "ROC per external site, titled Train: A → Test: B, with the spread over runs as a band and AUC in the legend."
- **Ready-made patterns** (`chart_clinical_demo.py`, measured from published clinical AI figures): ROC with a band across runs, highlight bars in small multiples (ours dark, comparators one colour), ablation dots with one dot per run, an ordered colour ramp, and a timeline ribbon of reference against predicted phases.
- **Watch out:** bands and intervals must come from your data. It does not make up a confidence interval for a single summary number. Other clinical charts (calibration, Bland–Altman, decision curves) are drawn from basic Matplotlib with the same style, without a bundled example.

### 8. Participant flow or data split

- **When:** a clinical or diagnostic paper must show who was screened, excluded, split and analysed (CONSORT-AI, STARD-AI, TRIPOD+AI, CLAIM).
- **Give:** the counts at every step and the reasons for exclusion, and which guideline applies.
- **Say:** "STARD flow diagram: 12,430 screened, exclusions by reason, patient-level split into train, validation, internal test, plus the external cohort."
- **You get:** a flow diagram where the counts add up; it checks the arithmetic and tells you where it does not.
- **Why it matters:** none of the 39 published participant flows in the library was good enough to keep. This figure is built from the reporting guidelines, not from published examples.

### 9. Clinical AI pipeline

- **When:** data, model and evaluation are separate concerns, and medical readers expect to see the cohorts, the reference standard and the intended use.
- **Give:** the same as case 1, plus the cohorts and the reference standard.
- **Starts from:** three tagged lanes (`example_medical_pipeline.py`) and a restrained theme (`med-nature`, `clin-*`) if you have no reference.

### 10. Video or time-series method

- **When:** your method works on frames, phases or events over time (surgical video, ECG, monitoring).
- **Give:** the temporal structure (clip, frame, phase) and the levels of the hierarchy.
- **You get:** nested timelines with zoom guides (`example_surgical_video.py`).

### 11. Overview or infographic with charts inside

- **When:** a graphical overview, a thesis chapter opener, a project summary or a poster panel that tells a story with numbers.
- **Give:** the story in 3–5 stages and the data files for each chart.
- **You get:** the diagram as native shapes with the charts placed inside as 600 dpi images, plus their vector PDFs. See `demo/infographic/`: it went through the full gate, three review rounds and a greyscale fix.
- **Watch out:** inside the `.pptx` and `.drawio` the charts are images. To restyle a chart, edit its script and rebuild.

### 12. Fix a few labels in a PDF figure

- **When:** the paper is nearly final, only a symbol or a number is wrong, and the source file is lost.
- **Give:** the PDF (or the figure as a vector PDF) and the exact changes.
- **Say:** "In Figure 3, change X_s to F_s everywhere and 0.87 to 0.89. Do not touch anything else."
- **You get:** the same figure with only those labels changed, and a pixel comparison proving that nothing else moved.
- **Watch out:** this is an edit of the PDF, not of the source. If the original font is not on the machine, the nearest font is used and named. If you have the source, it fixes the source instead.

### 13. Check a figure against the paper

- **When:** before submission, or when a co-author changed the text but not the figure.
- **Give:** the figure and the paper (and the code, if the figure shows implementation details).
- **Say:** "Check Figure 2 against the paper and the code. List every mismatch."
- **You get:** a list of mismatches in notation, names, numbers, order of operations and what is trained or frozen, each with its location. Nothing is redrawn unless you ask.

### 14. A consistent family of figures for one paper

- **When:** a paper has a method figure, a teaser and several charts, and they should look like they belong together.
- **How:** your answers are saved in `figure_profile.json` for the paper. The next figure needs a one-line confirmation, not a new round of questions. One theme drives both the diagrams and the charts (`themes.apply_to_charts`), so "ours" has the same colour everywhere.
- **Say:** "Use the same theme and profile as the method figure for the results charts."

### 15. Another venue, a poster, slides or a thesis

- **When:** the paper moves from a Nature-family journal to IEEE, from a journal to MICCAI or ICCV, or a figure goes on a poster or slide.
- **Say:** "Rebuild this figure for IEEE TMI, 3.5 in", "Make it fit MICCAI, 4.8 in, readable in greyscale" or "Poster version, 30 cm wide, smallest text 18 pt".
- **What changes:** width and text sizes follow the new venue, and the lint checks them. Charts adapt automatically; diagram text sizes are set in the script, and the skill adjusts them.
- **Watch out:** a Nature figure (5–7 pt) moved to IEEE (9–10 pt) has less room for text: expect shorter labels or fewer blocks, and the skill will say what it cut. For HTML or SVG diagrams for the web or documentation, the skill hands over to the diagram-design skill.

### Not a good fit

| You want | Why not | Instead |
| --- | --- | --- |
| Anatomy, devices, icons, 3D renders, cartoon artwork | It draws shapes, text, charts and your images only | Draw or license the artwork; let the skill lay it out |
| Numbers read off a screenshot or a PDF table | It never types numbers without a file behind them | Export the results as CSV or JSON |
| The best-looking examples picked for you | Cherry-picking is refused | Give a selection rule; it applies it and says so |
| A figure in one shot with no questions | The gate exists so the figure matches your taste | Say "use defaults and tell me what you assumed" |
| Tables | Not a table tool | Use LaTeX `booktabs` or your editor |
| Interactive or web diagrams | Output is for print | Hand over to the diagram-design skill (HTML and SVG) |

---

## 4. The quickest demo: two kinds of figure, same skill

The figures below were made with the skill, about the skill. They show the two kinds of figure it is most often asked for, side by side, in the same palette and at the same Nature size, so you can compare them:

| | **Infographic** (graphic) | **Method figure** |
| --- | --- | --- |
| Answers | *What happened, and what did the numbers show?* | *How does it work, step by step?* |
| Built from | Stages plus statistical charts | Blocks, labelled arrows and one zoomed inset, no charts |
| Colour means | Data: Nature or IEEE, kept or dropped | Roles: your decisions, built into the skill, what you receive |
| In a paper | Overview, graphical abstract, poster panel | The method section's main diagram |
| Use case (section 3) | 11 | 1 |

### Infographic: how the skill was made

This one went through the whole gate as a user would. The request was "an infographic of how this skill was made, in English, vivid, with statistical charts inside the one figure". The answers given were: Nature, schematic, no reference figure. From the options offered, the user picked a chevron-and-chart layout and a navy, coral and sand palette, then approved the plan. The skill then reviewed its own work in three rounds before showing it. Round 1 caught a wrong number (the old gate asked 13 questions, not about 20).

![How the paper-figures skill was made: infographic](../demo/infographic/build/figure_preview.png)

**a.** Figures reviewed per year, Nature Portfolio against IEEE. **b.** Keep rate by journal tier. **c.** Keep rate by colour scheme against the overall 13%. **d.** What separates kept charts from dropped ones. **e.** Four errors the skill found in itself, with their fixes. The charts are computed from `data/`; every number and its source is in `demo/infographic/build/notation_table.md`. Nature size: 7.2 in wide, Arial 5.7–7 pt, lint clean.

Rebuild it:

```bash
pip install -r skills/paper-figures/requirements.txt
cd demo/infographic
python charts.py charts                     # the four charts, PNG at 600 dpi and vector PDF
python ../../skills/paper-figures/scripts/build.py infographic.py build --width-in 7.2 --venue nature
```

`build/` then holds `figure.pptx` and `figure.drawio` to edit, `figure_preview.png`, `figure_gray.png` and `figure_lint.txt`. It also holds the delivery files every figure gets: `notation_table.md`, `review_log.md` (the three rounds) and `image_sources.md` ("none, schematic only"). With LibreOffice and Poppler installed, the same command also writes `figure.pdf` and `figure.svg`. On a Mac without them, the preview is drawn from the `.drawio`, as it was for the image above. The charts sit in the `.pptx` and `.drawio` as 600 dpi images; their vector PDFs are in `charts/`.

### Method figure: how a session runs

This one also went through the gate. The request was "remake the method figure". The answers: show options, Nature at 7.2 in, and emphasise asking first. From the options sheet (`demo/method/options_round2.png`: four layouts with the share of published method figures kept for each, plus three palettes), the user picked **an overview with a zoomed inset** and the **navy, coral and sand** palette, then approved the plan.

![How a paper-figures session runs: method figure](../demo/method/build/figure_preview.png)

**Top row.** You and your sources feed the five steps: **a** ask first, **b** ground the facts in a notation table, **c** pick the branch, **d** build, **e** review, then deliver. The arrows say what passes between steps. The dashed loop is the fix from review back to build.

**Inset.** Step **a**, the part this skill is built around: Round 1 asks at most four questions, Round 2 offers 3–5 options, and the plan waits for your yes. The style library and the venue rules feed it.

Every label is traced to `SKILL.md` in `demo/method/build/notation_table.md`. The review caught two labels that did not match it ("3 rounds" is really "2–3 rounds"; style cards first appear in round 1) and one alignment fault. The lint keeps one advisory note: 15 blocks against about 14 advised. The plan kept the inset whole rather than cut it.

```bash
cd demo/method
python ../../skills/paper-figures/scripts/build.py method_figure.py build --width-in 7.2 --venue nature
```

### The simple version

An earlier, diagram-only version of the infographic's story: chevron stage banners, one hue from light to dark for the ordered stages, and greys plus one accent on the two results.

![How the paper-figures skill was made](../demo/skill_story.png)

```bash
cd demo
python ../skills/paper-figures/scripts/build.py make_skill_story.py output --width-in 7.2 --venue nature
```

Its lint keeps one advisory note: 16 blocks, above the density budget of about 14.

**Or ask Claude** with the skill installed:

> Use paper-figures. Draw a Nature double-column overview of how this skill was made: collect, review, classify, teach, then a refine loop. Numbers are in data/figure_library/labels.csv. Use defaults and tell me what you assumed.

---

## 5. Installation

### The `.skill` file

`paper-figures.skill` is a zip archive in the format Claude uses for skills. Each [release](https://github.com/Linvyl/paper-figures/releases) carries one, built by the CI from `skills/paper-figures/`. To build it yourself:

```bash
python tools/package_skill.py          # validates SKILL.md, writes dist/paper-figures.skill
```

It holds one folder, `paper-figures/`, which contains:

- `SKILL.md`: instructions, with a header giving the name and the description that tells Claude when to use the skill;
- `references/`: detailed guides that Claude reads as needed;
- `scripts/`: Python tools;
- `assets/`: the theme gallery, a chart example sheet and the style libraries' labels (journal library and venue libraries).

The archive is about 1.7 MB.

### Claude app and claude.ai

1. Open **Settings → Capabilities** and make sure code execution and file creation are on. The skill runs Python to build figures.
2. In the **Skills** section, upload `paper-figures.skill`. Your plan or organisation must allow custom skills.
3. Start a new conversation and ask for a figure. The skill is chosen automatically from its description. You can also say "use the paper-figures skill".

### Claude Code

Pick one of three ways:

- **As a plugin, from this repository** (updates arrive with `/plugin update`):

  ```
  /plugin marketplace add Linvyl/paper-figures
  /plugin install paper-figures@paper-figures-marketplace
  ```

  Plugin skills carry the plugin's name, so the slash command is `/paper-figures:paper-figures`. Claude also picks the skill on its own from its description.
- **From claude.ai.** If you uploaded the skill on claude.ai, Claude Code on a computer signed in to the same account can pick it up without a separate install. Synced skills appear under `~/.claude/skills/synced/`.
- **As a personal skill.** Unzip the release file into your skills folder:

  ```bash
  mkdir -p ~/.claude/skills && unzip -o paper-figures.skill -d ~/.claude/skills/
  # the skill is now at ~/.claude/skills/paper-figures/SKILL.md
  ```

  Or unzip it into `.claude/skills/` inside a project to share it with that project only.

Use only one of the three, or Claude will see two copies of the skill.

- **Install the tools.** Unlike the Claude app, your computer has to provide them:

  ```bash
  pip install -r skills/paper-figures/requirements.txt             # or the copy inside your installed skill; matplotlib, numpy, python-pptx, lxml, Pillow, pymupdf
  brew install --cask libreoffice && brew install poppler          # macOS: PDF export and previews
  # Linux: apt install libreoffice poppler-utils   Windows: install LibreOffice and Poppler, add both to PATH
  ```

  Without LibreOffice and Poppler, you still get the `.pptx`, the `.drawio`, the lint report and every chart, but no diagram PDF, SVG or PNG preview. The build says so.

---

## 6. Input and output

### Input: what to give

| For | Give | Without it |
| --- | --- | --- |
| Any figure | One sentence on what the reader must take from it | It asks |
| Content | The paper or a method description; the codebase (config, model definition, training script) when the paper leaves details open | It asks once for the code. Without a source, it marks that part as schematic and lists its assumptions |
| Look | 1-3 figures you like, colours, dislikes, or a pick among style cards | Style cards from the library; never a silent default |
| Destination | Venue and column width | It offers MICCAI, ICCV, ICDAR, Nature, IEEE or other; until then, legibility defaults |
| Charts | Result files: CSV, JSON or logs | It will not read numbers off a picture or type them from memory |
| Qualitative figures | Image files at full resolution | |
| Images in diagrams | Your own images, or permission to search for openly licensed ones | Schematic |

### Output: what you receive

| You need | Files you receive |
| --- | --- |
| **Method, architecture, pipeline or framework figure** | `figure.pptx` (editable PowerPoint), `figure.drawio` (editable draw.io), `figure.pdf` (vector, cropped), `figure.svg`, `figure_preview.png` (300 dpi), `figure_gray.png`, and the script that made them |
| **Introduction or teaser figure (Figure 1)** | Same files |
| **Motivation figure** | Same files; the existing approach and yours drawn with the same geometry |
| **Qualitative figure** | Same files, built from your real images at full resolution |
| **Data chart** | A Python and Matplotlib script that reads your result files, the chart as PDF (vector) and PNG (300 dpi), and the table of plotted values as CSV |
| **Participant flow or data split** for clinical papers | Same files as a diagram, with counts in every box |
| **A small fix to an existing PDF figure** | The same figure with only the wrong labels changed |
| **A check of an existing figure** against the paper | A list of mismatches in notation, numbers and order of operations |

Every figure also comes with:

- the notation table: every symbol, name and number in the figure, where it comes from, and how certain it is;
- `figure_lint.txt`: the automatic checks;
- `review_log.md`: what the review rounds found and fixed, and what could not be checked;
- `image_sources.md`: source and licence of every image, or "none, schematic only".

The diagram files contain native shapes, not pictures: you can move a box or retype a label in PowerPoint or draw.io.

---

## 7. How a session runs

### Step 1: ask, and attach what you have

Say which figure you want. Attach whatever you have; the more you attach, the fewer questions follow:

- the paper draft, or a description of the method in your own words if there is no paper yet;
- the codebase, or at least the config, model definition and training script, so that layer counts, shapes and other numbers are right;
- one to three figures whose look you like (any paper, poster or your own work), or a journal name;
- for charts: the result files (CSV, JSON, logs), not a screenshot of a table;
- for qualitative figures: the image files at full resolution.

Example requests:

> Draw the method figure for the attached paper (Section 3). I like the colours of the first attached figure and the block style of the second. Two-column Nature Medicine paper.

> Vẽ figure method cho paper này, đăng IEEE TMI, chưa có hình mẫu, cho mình xem vài style.

> Plot the ablation from `results.csv`: one row per removed component, all five seeds.

> Check the attached figure against the paper and list anything inconsistent.

### Step 2: one round of questions

Claude asks at most four questions in one message, with buttons where the app supports them:

1. **What kind of figure, and the one thing a reader must take from it.** The kinds are offered as choices: method or architecture, teaser, motivation, qualitative, chart, dataset or study flow.
2. **What content you can share**: paper, description, codebase. It asks for the code once and does not insist.
3. **Your look**:
   - If you have references, it reads their colours and style and asks what you like in each.
   - If not, it shows **4–6 style cards** for your kind of figure, taken from the style library of your venue when there is one (MICCAI, ICCV, ICDAR), otherwise from the journal library. Each card gives the look, how often that look was kept in published figures, and example figures. Pick one, or mix: "colours of card 2, layout of card 4". It also asks what you dislike.
4. **Venue and images**:
   - Venue and column width, as choices: MICCAI, ICCV, ICDAR, Nature, IEEE or other. For another venue it uses the closest family's rules and says so.
   - Whether the figure needs real images: your own, open-licensed images it searches for, a schematic, or placeholders you confirm later. With no answer, it draws a schematic.

Font, text size, panel labels and width follow the venue, so it does not ask them one by one. It states them in the plan, and you can change any of them.

### Step 3: pick from 3–5 options

It draws 3–5 structurally different layouts quickly in one colour, then 3–5 colour and style versions of the one you pick. Every option has passed the automatic checks. You can mix: "layout 2 with the colours of option 4". A simple figure may need only one round of 3 options.

If you want something unusual, ask for **creative mode**. It asks for the message, the feeling, how bold to be, what must appear and what is forbidden, then offers 3 genuinely different directions.

At most two rounds of questions come before your first draft.

### Step 4: approve the plan

A few lines covering:

- kind of figure, layout and theme;
- font, text size and width;
- the blocks or panels, the image choice, and what is left out;
- the notation table;
- a numbered list of everything you asked for.

Correct anything here; it is the cheapest moment to do so. The final build is refused until the required answers are in.

### Step 5: Claude reviews its own work, then shows you

The first build never goes straight to you. Claude reviews it in two or three rounds:

1. **Correct?** Every label, symbol, number and unit against the notation table, the paper and the code. For an important figure, a separate reviewer that has not seen the build does this round.
2. **Readable and clean?** Lint at the venue's text limits, a look at the preview and the greyscale version, and a check for the faults that sank most published figures: overloaded, crude, clashing colours, monotonous.
3. **What you asked for?** Each item on your numbered list.

You receive the figure, the files listed in section 6, and a short table of what each round found and fixed.

### Step 6: refine

Say what to change, one thing at a time (section 8). It rebuilds, re-checks and says what changed. Your remarks about taste are saved in a small profile for the paper, so the next figure only needs a one-line confirmation.

---

## 8. Refining a result you are not happy with

### If the look is wrong

| Problem | What to say |
| --- | --- |
| Colours are off | "Use #1F4E79 and #E07A1F instead", or attach a figure whose colours you prefer |
| Too pale or too loud | "More vivid", or "Quieter: only the proposed module in colour" |
| Wrong overall style | "Show me the style cards again", or attach one more reference and say what to take from it |
| Too crowded | "Merge the two encoder blocks and drop the loss labels", or "Split into an overview and a detail figure" |
| Too plain | "Group the stages into titled columns", or "Use tinted bands per stage" (these structures are kept far more often in published figures than a plain row of boxes) |
| Text too small or too large | "Smallest text 7 pt at 89 mm". Larger than Nature's 7 pt is allowed: it does it and tells you the cost once |
| Wrong font | "Use Arial everywhere", or "Times to match the body" |
| Does not match the rest of the paper | "Use the same theme as the method figure" |

### If the content is wrong

| Problem | What to say |
| --- | --- |
| A label or symbol is wrong | "The feature map is F_s in the paper, not X_s" (the notation table and every occurrence are updated) |
| The order of steps is wrong | "Pooling comes before the projector; see Equation 4" |
| Something is missing or too detailed | "Add the temporal branch from Section 3.2", or "Show the decoder as one block" |
| It emphasises the wrong thing | "The contribution is the memory module. Put the accent there" |
| A number looks wrong | "Where does 0.87 come from?" It points to the file and line, or says it cannot be sourced |
| Trained and frozen parts are wrong | "The vision encoder is frozen; only the adapter is trained" |

### If a chart is wrong

- "Dots for each seed instead of bars of means."
- "Show a 95% interval, not the standard deviation."
- "Highlight our method; make the baselines grey."
- "Label the lines directly and remove the legend."
- "One small panel per dataset with a shared y axis."

### If a qualitative figure is wrong

- "Use the same crop for every method."
- "Add a zoomed inset on the lesion in every column."
- "Replace case 2 with a median case by Dice score, and add one failure case."

### Editing by hand

Open `figure.pptx` or `figure.drawio`, edit and export. If you want the change kept in future rebuilds, tell Claude what you changed so the script is updated too.

---

## 9. What the style libraries contribute, and what they do not

**What was collected:**

- 1,231 figures of every kind from open-access medical-AI papers: Nature-family 405, Scientific Reports 323, IEEE 503.
- 542 result charts from Nature Medicine and Nature Biomedical Engineering.
- All are CC BY.

**How it was labelled:** every figure was reviewed for quality and labelled along a tree of categories:

- figure type: 6 groups, 28 kinds;
- design style: 6 groups;
- layout: 6 groups;
- colour scheme: 7 groups;
- for charts, also chart kind (12 groups, 44 kinds) and chart style features (4 groups, 21 features).

**Inside the skill:**

- the labels and one-line lessons of the 228 kept figures;
- the counts for all 1,773 figures;
- the rules drawn from them;
- a lookup tool, `scripts/style_library.py`.

**What it changes in practice:**

- **Style cards** when you have no reference.
- **Colour.**
  - Two or three harmonious hues, or greys plus one accent, were kept in 16–29% of cases.
  - Saturated many-hue palettes were kept in 2% of cases, rainbow palettes never.
- **Layout of method figures.**
  - Titled columns, chevron stages, a/b/c panels and zoomed insets were kept in 28–50% of cases.
  - A plain chain of boxes was kept in 4–10%.
- **Charts.** These features separate kept charts from dropped ones:
  - balanced density;
  - top and right spines removed;
  - series labelled directly;
  - shared axes and legends;
  - the proposed method highlighted;
  - one hue from light to dark for ordered settings.

  These are now the chart defaults.
- **Review.** Round 2 checks the four faults behind most dropped figures: overloaded, crude, clashing colours, monotonous.

**What it does not do:**

- The skill does not contain the images. It works from text labels, lessons and colour values, so it cannot look at a library figure while drawing. If you have the library folder, it can show you example images with their credit line.
- Layouts are not yet reusable templates: the skill knows which structures work, but each figure is still drawn by its own script.
- The labels come from AI reviewers and have not yet been checked by a person. Treat the percentages as strong hints.
- The library covers medical AI only. Its IEEE part is mostly open-access journals; 97 figures are from IEEE Transactions.
- Font sizes cannot be measured from images. Measured sizes come from ten papers read closely.

You can query the library yourself:

```bash
cd skills/paper-figures/scripts
python style_library.py cards --type M --tier nature-flagship      # style cards: M method, C concept, Q qualitative, S study, D chart
python style_library.py rates --type M --dim layout                # keep rate of every layout of method figures
python style_library.py charts                                     # chart features: kept vs dropped
python style_library.py show F0010 C0439 --images DIR               # one figure and its credit line; DIR = a local copy of the library images
python style_library.py venue --venue miccai --category method      # one venue: rules, keep rates, measured text size, style cards, best examples
python style_library.py venue --venue all --category chart          # the three conferences pooled, for a venue without its own library
```

**The venue libraries (MICCAI, ICCV, ICDAR)** work the same way, with the changes listed in section 1b: every rate has its sample size and a 95% interval, a second reviewer measured agreement, polish and teaching value are judged separately, and printed text size is measured from the PDFs instead of guessed. They live in `assets/library/venue_figures.csv` (kept figures, with lessons and arXiv links), `assets/library/venue_stats.json` and `references/venue-findings.md`.

---

## 10. Venues

| | Nature portfolio | IEEE |
| --- | --- | --- |
| Width | 89 mm (1 column), 183 mm (2 columns) | 3.5 in (88.9 mm), 7.16 in (182 mm) |
| Font | Arial or Helvetica | Helvetica, Times New Roman, Arial, Cambria, Symbol |
| Text size | 5–7 pt (the skill builds 6–7 pt) | about 9–10 pt |
| Panel labels | **a**, **b**: 8 pt bold lower case | no rule; (a), (b) is usual |
| Also | no coloured text, gridlines, drop shadows or decorative icons | readable in greyscale; colour and shape together |

Conferences (checked 21 December 2026; details and sources in `references/venue-specs.md`):

| | MICCAI, ICDAR (Springer LNCS) | ICCV (CVF) |
| --- | --- | --- |
| Width | 12.2 cm text width (4.8 in); about 2.35 in for a half-width figure | 3.281 in (1 column), 6.875 in (2 columns) |
| Text size | at least 6 pt in print (the skill builds 7 pt) | close to the 10 pt body text; at least 6 pt (the skill builds 8 pt) |
| Also | printed in greyscale: readable without colour; line art at 800 dpi | colour fine; vector PDF |
| Learned from | 1,959 MICCAI and 1,139 ICDAR figures (section 1b) | 3,121 ICCV figures (section 1b) |

Any other venue: the skill uses the closest family (LNCS → MICCAI; CVPR, WACV → ICCV; ISBI → IEEE; NeurIPS, ICLR, ICML → generic with their column widths) and the pooled findings, and tells you so.

The journal rules were checked against the official guides on 17 December 2026. Your own choice wins over the venue; the skill tells you the cost once. Always check the guide of your exact journal.

---

## 11. Images and licences

The skill never puts an image of unknown licence into a final figure.

- **Your own images**: it asks where they come from, whether they are AI-generated, and whether they show patients (they must be de-identified).
- **Images it searches for**: used only if the licence allows reuse (CC BY, CC0, public domain), with a credit line written for you.
- **Placeholders**: marked "PLACEHOLDER, licence not confirmed" on the image itself, for drafts only.
- **Images under copyright**: kept out of the final figure. It tells you whose permission you need.

---

## 12. Themes

Thirteen bundled themes are available as a fallback:

- six general themes;
- four with palettes inspired by medical journals (`med-nature`, `med-nejm`, `med-lancet`, `med-jama`);
- three with colours measured from published clinical AI figures (`clin-green-cream`, `clin-teal-violet`, `clin-amber-navy`).

Say "show me the theme gallery" to see them all on the same sample diagram. A theme built from your references, or from a style card you picked, always takes priority.

---

## 13. Medical and clinical papers

Say that the paper is clinical, and name the journal and the reporting guideline if one applies (CONSORT-AI, STARD-AI, TRIPOD+AI, CLAIM). The skill then also:

- offers a participant flow diagram with counts and reasons for exclusion. Published ones are usually crude, and none of 39 in the library was kept, so it builds them from the reporting guidelines;
- shows the patient-level split, the external cohort and the reference standard;
- uses restrained colour on white, with perceptually uniform colour maps;
- checks that images carry no identifiers and that counts add up;
- draws anatomy only as simple schematics and does not generate anatomical images.

---

## 14. Limits

- Text widths in the lint are measured with the font files found on the machine, or estimated if none is found. Look at the preview as well.
- The `.drawio` file is checked by re-rendering it with a script; it is not opened in the draw.io application during the build.
- In Claude Code, diagram PDFs and SVGs need LibreOffice and Poppler (section 5). On a Mac without them, `build.py` still writes the PNG preview and the greyscale image, drawn from the `.drawio` by Quick Look.
- Tested here with Python 3.9 on macOS. `check_drawio.py` used syntax that only Python 3.12 accepts; fixed on 17 December 2026.
- Diagram types without a bundled example (sequence diagrams, swimlanes, Gantt charts and similar) are built from basic shapes.
- It asks before drawing. To skip the questions, say "use defaults and tell me what you assumed".
- The bundled example diagrams are drawn with text larger than Nature's 7 pt maximum. A figure built for Nature is sized to the venue; the examples are starting points.

---

## 15. Troubleshooting

| Symptom | Try |
| --- | --- |
| It drew without asking | "Ask me the questions first" |
| A different skill answered | Remove `paper-figures-share` and `paper-method-figure` from your skills |
| No PDF or preview in Claude Code | Install LibreOffice and Poppler (section 5) |
| The final build is refused | It is waiting for answers: venue, width, images, content source, look. Answer them, or say "use defaults" |
| Fonts look different in PowerPoint | The font is not installed locally. Ask for Arial, or install the font |
| A symbol renders oddly (hats, bars, subscripts) | Say which symbol and where |
| Diagram and chart colours differ | "Apply the same theme to the charts" |
| `[venue]` warnings about text above 7 pt | Expected if you asked for larger text; otherwise ask it to fit the venue |

---

## 16. Credits, licences and disclaimer

- Diagram-discipline rules are adapted from the diagram-design skill by Cathryn Lavery (MIT licence): https://github.com/cathrynlavery/diagram-design
- Medical journal palettes use colour values from the ggsci R package: https://github.com/nanxstats/ggsci
- One categorical palette is from ColorBrewer: https://colorbrewer2.org
- The style library describes CC BY figures from open-access articles. Every article is named and linked in `assets/library/kept_figures.csv`, and no image is included in the skill.
- The venue libraries describe figures of papers accepted at MICCAI, ICCV and ICDAR, read from the authors' arXiv versions. Every paper is linked on arXiv in `assets/library/venue_figures.csv`; no image and no caption is included.

Full notices are in `THIRD_PARTY.md` inside the skill.

**Licences**

- The code, the skill's text and the review labels in `data/` are MIT (`LICENSE`).
- The libraries contain **no figure from any paper**, and no caption. The one exception is the walkthrough demo (`demo/walkthrough/`), which shows Fig. 2 and X-ray images of CF-Seg (Mehta et al., MICCAI 2025, arXiv:2506.16213) under that paper's CC BY 4.0 licence, credited in `demo/walkthrough/README.md`; they are not covered by this repository's MIT licence. The 1,773 journal figures and the 6,219 conference figures were looked at, not copied. The labels describe them in our own words and name each article with its link.
- Figures you download with `figure_collector_kit/` stay under their own licence, mostly CC BY. Credit them as the licence asks, and check the caption: a CC BY article can contain an image that is "reproduced from" a source under a different licence.

**Trademarks**

- Nature, Scientific Reports and npj are trademarks of Springer Nature.
- IEEE is a trademark of the Institute of Electrical and Electronics Engineers.
- MICCAI, ICCV and ICDAR are the names of their conferences and organising societies; this project is not affiliated with them.
- NEJM, The Lancet and JAMA are trademarks of their owners.
- Claude is a trademark of Anthropic.

They are named only to say whose published rules or figures a setting refers to. This project is not affiliated with, endorsed or sponsored by any of them. Theme names such as `med-nejm` mean "palette inspired by", not "approved by".

**Disclaimer**

- The skill is provided as is, without warranty (`LICENSE`).
- Venue rules were copied from the official guides on the date stated and can change. Check your own journal's current guide before submission.
- You are responsible for the content and accuracy of your figures, and for the right to publish every image in them, including consent and de-identification for patient images.
- Nothing here is legal or medical advice.

---

## 17. Contributing

Adding a venue is mostly data: one entry in `skills/paper-figures/scripts/venues.json` and a section in `references/venue-specs.md`. New themes, examples and rules are welcome too. See `CONTRIBUTING.md`. Every pull request is checked by the CI: the skill is validated and packed, the chart self-test runs, every example and the infographic demo are built and must lint clean.

Licence: MIT (`LICENSE`). Third-party credits: `skills/paper-figures/THIRD_PARTY.md` and `data/README.md`.
