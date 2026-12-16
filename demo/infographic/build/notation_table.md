# Notation table: "How paper-figures was made" infographic

Every number in the figure, with its source. L = `figure_library/labels.csv` and `index.csv`; S = `paper-figures/assets/library/stats.json`; R = `SKILL_ROADMAP.md`.

| Panel | Label | Value | Source | Confidence |
| --- | --- | --- | --- | --- |
| a | figures reviewed | 1,773 | L (row count) | checked |
| a | papers, years | 419; 2022–2026 | L | checked |
| a | per publisher | Nature Portfolio 1,270 · IEEE 503 | L | checked |
| a chart | figures per year | 93, 149, 227, 357, 947 (sum 1,773) | L | checked |
| b | kept | 228 (12.9%, shown as 13%); Nature Portfolio 185 · IEEE 43 | L | checked |
| b chart | reviewed / kept / rate | flagship 610/95/16%, portfolio 337/53/16%, Sci Rep 323/37/11%, IEEE Trans. 97/22/23%, other IEEE 406/21/5% | L, after the tier fix in `classify_figures.py` | checked |
| c | vocabularies | 4 label trees; 28 figure types; 44 chart kinds | `references/figure-taxonomy.md` | checked |
| c chart | keep rate by colour scheme | 32.4, 28.6, 24.7, 22.8, 15.7, 3.5, 1.9, 0 % (rounded) | S | checked |
| d chart | kept vs dropped charts | balanced density 67.1/18.0; spines off 46.1/21.2; direct labels 31.6/4.1; light-to-dark 23.7/2.8; full box 21.1/51.9; tiny panels 15.8/46.6 | S (542 charts, 76 kept) | checked |
| e | old gate | 13 questions up front | R line 91 | checked |
| e | other Found/Fixed cards | IEEE 8–10 → 9–10 pt; lint font; JTEHM tier; ≤ 2 rounds, 3–5 options | R sections C and E; `lint_figure.py`; `classify_figures.py` | checked |
