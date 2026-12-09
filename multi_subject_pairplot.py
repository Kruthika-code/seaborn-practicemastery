"""
Project: Multi-Subject Performance & Study Metric Pairplot

Problem Statement:
Explore pairwise relationships and distributions across four numerical study
metrics (Weekly Coding Hours, Physics Score, Mathematics Score, and Mock Test
Accuracy) segmented by Study Mode using a Seaborn pairplot with KDE diagonals.
"""

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

data = {
    "Study Mode": ["Self-Paced"] * 12 + ["Mentored Batch"] * 12,
    "Coding Hours": [
        14, 16, 18, 19, 21, 22, 24, 25, 27, 28, 30, 31,
        18, 20, 22, 24, 25, 27, 29, 30, 32, 34, 35, 37,
    ],
    "Physics Score": [
        64, 67, 70, 72, 74, 76, 79, 80, 82, 84, 86, 88,
        72, 75, 78, 80, 82, 85, 87, 89, 91, 93, 94, 96,
    ],
    "Math Score": [
        68, 70, 73, 75, 78, 80, 82, 84, 86, 88, 90, 91,
        75, 78, 81, 83, 85, 88, 90, 92, 94, 95, 97, 98,
    ],
    "Mock Accuracy (%)": [
        62, 65, 68, 70, 72, 75, 77, 79, 81, 83, 85, 87,
        70, 73, 76, 79, 81, 84, 86, 88, 90, 92, 94, 96,
    ],
}

df = pd.DataFrame(data)

sns.set_theme(style="ticks")
palette = {"Self-Paced": "#0ea5e9", "Mentored Batch": "#2563eb"}

pair_grid = sns.pairplot(
    df,
    hue="Study Mode",
    palette=palette,
    diag_kind="kde",
    markers=["o", "s"],
    plot_kws={"s": 55, "alpha": 0.85, "edgecolor": "white", "linewidth": 0.6},
    diag_kws={"fill": True, "alpha": 0.35},
    height=2.3
)

pair_grid.fig.suptitle(
    "Multi-Subject Performance & Study Metric Pairplot",
    fontsize=14,
    fontweight="bold",
    y=1.02
)

pair_grid.savefig("outputs/multi_subject_pairplot.png", bbox_inches="tight", dpi=150)
plt.show()
