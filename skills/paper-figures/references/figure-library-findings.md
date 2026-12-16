# What 1,773 published figures show: the style library

Read this when offering style cards (no reference from the user), when choosing a layout or a colour scheme, and in review round 2. The user's own references and taste still come first.

## What the library is

- **1,231 figures of every kind** from open-access medical-AI papers (keywords in title or abstract) in Nature-family journals (405), Scientific Reports (323) and IEEE journals (503), 2022-2026 (over half from 2026).
- **542 chart figures** from Nature Medicine (464) and Nature Biomedical Engineering (78), collected to study results figures.
- All CC BY. Collected from the PMC open-access dataset with `figure_collector_kit`; reviewed by eye on contact sheets and labelled by figure type, design, layout, colour, and for charts by chart kind and chart style (`figure-taxonomy.md`).
- **228 were kept** as worth learning from (quality 4-5, or 3 with a specific lesson). Labels and lessons ship in `assets/library/kept_figures.csv`; counts in `assets/library/stats.json`; query both with `scripts/style_library.py`. The images stay outside the skill.

**Limits.** Medical AI only, mostly recent papers. The IEEE part is mostly open-access journals (IEEE Access, J Transl Eng Health Med, Open J Eng Med Biol); only 97 figures come from IEEE Transactions. Labels were given by AI reviewers and are not yet calibrated against a person: treat a keep rate as a strong hint, a difference of a few points as noise. Font sizes and block counts cannot be measured from raster images; `clinical-ai-figure-patterns.md` has sizes measured from vector PDFs.

## Journal tier matters

| Tier | Reviewed | Kept | Keep rate |
| --- | --- | --- | --- |
| Nature flagship (Nat Med, Nat Biomed Eng, Nat Mach Intell, Nat Methods) | 610 | 95 | 16% |
| Nature portfolio (Nat Commun, npj Digit Med, Commun Med) | 337 | 53 | 16% |
| IEEE Transactions | 97 | 22 | 23% |
| Scientific Reports | 323 | 37 | 11% |
| Other IEEE journals | 406 | 21 | 5% |

The flagship row includes the 542-figure chart collection, which was judged on charts alone; in the main library, Nature flagship figures were kept at 28%. Draw style cards from Nature flagship and IEEE Transactions first.

## Design and colour: what was kept

| Design | Kept / reviewed | | Colour | Kept / reviewed |
| --- | --- | --- | --- | --- |
| `illus.scientific` (anatomy, cells, people, BioRender-like) | 8/12 (67%) | | `limited.trio` | 28/98 (29%) |
| `flat.card` (rounded cards, soft fills) | 16/33 (48%) | | `tint.sections` (tinted backgrounds mark sections) | 11/34 (32%) |
| `hybrid` (schematic + illustration + charts) | 50/198 (25%) | | `neutral.accent` (greys + one accent) | 38/154 (25%) |
| `flat.iconic`, `tech.tensor`, `tech.notation` | 19-20% | | `multi.muted` | 26/114 (23%) |
| `data.clean` | 78/661 (12%) | | `multi.pastel` | 24/132 (18%) |
| `flat.minimal` (plain boxes and arrows) | 18/250 (7%) | | `limited.duo` | 44/280 (16%) |
| `data.dense` (dashboard of tiny plots) | 12/319 (4%) | | `neutral.grayscale` | 4/115 (3%) |
| `image.photo` | 1/29 (3%) | | `multi.bold` (saturated strong hues) | 6/324 (2%) |
| | | | `multi.rainbow` (many unrelated hues) | 0/136 (0%) |

What this supports, as defaults inside whatever theme the user picks:

- **Colour by role, few hues.** Two or three harmonious hues, or greys plus one accent, are kept 8-15 times as often as saturated many-hue palettes (16-29% against 0-2%). This is the measured case for `diagram-discipline.md` section 2 and the focal rule.
- **Tinted sections beat outlined boxes.** A pale background per stage, or soft rounded cards, outperforms plain black-outlined boxes on white (`flat.minimal` 7%).
- **Plain is not the same as clean.** Greyscale-only and plain box-and-arrow figures were dropped as "nothing to learn" far more often than they were kept. Restraint needs one deliberate accent or a tint structure.
- **Illustration earns its place** when it is scientific (anatomy, organs, devices) and sits next to the schematic; generic icons do not (`flat.iconic` 20%).

## Layout of method figures

| Layout | Kept / reviewed |
| --- | --- |
| `flow.chevron` (arrow-shaped stage banners) | 3/6 (50%) |
| `struct.nested_zoom` (diagram with a zoomed inset) | 3/10 (30%) |
| `comp.panels_abc` (a, b, c panels on a grid) | 13/45 (29%) |
| `flow.cycle` | 2/7 (29%) |
| `comp.columns` (titled columns: data, model, evaluation) | 11/40 (28%) |
| `flow.snake` (wrapped rows) | 4/19 (21%) |
| `struct.u_shape` (encoder-decoder) | 3/15 (20%) |
| `comp.rows` (one stage per band) | 9/52 (17%) |
| `comp.framed_sections` | 7/43 (16%) |
| `flow.lr` (one plain row left to right) | 7/69 (10%) |
| `branch.parallel_merge` | 1/14 (7%) |
| `flow.tb` (one plain column top to bottom) | 2/46 (4%) |

A single plain chain of boxes is the most common method layout and one of the least kept. Group the chain: titled columns, bands, chevron stages, or a/b/c panels with an overview and a zoom. Offer these structures first in round 1 of the options (`intake-ask-first.md`).

## Kinds of figure

Concept figures (teaser 33%, taxonomy 38%, motivation 29%) and method overviews (19%) were kept most often. Results figures were kept least: curves 6%, multi-chart composites 7%, survival 7%, performance comparisons 11%. Participant-flow diagrams (`S.flow`, 0 of 39) and tables drawn as figures (0 of 11) were never kept: they are needed, but the published ones are crude. Build participant flows carefully from `medical-figures.md`; do not imitate the typical one.

## Charts: what separates kept from dropped

From the 542-figure chart collection (`python scripts/style_library.py charts`):

| Feature | Share of kept | Share of dropped | Default in this skill |
| --- | --- | --- | --- |
| balanced density | 67% | 18% | yes; split a packed figure |
| many tiny panels (`dens.packed`) | 16% | 48% | flag in review round 2 |
| full box frame on every axis | 21% | 54% | no: remove top and right spines |
| despined axes | 46% | 21% | yes |
| series named directly on the line or bar | 32% | 4% | yes when there are few series |
| boxed legend | 19% | 21% | only when direct labels do not fit |
| one legend for all panels | 20% | 3% | yes for small multiples |
| shared axes across panels | 21% | 0% | yes when panels are compared |
| proposed method highlighted, others grey | 16% | 2% | yes for method comparisons |
| one hue light to dark for an ordered setting | 24% | 3% | yes (shots, dose, year, size) |
| light/dark pairs for paired data | 15% | 2% | yes (internal/external, before/after) |
| reference line (chance, y = x, threshold) | 37% | 20% | yes when it has a meaning |

Chart kinds: ridgelines, raincloud plots, bubble charts and radar charts were rare but usually kept; grouped bars (7%), Kaplan-Meier curves (9%) and ROC curves (12%) were common and usually plain. These three need the most care: highlight the proposed method, label curves directly, share axes across sites, and put the AUC with its interval in the label.

## Style cards for a user with no reference

```bash
python scripts/style_library.py cards --type M --tier nature-flagship   # M method, C concept, Q qualitative, S study, D chart
python scripts/style_library.py show F0010 F0120 --images LIBRARY_DIR   # examples, with credit lines
```

Each card is a design and colour combination that was kept, with the evidence (how often that design and that colour were kept), the usual layouts, and up to three example figures with their lesson. Offer 4-6 cards in one message, a line each, and let the user pick or mix ("colours of card 2, layout of card 4"). Then build the theme with `themes.custom(...)` from the card's palette and roles; do not copy the example figures.

Showing example images: only if the user has the library folder (`--images`), only with the credit line `show` prints, and never a figure marked `third_party`.

## Exemplars rated 5

Method and concept: F1206, F0007, F0393, F1165, F0010, F0206, F0593, F0596, F1203, F0932. Charts: C0226, C0243, C0043, C0092, C0041, C0439, C0221, C0383. Read their lessons with `style_library.py show`.
