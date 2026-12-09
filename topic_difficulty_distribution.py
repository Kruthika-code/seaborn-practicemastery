"""
Project: Topic-Wise Problem Difficulty Distribution

Problem Statement:
Analyze the completion times (in minutes) required to solve coding problems
across four core DSA topics (Arrays, Strings, Recursion, and Trees) and two
difficulty tiers (Easy and Medium) using a grouped Seaborn boxplot with an
overlaid stripplot, title, clean axis labels, and legend.
"""

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

data = {
    "Topic": (
        ["Arrays"] * 10
        + ["Strings"] * 10
        + ["Recursion"] * 10
        + ["Trees"] * 10
    ),
    "Difficulty": (
        ["Easy"] * 5 + ["Medium"] * 5
    ) * 4,
    "Solve Time (mins)": [
        8, 10, 11, 13, 15, 22, 25, 28, 30, 34,
        9, 12, 13, 14, 16, 20, 24, 26, 29, 32,
        14, 16, 18, 20, 22, 30, 34, 38, 42, 45,
        15, 18, 20, 22, 25, 32, 36, 40, 44, 48,
    ],
}

df = pd.DataFrame(data)

sns.set_theme(style="whitegrid")
plt.figure(figsize=(8.5, 4.8))

palette = {"Easy": "#38bdf8", "Medium": "#2563eb"}

sns.boxplot(
    data=df,
    x="Topic",
    y="Solve Time (mins)",
    hue="Difficulty",
    palette=palette,
    width=0.55,
    fliersize=0
)

sns.stripplot(
    data=df,
    x="Topic",
    y="Solve Time (mins)",
    hue="Difficulty",
    palette={"Easy": "#0f172a", "Medium": "#0f172a"},
    dodge=True,
    jitter=0.12,
    size=5,
    alpha=0.75,
    legend=False
)

plt.title("Topic-Wise Problem Difficulty Distribution", fontsize=13, fontweight="bold")
plt.xlabel("DSA Topic")
plt.ylabel("Solve Time (mins)")
plt.ylim(0, 55)
plt.legend(title="Difficulty", loc="upper left")

plt.savefig("outputs/topic_difficulty_distribution.png", bbox_inches="tight", dpi=150)
plt.show()
