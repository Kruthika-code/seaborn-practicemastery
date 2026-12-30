# Seaborn Practice Mastery

A collection of statistical data visualization projects built with **Seaborn**, featuring clean Python implementations and rendered output diagrams.

## Projects

| Project Name | Problem Statement | Solution | Output |
| :--- | :--- | :---: | :---: |
| **Topic-Wise Problem Difficulty Distribution** | Compare solve-time distributions across four DSA topics and two difficulty tiers using a grouped Seaborn boxplot with overlaid strip points. | [Solution](topic_difficulty_distribution.py) | ![Topic-Wise Problem Difficulty Distribution](s1.png) |
| **Study Habits & Exam Score Correlation Heatmap** | Visualize pairwise correlations across five daily study, sleep, distraction, and exam score metrics using an annotated diverging heatmap. | [Solution](study_correlation_heatmap.py) | ![Study Habits & Exam Score Correlation Heatmap](s2.png) |
| **Study Session Productivity by Time of Day** | Compare focus score distributions across Morning, Afternoon, and Night sessions split by Solo Study vs. Peer Discussion using a split violin and swarm plot. | [Solution](session_productivity_violin.py) | ![Study Session Productivity by Time of Day](s3.png) |
| **Multi-Subject Performance & Study Metric Pairplot** | Explore pairwise relationships and KDE distributions across four study and exam metrics segmented by Study Mode using a Seaborn pairplot. | [Solution](multi_subject_pairplot.py) | ![Multi-Subject Performance & Study Metric Pairplot](s4.png) |
| **Study Retention Jointplot** | Explore the joint relationship and marginal distributions between revision frequency and retention score using a Seaborn `jointplot`. | [Solution](retention_jointplot.py) | ![Study Retention Jointplot](s5.png) |
| **Multi-Phase Exam Accuracy by Subject & Practice Mode** | Compare mock exam accuracy across three subjects, two practice modes, and two preparation phases using a faceted Seaborn `catplot`. | [Solution](exam_accuracy_catplot.py) | ![Multi-Phase Exam Accuracy by Subject & Practice Mode](s6.png) |
| **Practice Hours vs. Mock Score Regression** | Analyze the linear relationship between weekly practice hours and mock exam scores across Self-Study vs. Guided Batch tracks using a faceted Seaborn `lmplot` with 95% confidence bands. | [Solution](mock_score_regression_lmplot.py) | ![Practice Hours vs. Mock Score Regression](s7.png) |
| **Mock Score Density Shift (Before vs. After Revision)** | Visualize how mock exam score distributions shifted and tightened after revision across three subjects using a faceted Seaborn `kdeplot` (`FacetGrid`) with vertical mean lines. | [Solution](score_density_kde_facet.py) | ![Mock Score Density Shift](s8.png) |
| **12-Week Mock Accuracy Trend (Timed vs. Untimed)** | Track weekly mock test accuracy progression and consistency across three subjects and two practice modes using a faceted Seaborn `relplot` (`kind="line"`) with shaded standard deviation bands. | [Solution](weekly_accuracy_trend_relplot.py) | ![12-Week Mock Accuracy Trend](s9.png) |
| **E-Commerce Customer Ratings Clustermap** | Automatically group delivery regions and product categories with similar customer satisfaction ratings using a hierarchical Seaborn `clustermap` with dendrograms and a diverging palette. | [Solution](ecommerce_delivery_clustermap.py) | ![E-Commerce Customer Ratings Clustermap](s10.png) |
