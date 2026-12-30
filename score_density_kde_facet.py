Project Question:
You have tracked mock exam score distributions across 3 subjects (Python/DSA, SQL, Machine Learning) over 2 preparation phases (Before Revision vs. After Revision).
Using Seaborn, create a Faceted KDE Density Plot (sns.FacetGrid with sns.kdeplot and fill=True) to visualize
how your score curves shifted rightward and tightened after revision in each subject.
Include dashed vertical mean lines for each phase, a clean legend, and save the rendered chart as s8.png.


import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# 1. Set clean Seaborn theme
sns.set_theme(style="whitegrid", context="notebook")

# 2. Generate reproducible dataset
np.random.seed(42)
n_tests = 45

subjects = {
    "Python / DSA": ((60, 12), (79, 7)),
    "SQL": ((64, 10), (83, 6)),
    "Machine Learning": ((52, 13), (74, 8)),
}

rows = []
for subject, ((m_before, s_before), (m_after, s_after)) in subjects.items():
    before_scores = np.clip(np.random.normal(m_before, s_before, n_tests), 20, 100)
    after_scores = np.clip(np.random.normal(m_after, s_after, n_tests), 20, 100)
    for score in before_scores:
        rows.append({"Subject": subject, "Phase": "Before Revision", "Score": score})
    for score in after_scores:
        rows.append({"Subject": subject, "Phase": "After Revision", "Score": score})

df = pd.DataFrame(rows)

# 3. Create FacetGrid with filled KDE curves
palette = {"Before Revision": "#8D99AE", "After Revision": "#4C72B0"}

g = sns.FacetGrid(
    df,
    col="Subject",
    hue="Phase",
    palette=palette,
    height=4.5,
    aspect=1.05,
    sharex=True,
    sharey=True,
)
g.map_dataframe(sns.kdeplot, x="Score", fill=True, alpha=0.42, linewidth=2.2)

# 4. Add dashed vertical mean lines per subject and phase
for ax, subject in zip(g.axes.flat, subjects.keys()):
    sub_df = df[df["Subject"] == subject]
    for phase, color in palette.items():
        mean_val = sub_df[sub_df["Phase"] == phase]["Score"].mean()
        ax.axvline(mean_val, color=color, linestyle="--", linewidth=1.6, alpha=0.9)
    ax.set_xlim(20, 105)

# 5. Formatting, labels, legend, and title
g.set_titles("{col_name}", size=12, fontweight="bold")
g.set_axis_labels("Mock Exam Score (%)", "Density")
g.add_legend(title="Phase", loc="upper center", bbox_to_anchor=(0.5, 0.02), ncol=2, frameon=True)

g.fig.suptitle(
    "Mock Score Density Shift: Before vs. After Revision",
    fontsize=14,
    fontweight="bold",
    y=1.03,
)

sns.despine(left=False, bottom=False)
g.fig.tight_layout(rect=[0, 0.06, 1, 0.98])
g.fig.savefig("s8.png", dpi=150, bbox_inches="tight")
plt.show()
