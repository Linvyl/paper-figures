# Third-party credits

## diagram-design

`references/diagram-discipline.md` adapts ideas from the diagram-design skill (https://github.com/cathrynlavery/diagram-design), read at commit f2013f5 on 16 December 2026: asking about style before the first diagram, colour as named roles, the focal rule, the remove test, the complexity budget, the connector rules, stating the plan before drawing, and the list of machine-made tells. The text here is rewritten; no file of diagram-design is included in this skill.

diagram-design is distributed under the MIT License:

Copyright (c) 2025 Cathryn Lavery

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## ggsci

The colour values of the `med-nature`, `med-nejm`, `med-lancet` and `med-jama` themes are those of the journal-inspired palettes in the ggsci R package (https://github.com/nanxstats/ggsci). Only the colour values are used; no code of ggsci is included.

## ColorBrewer

The categorical colours of `clin-teal-violet` are from the ColorBrewer Set2 palette (https://colorbrewer2.org), by Cynthia Brewer and Mark Harrower.

## Style library (assets/library)

`kept_figures.csv` and `stats.json` hold labels and counts that describe 1,773 figures from open-access articles published under the Creative Commons Attribution licence (CC BY) in Nature-family and IEEE journals, found through Europe PMC and taken from the PMC open-access dataset. Each row names the article, journal, year and link, so every figure it describes is attributed. No figure image is included in this skill; the labels, lessons and colour values are this skill's own observations. When a figure is shown to a user, `style_library.py show` prints the credit line to go with it.
