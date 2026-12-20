# Figure taxonomy used by the style library

The codes in `assets/library/kept_figures.csv` and `stats.json`, and the rubric the reviewers used to keep or drop a figure. `scripts/style_library.py` reads the code descriptions from this file. Codes are `group.subgroup`; a figure has one code per dimension (plus optional secondary type and layout), and any number of chart kinds and chart style features.

## 1. Verdict: keep or drop (judge as a designer who wants figures worth learning from)

`quality`: 1 to 5.
- 5 exemplary: polished, clear hierarchy, harmonious colour, a pattern worth copying.
- 4 good: clean and well made, small flaws.
- 3 acceptable: correct and readable but ordinary; keep only if it shows a pattern not common elsewhere.
- 2 weak: one clear problem below.
- 1 bad: several problems.

`keep`: true for quality 4-5, and for 3 only if it teaches something specific (say what in `lesson`). Otherwise false.

`drop_reasons` (any that apply, when keep is false):
- `crude` thô: default PowerPoint shapes, clip-art, misaligned boxes, uneven spacing, jagged or pixelated, default fonts mixed badly.
- `monotonous` đơn điệu: wall of identical boxes or plots, no visual hierarchy, nothing to look at.
- `clashing_colours` màu không hợp: garish saturated primaries fighting each other, rainbow without meaning, poor contrast.
- `overloaded` over/rối: too much text or too many elements, tiny unreadable labels, decoration that hides the message.
- `low_resolution` mờ, nhoè.
- `no_lesson` không có gì đáng học: plain default chart, generic flowchart, a table rendered as an image.
- `off_topic` not a scientific figure of medical AI work, or a photo/screenshot only.

`lesson`: one short phrase on what is worth learning (for keep), e.g. "chevron stages with soft pastel fills", "legend of symbol glyphs under the diagram".

### Venue collections (MICCAI, ICCV, ICDAR): two more judgements

- `craft`: 1 to 5, visual polish only: alignment, spacing, typography, colour harmony, line quality.
- `teaches`: true when the figure shows a pattern a designer could reuse, even if its polish is ordinary.
- `off_topic` there also covers crops that went wrong (a table fragment, a crop mixed with body text).

## 2. Figure type (`type`, `type_secondary`)

- M Method
  - `M.overview` whole system or framework at a glance
  - `M.architecture` network internals (layers, blocks, tensors)
  - `M.module` zoom on one component, loss or mechanism
  - `M.data_pipeline` data processing / preprocessing pipeline
  - `M.training` training or learning strategy (pre-training, fine-tuning, distillation, federated)
- S Study
  - `S.design` study design, cohorts, data sources
  - `S.flow` PRISMA, CONSORT, patient inclusion/exclusion flow
  - `S.dataset` dataset composition, examples, statistics of the data
  - `S.setup` hardware, device, sensors, experimental setup
  - `S.deployment` clinical workflow, user interface, deployment
- C Concept
  - `C.teaser` Figure 1 concept / graphical abstract / big-picture story
  - `C.motivation` the problem or gap illustrated
  - `C.taxonomy` conceptual map, review framework, categories
  - `C.comparison` our approach set against prior approaches side by side (a paradigm comparison, not results; venue collections)
- Q Qualitative
  - `Q.comparison` image grid of methods vs baselines
  - `Q.examples` example outputs or cases
  - `Q.explain` saliency, Grad-CAM, attention overlays on images
  - `Q.generated` synthetic images, generated reports or text
- D Data chart
  - `D.performance` bar/line/point comparison of metrics
  - `D.curves` ROC, PR, calibration, decision curves
  - `D.distribution` box, violin, histogram, density
  - `D.relationship` scatter, correlation, Bland-Altman
  - `D.survival` Kaplan-Meier, hazard
  - `D.matrix` heatmap, confusion matrix
  - `D.embedding` t-SNE, UMAP, PCA
  - `D.importance` SHAP / feature importance
  - `D.composite` many chart kinds in one multi-panel results figure
- T Other
  - `T.table` table rendered as a figure
  - `T.photo` photographs or screenshots only

## 3. Design style (`design`)

- flat (flat vector)
  - `flat.minimal` boxes and arrows, little colour, lots of white
  - `flat.iconic` flat diagram carried by an icon set
  - `flat.card` rounded cards with soft fills and shadows-free containers
- illus (illustrative)
  - `illus.scientific` BioRender-like anatomy, organs, cells, people, lab objects
  - `illus.3d` rendered 3D objects, isometric scenes
  - `illus.storytelling` a scene or narrative drawing that carries the message
- tech (technical schematic)
  - `tech.tensor` 3D cuboids / feature-map stacks, layer diagrams
  - `tech.notation` maths-heavy, symbols on the diagram
  - `tech.engineering` circuits, devices, CAD-like drawings
- data (data graphic)
  - `data.clean` publication-standard plots, light grid, restrained colour
  - `data.dense` many small plots, dashboard-like
- image (image-led)
  - `image.medical` medical images (CT, MRI, WSI, endoscopy) dominate
  - `image.photo` real photographs dominate
  - `image.natural` natural images or video frames from datasets dominate (venue collections)
  - `image.document` scanned pages, handwriting, forms, tables or text lines dominate (venue collections)
- `hybrid` illustration + schematic + charts combined in one figure

## 4. Layout (`layout`, plus optional `layout_secondary`)

- flow
  - `flow.lr` linear left to right
  - `flow.tb` linear top to bottom
  - `flow.chevron` chevron / arrow-shaped stage banners
  - `flow.snake` zigzag or wrapped rows
  - `flow.cycle` loop / circular process
- branch
  - `branch.parallel_merge` two or more parallel streams that fuse
  - `branch.fan_out` one hub to many outputs or tasks
  - `branch.fan_in` many inputs into one model
  - `branch.tree` decision tree / inclusion-exclusion flowchart
- struct
  - `struct.u_shape` encoder-decoder / U-shape
  - `struct.stacked_layers` stacked layer blocks
  - `struct.nested_zoom` main diagram with zoomed-in inset of a part
- comp (compartments)
  - `comp.columns` columns with headers (e.g. Data | Model | Evaluation)
  - `comp.rows` horizontal bands, one stage per band
  - `comp.panels_abc` multi-panel a/b/c composite on a grid
  - `comp.framed_sections` dashed or rounded containers grouping parts
- matrix
  - `matrix.image_grid` rows x columns of images
  - `matrix.small_multiples` repeated small plots
- single
  - `single.plot` one chart
  - `single.centered` one central element (illustration or model) with labels around

## 5. Colour (`colour`, plus `temperature` and `palette_note`)

- neutral
  - `neutral.grayscale` black, white, greys only
  - `neutral.accent` greys plus one accent hue
- mono
  - `mono.blue` shades of blue
  - `mono.other` shades of one other hue
- limited
  - `limited.duo` two harmonious hues (e.g. blue + orange)
  - `limited.trio` three harmonious hues
- multi
  - `multi.pastel` many soft light tints
  - `multi.muted` desaturated, sophisticated (typical Nature)
  - `multi.bold` saturated strong hues
  - `multi.rainbow` many unrelated hues
- tint
  - `tint.sections` coloured background fills mark sections
- cmap
  - `cmap.sequential` single-direction colormap (viridis, blues)
  - `cmap.diverging` two-sided colormap (RdBu)
- imagery
  - `imagery.histology` colour comes mainly from H&E / stained slides
  - `imagery.natural` colour comes mainly from natural photographs (venue collections)
  - `imagery.document` colour comes mainly from document scans: paper white, ink (venue collections)
  - `imagery.radiology` colour comes mainly from grey CT/MRI/X-ray

`temperature`: `warm`, `cool` or `balanced`.
`palette_note`: 2-4 words naming the main hues, e.g. "navy, coral, sand".

## 6. Chart detail (chart collection: results figures from Nat Med and Nat Biomed Eng)

Two extra fields for every figure that contains charts (leave as [] for figures with none).

`chart_kinds`: every chart kind present, most prominent first. Codes `group.kind`:
- bar: `bar.grouped`, `bar.stacked`, `bar.horizontal`, `bar.single`
- point: `point.dot` (dot / lollipop / Cleveland), `point.strip` (jittered points, swarm), `point.forest` (estimate + CI rows)
- line: `line.metric` (metric vs size / time / threshold), `line.training` (learning or loss curves), `line.timeseries`
- curve: `curve.roc`, `curve.pr`, `curve.calibration`, `curve.decision`, `curve.reader` (ROC with individual reader points)
- survival: `survival.km`, `survival.cumulative`
- dist: `dist.box`, `dist.violin`, `dist.histogram`, `dist.density`, `dist.ridgeline`, `dist.raincloud`
- rel: `rel.scatter`, `rel.regression`, `rel.bland_altman`, `rel.bubble`
- matrix: `matrix.heatmap`, `matrix.confusion`, `matrix.correlation`, `matrix.clustermap`
- emb: `emb.tsne_umap`
- xai: `xai.shap_beeswarm`, `xai.importance_bar`, `xai.attention_overlay`
- part: `part.pie_donut`, `part.waffle`, `part.sankey`, `part.upset_venn`
- other: `other.radar`, `other.map`, `other.table_plot`, `other.waterfall`, `other.network`

`chart_style`: every style feature that applies, from these hierarchical codes:
- axes: `axes.despined` (no top/right spines), `axes.boxed` (full frame), `axes.minimal` (no axis lines, ticks only), `axes.grid_light`, `axes.shared` (panels share axes / aligned scales)
- annot: `annot.direct_labels` (series named at line ends or on bars), `annot.legend_box`, `annot.legend_shared` (one legend for many panels), `annot.stat_brackets` (significance brackets / stars / P values), `annot.value_labels` (numbers on bars or cells), `annot.ci` (error bars, CI bands, shaded intervals), `annot.reference_line` (chance line, y=x, threshold)
- enc: `enc.highlight_one` (proposed method in a strong colour, others grey or light), `enc.categorical`, `enc.sequential_shade` (shades of one hue for an ordered variable), `enc.paired` (light/dark pairs, e.g. internal vs external), `enc.hatching`, `enc.marker_shape`
- density: `dens.sparse` (few marks, lots of air), `dens.balanced`, `dens.packed` (many small panels, tiny text)

Add these to the JSON line, e.g. `"chart_kinds": ["curve.roc", "bar.grouped"], "chart_style": ["axes.despined", "enc.highlight_one", "annot.ci"]`.
For charts, judge quality on: clear hierarchy (the main result pops out), restrained consistent colour across panels, readable labels, honest scales, no chart junk. A plain but clean default chart with nothing distinctive is `no_lesson`.
