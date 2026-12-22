# Collecting about 1000 open-access figures and measuring them

Needs Python 3.8 or later. The collector uses only the standard library; the survey needs `numpy` and `Pillow` (`pip install numpy pillow`).

```bash
# 1. check what the search finds (downloads nothing)
python collect_oa_figures.py --dry-run

# 2. collect: 500 figures from Nature-family journals and 500 from IEEE journals, method and overview figures only
python collect_oa_figures.py --out figs_medical_ai --target 1000 --email you@example.org

# 3. measure
python figure_survey.py figs_medical_ai/images --out figs_medical_ai/survey --label "medical AI, Nature and IEEE open access"
```

Expect roughly 20 to 40 minutes for step 2 at the default pace, and a few hundred megabytes of images.

Results: `figs_medical_ai/images/` (the figures), `figs_medical_ai/metadata.csv` (article, journal, year, licence, caption, source for every figure), `figs_medical_ai/survey/survey_report.md` (aspect ratios, backgrounds, colour counts, dominant hues, the most common colours) and `survey_theme.json` (a theme built from those colours).

Useful options: `--groups nature` or `--groups ieee` for one family; `--year-from 2023`; `--all-figures` to keep results and qualitative figures as well; `--per-article 3`; edit `JOURNALS` and `TOPIC` at the top of the script for another field.

Only open-access articles with a CC BY or CC0 licence are collected, through the Europe PMC service. Publisher sites are not contacted. Keep the image folder private: it is for study, and reusing any single figure needs the credit its licence asks for.

The search step was checked against the live service. The image download step could not be run where the script was written, so check the last lines it prints: they say how many figures each download route delivered. If the count is zero, send that output back.

To let Claude learn from the result, share the `survey/` folder and `metadata.csv`, plus a sample of the images (or connect the folder to the conversation).

## Venue libraries: MICCAI, ICCV, ICDAR (from arXiv versions)

Conference papers are not open access at the publisher, so these libraries are built from the authors' arXiv versions.
Only export.arxiv.org is contacted, one request every 3.5 s; Springer, IEEE Xplore and the CVF site are never contacted.
PDFs and crops stay on your computer; only labels, measurements and arXiv links go into the skill.

```bash
python collect_arxiv_venue.py --venue miccai --out venue_library/miccai --papers 240   # search, sample evenly by year, download
python extract_pdf_figures.py venue_library/miccai          # crop every captioned figure, measure printed text size, colours
python make_review_sheets.py venue_library/miccai --calib 0.1   # 12 figures per sheet; 10% again for a second reviewer
# review: each reviewer reads venue_library/review/REVIEWER_BRIEF.md and TAXONOMY.md and writes review/labels_*.jsonl
#         (calibration sheets go to a different reviewer, written to review/calib_labels_*.jsonl)
python build_venue_library.py venue_library --skill ../skills/paper-figures   # stats, REPORT.md, venue-findings.md
```

The review is two-stage: an automatic triage (blank or tiny crops) and then a reviewer per sheet. Every rate is
reported with its n and a 95% Wilson interval, and the skill states a choice as a rule only when n ≥ 20.
`REPORT.md` and the skill's `references/venue-findings.md` are generated from `venue_stats.json`; edit the code or the
notes file (`venue_library/FINDINGS_NOTES.md`), not the output.

## Reference palettes from Color Hunt

```bash
python collect_colorhunt.py palette_library/colorhunt_raw.json              # popular palettes plus 16 tags, 3 s apart
python ../skills/paper-figures/scripts/palettes.py build palette_library/colorhunt_raw.json   # filter, score, write palettes.json
```

Only hex codes, like counts, tags and links are kept. robots.txt allows the feed; credit Color Hunt (colorhunt.co, Gal Shir) wherever the palettes are shown.
