Project Question:
You have tracked weekly practice hours and mock exam scores across two preparation tracks—Self-Study and Guided Batch—over 30 weeks.
Using Seaborn, create a Faceted Linear Regression Plot (sns.lmplot) to compare how strongly practice hours translate into mock exam scores 
for each track, complete with scatter points, fitted trendlines, 95% confidence bands,
and clear axis labels. Save the rendered chart as s7.png

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# 1. Set clean Seaborn theme
sns.set_theme(style="whitegrid", context="notebook", palette="muted")

# 2. Generate reproducible dataset
np.random.seed(42)
n_per_group = 30

hours_self = np.random.uniform(4, 20, n_per_group)
score_self = np.clip(38 + 2.3 * hours_self + np.random.normal(0, 6.5, n_per_group), 0, 100)

hours_guided = np.random.uniform(4, 20, n_per_group)
score_guided = np.clip(45 + 2.6 * hours_guided + np.random.normal(0, 5.0, n_per_group), 0, 100)

df = pd.DataFrame(
    {
        "Weekly Hours": np.concatenate([hours_self, hours_guided]),
        "Mock Exam Score (%)": np.concatenate([score_self, score_guided]),
        "Prep Mode": ["Self-Study"] * n_per_group + ["Guided Batch"] * n_per_group,
    }
)

# 3. Create faceted regression plot (lmplot)
g = sns.lmplot(
    data=df,
    x="Weekly Hours",
    y="Mock Exam Score (%)",
    hue="Prep Mode",
    col="Prep Mode",
    ci=95,
    height=5,
    aspect=1.05,
    scatter_kws={"s": 65, "alpha": 0.78, "edgecolor": "white", "linewidth": 0.6},
    line_kws={"linewidth": 2.4},
    legend=False,
)

# 4. Formatting, axis labels, and overall title
g.set_axis_labels("Weekly Practice Hours", "Mock Exam Score (%)")
g.set_titles("{col_name}", size=12, fontweight="bold")
g.set(xlim=(2, 22), ylim=(30, 105))

g.fig.suptitle(
    "Practice Hours vs. Mock Exam Score by Preparation Mode",
    fontsize=14,
    fontweight="bold",
    y=1.04,
)

sns.despine(left=False, bottom=False)
g.fig.tight_layout()
g.fig.savefig("s7.png", dpi=150, bbox_inches="tight")
plt.show()
