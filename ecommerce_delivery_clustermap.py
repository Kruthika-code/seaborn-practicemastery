Project Question:
You are analyzing average customer satisfaction ratings (1–5 scale) for an e-commerce platform across
6 product categories (Electronics, Apparel, Home & Kitchen, Beauty, Sports, Books) and 5 delivery regions (North, South, East, West, Central).
Using Seaborn, create a Hierarchical Clustered Heatmap (sns.clustermap) to automatically group regions and product categories
with similar customer satisfaction patterns. Include dendrograms, direct numeric annotations,
a diverging color scale, and save the final chart as s10.png.

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# 1. Set clean Seaborn theme
sns.set_theme(style="white", context="notebook")

# 2. Create dataset: average customer ratings (1-5) by product category and region
data = {
    "Electronics": [4.6, 4.5, 3.8, 4.4, 3.7],
    "Apparel": [4.1, 4.2, 4.3, 4.0, 4.2],
    "Home & Kitchen": [4.5, 4.4, 3.6, 4.3, 3.5],
    "Beauty": [3.9, 4.0, 4.6, 3.8, 4.5],
    "Sports": [4.4, 4.3, 3.9, 4.5, 3.8],
    "Books": [4.2, 4.3, 4.7, 4.1, 4.6],
}
regions = ["North", "South", "East", "West", "Central"]

df = pd.DataFrame(data, index=regions)

# 3. Create hierarchically clustered heatmap (clustermap)
g = sns.clustermap(
    df,
    cmap="RdYlGn",
    annot=True,
    fmt=".2f",
    linewidths=0.8,
    linecolor="white",
    vmin=3.4,
    vmax=4.8,
    figsize=(9, 7),
    dendrogram_ratio=(0.15, 0.15),
    cbar_pos=(0.02, 0.80, 0.03, 0.16),
    annot_kws={"size": 10, "weight": "bold"},
)

# 4. Formatting, labels, and title
g.ax_heatmap.set_xlabel("Product Category", fontsize=11, fontweight="bold", labelpad=10)
g.ax_heatmap.set_ylabel("Delivery Region", fontsize=11, fontweight="bold", labelpad=10)
g.fig.suptitle(
    "E-Commerce Customer Ratings Clustermap (Region vs. Category)",
    fontsize=13,
    fontweight="bold",
    y=1.02,
)

# Rotate x-axis labels for clean readability
plt.setp(g.ax_heatmap.get_xticklabels(), rotation=30, ha="right")
plt.setp(g.ax_heatmap.get_yticklabels(), rotation=0)

g.fig.savefig("s10.png", dpi=150, bbox_inches="tight")
plt.show()
