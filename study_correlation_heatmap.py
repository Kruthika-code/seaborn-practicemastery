"""
Project: Study Habits & Exam Score Correlation Heatmap

Problem Statement:
Analyze pairwise relationships across five daily study and performance metrics
(Coding Hours, Revision Hours, Sleep Hours, Screen Distraction, and Mock Score)
over 14 days using an annotated Seaborn correlation heatmap centered at zero.
"""

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

data = {
    "Coding Hours": [3.0, 4.0, 2.5, 4.5, 5.0, 3.5, 2.0, 4.0, 5.5, 3.0, 4.5, 5.0, 3.5, 6.0],
    "Revision Hours": [2.5, 3.0, 2.0, 3.5, 4.0, 3.0, 1.5, 3.5, 4.0, 2.5, 3.5, 4.0, 3.0, 4.5],
    "Sleep Hours": [7.5, 7.0, 6.0, 7.5, 8.0, 7.0, 5.5, 7.5, 8.0, 6.5, 7.5, 8.0, 7.0, 8.0],
    "Screen Distraction": [2.5, 2.0, 3.5, 1.5, 1.0, 2.0, 4.0, 1.5, 1.0, 3.0, 1.5, 1.0, 2.0, 0.8],
    "Mock Score (%)": [72, 78, 65, 84, 89, 76, 60, 82, 92, 70, 85, 90, 77, 95],
}

df = pd.DataFrame(data)
corr_matrix = df.corr()

sns.set_theme(style="white")
plt.figure(figsize=(8.0, 6.2))

sns.heatmap(
    corr_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    vmin=-1,
    vmax=1,
    center=0,
    square=True,
    linewidths=1.5,
    linecolor="white",
    cbar_kws={"shrink": 0.8, "label": "Correlation Coefficient"}
)

plt.title("Study Habits & Exam Score Correlation Heatmap", fontsize=13, fontweight="bold", pad=14)
plt.xticks(rotation=25, ha="right")
plt.yticks(rotation=0)

plt.savefig("outputs/study_correlation_heatmap.png", bbox_inches="tight", dpi=150)
plt.show()
