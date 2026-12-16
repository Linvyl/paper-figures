# paper-figures

A Claude skill for making the figures of a research paper: method diagrams, the Figure 1 teaser, motivation figures, qualitative comparisons and data charts. It asks about your taste before it draws, follows the Nature and IEEE figure rules, keeps every symbol consistent with your paper, reviews its own work before showing it to you, and gives you files you can edit yourself.

Its style advice comes from a library of 1,773 published medical-AI figures from Nature-family and IEEE journals. Each figure was reviewed and labelled; 228 were kept as worth learning from.

This guide covers installation in Claude (app, web and Claude Code), what the skill produces, how a session runs, and how to refine a result. It replaces two earlier skills, `paper-figures-share` and `paper-method-figure`.

**Install in one step**

- **Claude app or claude.ai:** download `paper-figures.skill` from the [latest release](../../releases/latest) and upload it under Settings → Capabilities → Skills.
- **Claude Code:** `/plugin marketplace add Linvyl/paper-figures`, then `/plugin install paper-figures@paper-figures-marketplace`.

Details in section 4.

**In this repository**

| Path | What it is |
| --- | --- |
| `skills/paper-figures/` | **The skill**: `SKILL.md`, `references/`, `scripts/`, `assets/` |
| `.claude-plugin/` | Makes the repository a Claude Code plugin and marketplace |
| `tools/package_skill.py` | Validates the skill and packs it as `dist/paper-figures.skill` |
| `demo/` | Two figures of how this skill was made, built with the skill itself (section 3) |
| `data/` | The review labels of all 1,773 figures, without the images (`data/README.md`) |
| `figure_collector_kit/` | The scripts that collected, reviewed and summarised the library |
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

## 2. Strengths and weaknesses

| Strengths | Weaknesses |
| --- | --- |
| Asks for your taste first, in at most two rounds of questions, and shows 3-5 options | Each figure is still drawn by its own script with coordinates. Layouts are not yet reusable templates, so a new figure takes real work |
| Every label traced to the paper or the code (notation table with sources and confidence); never invents a number | It cannot see the 1,773 library figures while drawing. It learned rules and one-line lessons from them, not their geometry |
| Editable output: native shapes in `.pptx` and `.drawio`, vector PDF, chart scripts that read your files | No illustrations. It draws boxes, lines and your images, not anatomy, devices or icons |
| Nature and IEEE rules as data; the lint flags text below or above the venue's sizes | The style library's labels are AI judgements, not checked by a person; medical AI only; IEEE Transactions under-represented |
| Reviews its own figure in 2-3 rounds (correct, readable, what you asked) before showing it | The lint estimates text width when it cannot find the font file. It catches many layout faults, but not all: looking at the preview stays necessary |
| Defaults backed by counts: colour roles, grouped layouts, chart features that separate kept from dropped charts | In Claude Code you install Python packages, LibreOffice and Poppler yourself; without LibreOffice there is no diagram PDF |
| Image licences checked; schematic by default; placeholders labelled | Not yet tested with new users or on Windows; no evaluation set yet |
| Medical papers: participant flow with counts, patient-level split, reference standard, reporting guidelines | Asking questions costs a round trip. For a quick sketch, say "use defaults and tell me what you assumed" |

## 3. The quickest demo

Both figures below were made with the skill, about the skill.

### The infographic: a full session

This one went through the whole gate as a user would. The request was "an infographic of how this skill was made, in English, vivid, with statistical charts inside the one figure". The answers given were: Nature, schematic, no reference figure. From the options offered, the user picked a chevron-and-chart layout and a navy, coral and sand palette, then approved the plan. The skill then reviewed its own work in three rounds before showing it. Round 1 caught a wrong number (the old gate asked 13 questions, not about 20).

![How the paper-figures skill was made: infographic](demo/infographic/build/figure_preview.png)

**a.** Figures reviewed per year, Nature Portfolio against IEEE. **b.** Keep rate by journal tier. **c.** Keep rate by colour scheme against the overall 13%. **d.** What separates kept charts from dropped ones. **e.** Four errors the skill found in itself, with their fixes. The charts are computed from `data/`; every number and its source is in `demo/infographic/build/notation_table.md`. Nature size: 7.2 in wide, Arial 5.7–7 pt, lint clean.

Rebuild it:

```bash
pip install -r skills/paper-figures/requirements.txt
cd demo/infographic
python charts.py charts                     # the four charts, PNG at 600 dpi and vector PDF
python ../../skills/paper-figures/scripts/build.py infographic.py build --width-in 7.2 --venue nature
```

`build/` then holds `figure.pptx` and `figure.drawio` to edit, `figure_preview.png`, `figure_gray.png` and `figure_lint.txt`. It also holds the delivery files every figure gets: `notation_table.md`, `review_log.md` (the three rounds) and `image_sources.md` ("none, schematic only"). With LibreOffice and Poppler installed, the same command also writes `figure.pdf` and `figure.svg`. On a Mac without them, the preview is drawn from the `.drawio`, as it was for the image above. The charts sit in the `.pptx` and `.drawio` as 600 dpi images; their vector PDFs are in `charts/`.

### The simple version

An earlier, diagram-only figure of the same story: chevron stage banners, one hue from light to dark for the ordered stages, and greys plus one accent on the two results.

![How the paper-figures skill was made](demo/skill_story.png)

```bash
cd demo
python ../skills/paper-figures/scripts/build.py make_skill_story.py output --width-in 7.2 --venue nature
```

Its lint keeps one advisory note: 16 blocks, above the density budget of about 14.

**Or ask Claude** with the skill installed:

> Use paper-figures. Draw a Nature double-column overview of how this skill was made: collect, review, classify, teach, then a refine loop. Numbers are in data/figure_library/labels.csv. Use defaults and tell me what you assumed.

---

## 4. Installation

### The `.skill` file

`paper-figures.skill` is a zip archive in the format Claude uses for skills. Each [release](../../releases) carries one, built by the CI from `skills/paper-figures/`. To build it yourself:

```bash
python tools/package_skill.py          # validates SKILL.md, writes dist/paper-figures.skill
```

It holds one folder, `paper-figures/`, which contains:

- `SKILL.md`: instructions, with a header giving the name and the description that tells Claude when to use the skill;
- `references/`: detailed guides that Claude reads as needed;
- `scripts/`: Python tools;
- `assets/`: the theme gallery, a chart example sheet and the style library's labels.

The archive is about 1.7 MB.

### Claude app and claude.ai

1. Open **Settings → Capabilities** and make sure code execution and file creation are on. The skill runs Python to build figures.
2. In the **Skills** section, upload `paper-figures.skill`. Your plan or organisation must allow custom skills.
3. **Remove or turn off `paper-figures-share` and `paper-method-figure`** if you installed them before. Otherwise more than one skill may respond to "draw the method figure".
4. Start a new conversation and ask for a figure. The skill is chosen automatically from its description. You can also say "use the paper-figures skill".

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

## 5. Input and output

### Input: what to give

| For | Give | Without it |
| --- | --- | --- |
| Any figure | One sentence on what the reader must take from it | It asks |
| Content | The paper or a method description; the codebase (config, model definition, training script) when the paper leaves details open | It asks once for the code. Without a source, it marks that part as schematic and lists its assumptions |
| Look | 1-3 figures you like, colours, dislikes, or a pick among style cards | Style cards from the library; never a silent default |
| Destination | Venue and column width | It suggests Nature or IEEE; until then, legibility defaults |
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

## 6. How a session runs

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

1. **What the figure is and the one thing a reader must take from it.**
2. **What content you can share**: paper, description, codebase. It asks for the code once and does not insist.
3. **Your look**:
   - If you have references, it reads their colours and style and asks what you like in each.
   - If not, it shows **4–6 style cards** for your kind of figure, taken from the style library. Each card gives the look, how often that look was kept in published figures, and example figures. Pick one, or mix: "colours of card 2, layout of card 4". It also asks what you dislike.
4. **Venue and images**:
   - Journal and column width. If you have not chosen, it suggests Nature or IEEE.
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

You receive the figure, the files listed in section 5, and a short table of what each round found and fixed.

### Step 6: refine

Say what to change, one thing at a time (section 7). It rebuilds, re-checks and says what changed. Your remarks about taste are saved in a small profile for the paper, so the next figure only needs a one-line confirmation.

---

## 7. Refining a result you are not happy with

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

## 8. What the style library contributes, and what it does not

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
```

---

## 9. Venues

| | Nature portfolio | IEEE |
| --- | --- | --- |
| Width | 89 mm (1 column), 183 mm (2 columns) | 3.5 in (88.9 mm), 7.16 in (182 mm) |
| Font | Arial or Helvetica | Helvetica, Times New Roman, Arial, Cambria, Symbol |
| Text size | 5–7 pt (the skill builds 6–7 pt) | about 9–10 pt |
| Panel labels | **a**, **b**: 8 pt bold lower case | no rule; (a), (b) is usual |
| Also | no coloured text, gridlines, drop shadows or decorative icons | readable in greyscale; colour and shape together |

These were checked against the official guides on 17 December 2026. Your own choice wins over the venue; the skill tells you the cost once. Always check the guide of your exact journal.

---

## 10. Images and licences

The skill never puts an image of unknown licence into a final figure.

- **Your own images**: it asks where they come from, whether they are AI-generated, and whether they show patients (they must be de-identified).
- **Images it searches for**: used only if the licence allows reuse (CC BY, CC0, public domain), with a credit line written for you.
- **Placeholders**: marked "PLACEHOLDER, licence not confirmed" on the image itself, for drafts only.
- **Images under copyright**: kept out of the final figure. It tells you whose permission you need.

---

## 11. Themes

Thirteen bundled themes are available as a fallback:

- six general themes;
- four with palettes inspired by medical journals (`med-nature`, `med-nejm`, `med-lancet`, `med-jama`);
- three with colours measured from published clinical AI figures (`clin-green-cream`, `clin-teal-violet`, `clin-amber-navy`).

Say "show me the theme gallery" to see them all on the same sample diagram. A theme built from your references, or from a style card you picked, always takes priority.

---

## 12. Medical and clinical papers

Say that the paper is clinical, and name the journal and the reporting guideline if one applies (CONSORT-AI, STARD-AI, TRIPOD+AI, CLAIM). The skill then also:

- offers a participant flow diagram with counts and reasons for exclusion. Published ones are usually crude, and none of 39 in the library was kept, so it builds them from the reporting guidelines;
- shows the patient-level split, the external cohort and the reference standard;
- uses restrained colour on white, with perceptually uniform colour maps;
- checks that images carry no identifiers and that counts add up;
- draws anatomy only as simple schematics and does not generate anatomical images.

---

## 13. Limits

- Text widths in the lint are measured with the font files found on the machine, or estimated if none is found. Look at the preview as well.
- The `.drawio` file is checked by re-rendering it with a script; it is not opened in the draw.io application during the build.
- In Claude Code, diagram PDFs and SVGs need LibreOffice and Poppler (section 4). On a Mac without them, `build.py` still writes the PNG preview and the greyscale image, drawn from the `.drawio` by Quick Look.
- Tested here with Python 3.9 on macOS. `check_drawio.py` used syntax that only Python 3.12 accepts; fixed on 17 December 2026.
- Diagram types without a bundled example (sequence diagrams, swimlanes, Gantt charts and similar) are built from basic shapes.
- It asks before drawing. To skip the questions, say "use defaults and tell me what you assumed".
- The bundled example diagrams are drawn with text larger than Nature's 7 pt maximum. A figure built for Nature is sized to the venue; the examples are starting points.

---

## 14. Troubleshooting

| Symptom | Try |
| --- | --- |
| It drew without asking | "Ask me the questions first" |
| A different skill answered | Remove `paper-figures-share` and `paper-method-figure` from your skills |
| No PDF or preview in Claude Code | Install LibreOffice and Poppler (section 4) |
| The final build is refused | It is waiting for answers: venue, width, images, content source, look. Answer them, or say "use defaults" |
| Fonts look different in PowerPoint | The font is not installed locally. Ask for Arial, or install the font |
| A symbol renders oddly (hats, bars, subscripts) | Say which symbol and where |
| Diagram and chart colours differ | "Apply the same theme to the charts" |
| `[venue]` warnings about text above 7 pt | Expected if you asked for larger text; otherwise ask it to fit the venue |

---

## 15. Credits

- Diagram-discipline rules are adapted from the diagram-design skill by Cathryn Lavery (MIT licence): https://github.com/cathrynlavery/diagram-design
- Medical journal palettes use colour values from the ggsci R package: https://github.com/nanxstats/ggsci
- One categorical palette is from ColorBrewer: https://colorbrewer2.org
- The style library describes CC BY figures from open-access articles. Every article is named and linked in `assets/library/kept_figures.csv`, and no image is included in the skill.

Full notices are in `THIRD_PARTY.md` inside the skill.

---

## 16. Contributing

Adding a venue is mostly data: one entry in `skills/paper-figures/scripts/venues.json` and a section in `references/venue-specs.md`. New themes, examples and rules are welcome too. See `CONTRIBUTING.md`. Every pull request is checked by the CI: the skill is validated and packed, the chart self-test runs, every example and the infographic demo are built and must lint clean.

Licence: MIT (`LICENSE`). Third-party credits: `skills/paper-figures/THIRD_PARTY.md` and `data/README.md`.
