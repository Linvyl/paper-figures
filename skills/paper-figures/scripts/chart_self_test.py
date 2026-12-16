#!/usr/bin/env python3
"""Small offline smoke/edge-case test for figure helpers."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from research_figures import (
    annotated_heatmap, apply_paper_style, category_styles, layered_area,
    paper_figure, pareto_frontier, paired_delta_bars,
)

apply_paper_style()
front = pareto_frontier([(2, .2), (1, .1), (2, .3), (4, .25), (3, .4)])
np.testing.assert_allclose(front, [[1, .1], [2, .3], [3, .4]])
assert pareto_frontier([(np.nan, 3)]).shape == (0, 2)
styles = category_styles(["A", "B", "A"])
assert list(styles) == ["A", "B"]
fig, axs = paper_figure(notes=[("What it shows", "Test data.")])
paired_delta_bars(axs[0, 0], ["A", "B"], [-1, 2], [-3, 1])
fig.canvas.draw()
plt.close(fig)
fig, ax = plt.subplots()
layered_area(ax, [0, 1, 2], [1, 2, 1], [3, 4, 2])
try:
    layered_area(ax, [0, 1], [2, 3], [1, 4])
except ValueError:
    pass
else:
    raise AssertionError("Layered area must reject total < primary")
plt.close(fig)
fig, ax = plt.subplots()
annotated_heatmap(ax, [[0.0, np.nan], [.3, .5]], ["A", "B"], ["X", "Y"], vmax=.5)
assert any(text.get_text() == "–" for text in ax.texts)
fig.canvas.draw()
plt.close(fig)
print("All research-figure-craft self tests passed")
