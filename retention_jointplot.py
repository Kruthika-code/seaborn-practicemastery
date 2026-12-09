"""
Project: Revision Frequency vs. Concept Retention Jointplot

Problem Statement:
Analyze the joint relationship and individual marginal distributions between
Weekly Revision Sessions and Concept Retention Score (%) across 30 study weeks
using a Seaborn jointplot with regression fit and marginal KDE histograms.
"""

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

data = {
    "Revision Sessions": [
        1, 2, 2, 3, 3, 3, 4, 4, 4, 5,
        5, 5, 5, 6, 6, 6, 6, 7, 7, 7,
        7, 8, 8, 8, 8, 9, 9, 9, 10, 10,
    ],
    "Retention Score (%)": [
        52, 56, 58, 61, 63, 65, 67, 69, 71, 73,
        74, 76, 75, 78, 80, 81, 79, 83, 85, 84,
        86, 88, 89, 90, 87, 92, 93, 94, 96, 97,
    ],
}

df = pd.DataFrame(data)

sns.set_theme(style="whitegrid")

joint = sns.jointplot(
    data=df,
    x="Revision Sessions",
    y="Retention Score (%)",
    kind="reg",
    color="#2563eb",
    height=6.2,
    scatter_kws={"s": 60, "alpha": 0.85, "edgecolor": "white", "linewidth": 0.6},
    line_kws={"color": "#dc2626", "linewidth": 2.0},
    marginal_kws={"bins": 8, "edgecolor": "white", "alpha": 0.6}
)

joint.set_axis_labels("Weekly Revision Sessions", "Concept Retention Score (%)")
joint.ax_joint.set_xlim(0, 11)
joint.ax_joint.set_ylim(45, 105)
joint.fig.suptitle(
    "Revision Frequency vs. Concept Retention Jointplot",
    fontsize=13,
    fontweight="bold",
    y=1.02
)

joint.savefig("outputs/revision_retention_jointplot.png", bbox_inches="tight", dpi=150)
plt.show()
