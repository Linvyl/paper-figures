# Third-party credits

## diagram-design

`references/diagram-discipline.md` adapts ideas from the diagram-design skill (https://github.com/cathrynlavery/diagram-design), read at commit f2013f5 on 16 December 2026: asking about style before the first diagram, colour as named roles, the focal rule, the remove test, the complexity budget, the connector rules, stating the plan before drawing, and the list of machine-made tells. The text here is rewritten; no file of diagram-design is included in this skill.

diagram-design is distributed under the MIT License:

Copyright (c) 2025 Cathryn Lavery

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## ggsci

The colour values of the `med-nature`, `med-nejm`, `med-lancet` and `med-jama` themes are those of the journal-inspired palettes in the ggsci R package by Nan Xiao (https://github.com/nanxstats/ggsci), which is distributed under the GNU GPL (version 3 or later). Only the hexadecimal colour values are used; no code, documentation or other material of ggsci is included. The theme names describe the journal whose figures inspired each palette; the themes are not made, endorsed or approved by those journals or their publishers.

## ColorBrewer

The categorical colours of `clin-teal-violet` are from the ColorBrewer Set2 palette (https://colorbrewer2.org), by Cynthia Brewer and Mark Harrower, distributed under the Apache License 2.0.

This product includes color specifications and designs developed by Cynthia Brewer (http://colorbrewer.org/).

## Published papers read for figure patterns

`references/clinical-ai-figure-patterns.md` and the `clin-green-cream`, `clin-teal-violet` and `clin-amber-navy` themes describe what the figures of ten published papers have in common (EVLF-FM, SAIS, Halsted, SurgFormer and others named in that file): layout ideas in our own words, font sizes and fill colours measured from the PDFs. No figure, drawing or text of those papers is reproduced, and no figure is redrawn from them. The skill is told to take style from a reference, never content.

## Style library (assets/library)

`kept_figures.csv` and `stats.json` hold labels and counts that describe 1,773 figures from open-access articles published under the Creative Commons Attribution licence (CC BY) in Nature-family and IEEE journals, found through Europe PMC and taken from the PMC open-access dataset. Each row names the article, journal, year and link, so every figure it describes is attributed. No figure image is included in this skill; the labels, lessons and colour values are this skill's own observations. When a figure is shown to a user, `style_library.py show` prints the credit line to go with it.

## Reference palettes (assets/library/palettes.json)

The four-colour palettes come from Color Hunt (https://colorhunt.co), a collection of palettes hand-picked by Gal Shir and liked by its users. Only the hex codes, the like count and the link to each palette's page are stored, and only palettes that pass this skill's figure checks are kept. A combination of colour codes is not a creative work, but the selection is Color Hunt's: credit it when you use one ("palette from Color Hunt, colorhunt.co/palette/…"). This project is not affiliated with Color Hunt.

## Trademarks

Nature, Nature Medicine, Nature Biomedical Engineering, Scientific Reports and npj are trademarks of Springer Nature. IEEE is a trademark of the Institute of Electrical and Electronics Engineers. NEJM, The Lancet and JAMA are trademarks of their owners. Claude is a trademark of Anthropic. These names are used only to say which venue's published rules or figures a setting refers to. This project is not affiliated with, endorsed or sponsored by any of them.

## Own code

`scripts/research_figures.py` and `scripts/chart_self_test.py` (the self-test still prints their working name, "research-figure-craft") were written by the author of this skill together with Claude, like the rest of the scripts, and are covered by the repository's MIT licence.
