# Ask first: the gate before any figure

No figure is drawn, restyled or planned in detail until this gate is passed. The look belongs to the user. It does not belong to this skill, its author, the bundled themes, the style library or your own taste.

## The rule

1. **Always ask.** At the start of every new figure, check what the user has already said (this conversation, their saved preferences, `python scripts/style_profile.py show figure_profile.json`). Ask what is still unanswered.
2. **Never fill a gap with a guess.** A missing answer is a question, not a default.
3. **Confirm what you already have** in one line ("Using your theme X, Nature, 183 mm, schematic images: still right?") instead of asking again.
4. **At most two rounds of questions before the user sees a first draft.** Twenty questions one after another tire the user before any figure exists. Bundle them as below.
5. **Ask again when the kind of figure changes.** An answer for the method figure does not settle the charts: confirm it carries over.

Use the question tool with tappable choices when one is available; otherwise ask in plain text, all questions in one message, numbered. Every question offers a "follow the venue / you suggest" choice.

## Round 1: one message, at most four questions

| # | Ask | Choices to offer | Saved as |
| --- | --- | --- | --- |
| 1 | **Which kind of figure, and what must a reader take from it?** "Bạn muốn tạo figure thể loại nào?" | teaser (Figure 1), motivation, method / pipeline, architecture, qualitative comparison, chart (results, ablation), dataset / samples, participant flow, fix an existing figure; plus one sentence for the message | `kind`, `criteria` |
| 2 | **What can you share about the content?** "Send whatever you have: (1) the paper or a method description, (2) if there is no paper yet, describe the method in words, (3) the codebase if possible: the repository, or at least the config, model definition and training script, so the numbers in the figure are right." | paper + code, paper only, description, nothing more | `content_source` |
| 3 | **Do you already have a look in mind?** "Drop in anything you like: example figures, images, a journal or paper name, a folder of references." | I have references; show me style cards; you decide (gives more options in round 2); plus "anything to avoid?" | `references`, `likes`, `avoid` |
| 4 | **Which venue do you aim for, and images?** "Bạn aim venue nào?" | MICCAI, ICCV (or CVPR, WACV), ICDAR, Nature portfolio, IEEE journal, other (name it); one or two columns; and real images: own, search for open-licensed ones, schematic, or placeholders (`image-sourcing.md`) | `venue`, `width_in`, `images` |

**Venues with their own branch.** MICCAI, ICCV and ICDAR each have a library of reviewed figures from their own papers (`venue-findings.md`): rules from the official author kit, printed text sizes measured in published PDFs, and per kind of figure what reviewers kept, with keep rates and how many figures each rate rests on. Nature and IEEE have the medical-AI library (`figure-library-findings.md`). Use the venue's own findings for that venue's options and cards:

```bash
python scripts/style_library.py venue --venue miccai --category method       # kept looks, layouts, colours, measured sizes
python scripts/style_library.py venue --venue iccv --category qualitative --examples 6
```

**A venue or kind of figure not in the list.** Do not refuse and do not pretend there is data for it. Use the closest family for the rules (a Springer LNCS venue such as ECCV, MICCAI workshops or ICDAR workshops follows `miccai`/`icdar`; CVPR, WACV and BMVC follow `iccv`; ACM, Elsevier and most journals follow `generic` plus the journal's own guide, which the user or you read first), and the general findings across all venues (`style_library.py venue --venue all --category ...`). Say in one line which rules and which findings you used, and that the venue's own guide wins.

Ask for the codebase once, with the reason, and do not insist. "No" or "not now" is an answer.

**When the user has no reference** (question 3), show 4-6 style cards for the kind of figure they need, from the style library of the venue they aim for (above), or for Nature and IEEE:

```bash
python scripts/style_library.py cards --type M --tier nature-flagship    # M, C, Q, S or D; tier from the venue
```

One line per card: the look, how often that look was kept in published figures, the usual layouts. Show example images only if the user has the library folder, with the credit line. The user picks or mixes; build the theme from the card (`themes.custom(...)`). See `figure-library-findings.md`.

**When the user has references**: read colour and style from them (`palette_from_image.py`), and ask what they like in each one: colours, layout, block style, density, font. With several references that differ, ask which one wins for colour and which for shape.

## Round 2: the options

Draw **3 to 5 options** and let the user pick. Change one dimension at a time and keep the content the same:

- First the layout: 3-5 structurally different layouts drawn quickly in one neutral colour. Start from the layouts the library keeps most often for this kind of figure (`figure-library-findings.md`), not from a plain chain of boxes.
- Then colour and style on the chosen layout: 3-5 options.
- Show them as one numbered sheet, with one line each: how it differs, when it fits, its cost.
- The user may mix ("layout 2, colours of 4").
- Every option passes the lint before it is shown.
- A simple figure or a user who already gave a full reference may skip to one round of 3 options.

"You choose" gets these options, never a silent default.

**Creative mode.** When the user wants an unusual figure, ask for the frame first: the message in five seconds; the feeling (minimal, technical, illustrated, warm, cool); how bold (journal-safe or unlike the rest); what must appear; what is forbidden; hard limits (venue, width, greyscale). Then offer 3 directions that differ in structure and visual metaphor, with the reason for each, not 3 colour variants. Free in layout, metaphor and rhythm; never free with notation, numbers or the order of steps.

## Details that come from the venue, confirmed in the plan

Font, text size, panel labels, width and greyscale safety follow the venue (`venue-specs.md`). Do not ask them one by one: state them in the plan and let the user change any. Four things users often want different from the venue: **colour theme, layout, text size, font**. Their choice wins; say the cost once (`venue-specs.md`, last section) and save it (`text_pt`, `font`).

## The plan, then a yes

Before the real build, one short message: kind of figure, layout, theme, font and text size, width, the blocks or panels, the image choice, what is left out. Add the notation table and the **numbered list of the user's criteria** (everything they asked for), which review round 3 checks (`self-review.md`). Wait for a yes.

Save everything: `python scripts/style_profile.py save figure_profile.json venue=nature width_in=7.2 images=schematic ...`; `missing` lists what is still unanswered. `build.py --final` refuses while required answers are missing.

## Turning the answers into a theme

1. From a reference image: `python scripts/palette_from_image.py reference.png --out my_theme.json`. From typed colours or a style card: `themes.custom(...)`. With no reference, show palettes to pick from: `python scripts/palettes.py sheet palettes.png --mood muted` (moods: pastel, muted, cool, warm, earth, dark, vivid; add `--grey-safe` for venues printed in black and white), then `python scripts/palettes.py theme CODE --json my_theme.json`. A strong way to show colour options is the same draft in three or four palettes side by side.
2. Set what a palette cannot carry: `lw_block`, `lw_frame`, `radius`, `dash_frames`, `font`, and how many fills are used at full saturation.
3. Preview: `python scripts/build.py scripts/theme_gallery.py OUT_DIR my_theme.json`. Show it. Change it until the user says it is right.

Take style from a reference, never content: do not reproduce another paper's figure, layout or artwork, including the figures in the style library.

## Order of precedence

1. What the user says or drops in during this conversation.
2. What this user stated earlier: saved preferences, `figure_profile.json`, figures of the same paper they approved.
3. Requirements of the venue.
4. A style card or bundled theme the user picked.
5. The default theme, only when nobody can answer.

## When nobody can answer

A scheduled or unattended run: do not stall. Use what the user stated before; for the rest, the venue's requirements, the default theme and **a schematic for images**; build with `--final --unattended`; still do every review round; record `source=default-unattended`; and say at the top of the result which choices were defaults and which content is an assumption.

## When the user's choice costs legibility

Do what they asked, and tell them the cost once: pale pastels fade in print, text under 6 pt cannot be read, red against green fails for colour-blind readers. Offer the smallest change that fixes it. It is their figure.

## What never depends on taste

Notation, numbers, counts, units, the order of operations and what is trained or frozen come from the paper and the code (SKILL.md section 2). Taste decides how a fact looks, never what the fact is.
