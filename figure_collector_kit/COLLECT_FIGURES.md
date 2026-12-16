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
