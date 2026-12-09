"""
Project: Multi-Phase Exam Accuracy by Subject & Practice Mode

Problem Statement:
Compare mock exam accuracy (%) across three core subjects (Physics, Mathematics,
and Computer Science) segmented by Practice Mode (Self-Study vs. Mock Series)
and split side-by-side across two preparation phases (Early Phase vs. Final Phase)
using a faceted Seaborn catplot.
"""

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

data = {
    "Prep Phase": ["Early Phase"] * 18 + ["Final Phase"] * 18,
    "Subject": (
        ["Physics"] * 6 + ["Mathematics"] * 6 + ["Computer Science"] * 6
    ) * 2,
    "Practice Mode": (
        ["Self-Study"] * 3 + ["Mock Series"] * 3
    ) * 6,
    "Accuracy (%)": [
        # Early Phase
        62, 65, 68,   # Physics - Self-Study
        70, 73, 76,   # Physics - Mock Series
        66, 69, 72,   # Mathematics - Self-Study
        74, 77, 80,   # Mathematics - Mock Series
        72, 75, 78,   # Computer Science - Self-Study
        80, 83, 86,   # Computer Science - Mock Series
        # Final Phase
        76, 79, 82,   # Physics - Self-Study
        85, 88, 91,   # Physics - Mock Series
        80, 83, 86,   # Mathematics - Self-Study
        89, 92, 95,   # Mathematics - Mock Series
        85, 88, 91,   # Computer Science - Self-Study
        93, 95, 97,   # Computer Science - Mock Series
    ],
}

df = pd.DataFrame(data)

sns.set_theme(style="whitegrid")
palette = {"Self-Study": "#38bdf8", "Mock Series": "#2563eb"}

cat = sns.catplot(
    data=df,
    kind="bar",
    x="Subject",
    y="Accuracy (%)",
    hue="Practice Mode",
    col="Prep Phase",
    palette=palette,
    errorbar="sd",
    capsize=0.1,
    height=4.6,
    aspect=1.05,
    alpha=0.9
)

cat.set_titles("{col_name}", fontsize=12, fontweight="bold")
cat.set_axis_labels("", "Mean Accuracy (%)")
cat.set(ylim=(0, 110))
cat.fig.suptitle(
    "Multi-Phase Exam Accuracy by Subject & Practice Mode",
    fontsize=13,
    fontweight="bold",
    y=1.04
)

cat.savefig("outputs/exam_accuracy_catplot.png", bbox_inches="tight", dpi=150)
plt.show()
