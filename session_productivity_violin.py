"""
Project: Study Session Productivity by Time of Day

Problem Statement:
Analyze focus scores (out of 100) across three daily study windows (Morning,
Afternoon, and Night) split by session type (Solo Study vs. Peer Discussion)
using a split Seaborn violin plot with internal quartiles and overlaid swarm points.
"""

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

data = {
    "Time of Day": (
        ["Morning"] * 16
        + ["Afternoon"] * 16
        + ["Night"] * 16
    ),
    "Session Type": (
        ["Solo Study"] * 8 + ["Peer Discussion"] * 8
    ) * 3,
    "Focus Score": [
        84, 86, 88, 90, 91, 93, 94, 96,
        74, 76, 78, 80, 81, 83, 85, 86,
        70, 72, 74, 76, 77, 79, 80, 82,
        76, 78, 80, 82, 84, 85, 87, 89,
        80, 82, 85, 86, 88, 90, 91, 93,
        68, 70, 72, 74, 75, 77, 79, 80,
    ],
}

df = pd.DataFrame(data)

sns.set_theme(style="whitegrid")
plt.figure(figsize=(8.5, 5.0))

palette = {"Solo Study": "#2563eb", "Peer Discussion": "#f59e0b"}

sns.violinplot(
    data=df,
    x="Time of Day",
    y="Focus Score",
    hue="Session Type",
    split=True,
    inner="quart",
    palette=palette,
    cut=0,
    alpha=0.85
)

sns.swarmplot(
    data=df,
    x="Time of Day",
    y="Focus Score",
    hue="Session Type",
    palette={"Solo Study": "#0f172a", "Peer Discussion": "#0f172a"},
    dodge=True,
    size=4.5,
    alpha=0.8,
    legend=False
)

plt.title("Study Session Productivity by Time of Day", fontsize=13, fontweight="bold")
plt.xlabel("Study Window")
plt.ylabel("Focus Score (out of 100)")
plt.ylim(60, 105)
plt.legend(title="Session Type", loc="upper right")

plt.savefig("outputs/session_productivity_violin.png", bbox_inches="tight", dpi=150)
plt.show()
