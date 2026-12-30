Project Question:
Using Seaborn, create a Multi-Line Trend Plot with Confidence Bands (sns.relplot with kind="line", errorbar="sd")
faceted by subject to visualize both accuracy progression and score consistency over time. Save the rendered chart as s9.png.

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# 1. Set clean Seaborn theme
sns.set_theme(style="whitegrid", context="notebook")

# 2. Generate reproducible dataset (12 weeks x 3 subjects x 2 modes x 3 attempts)
np.random.seed(42)
weeks = np.arange(1, 13)
subjects = {
    "Python / DSA": (55, 2.4, 62, 2.0),
    "SQL": (60, 2.2, 66, 1.9),
    "Machine Learning": (48, 2.8, 54, 2.3),
}

rows = []
for subject, (t_start, t_slope, u_start, u_slope) in subjects.items():
    for w in weeks:
        for _ in range(3):  # 3 mock attempts per week
            timed = np.clip(t_start + t_slope * w + np.random.normal(0, 4.5), 30, 100)
            untimed = np.clip(u_start + u_slope * w + np.random.normal(0, 3.8), 30, 100)
            rows.append({"Week": w, "Subject": subject, "Mode": "Timed Drills", "Accuracy (%)": timed})
            rows.append({"Week": w, "Subject": subject, "Mode": "Untimed Practice", "Accuracy (%)": untimed})

df = pd.DataFrame(rows)

# 3. Create faceted line plot with shaded standard deviation bands
palette = {"Timed Drills": "#E63946", "Untimed Practice": "#4C72B0"}

g = sns.relplot(
    data=df,
    x="Week",
    y="Accuracy (%)",
    hue="Mode",
    style="Mode",
    col="Subject",
    kind="line",
    errorbar="sd",
    markers=True,
    dashes=False,
    linewidth=2.3,
    markersize=6,
    palette=palette,
    height=4.5,
    aspect=1.08,
)

# 4. Formatting, axis labels, and title
g.set_titles("{col_name}", size=12, fontweight="bold")
g.set_axis_labels("Week", "Mock Accuracy (%)")
g.set(xticks=range(1, 13, 2), ylim=(35, 102))

g._legend.set_title("Practice Mode")
g.fig.suptitle(
    "12-Week Mock Accuracy Trend: Timed Drills vs. Untimed Practice",
    fontsize=14,
    fontweight="bold",
    y=1.04,
)

sns.despine(left=False, bottom=False)
g.fig.tight_layout()
g.fig.savefig("s9.png", dpi=150, bbox_inches="tight")
plt.show()
