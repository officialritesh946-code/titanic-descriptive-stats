# titanic-descriptive-stats
Add descriptive stats analysis (mean, median, mode, std dev, percentiles)
Task 9 — Descriptive Statistics Primer

Track: Data Analytics · Level 1 · Day 9 Dataset: Titanic Dataset (891 passenger records)

Objective

Calculate and interpret the mean, median, mode, standard deviation, and percentiles for a dataset's key numeric columns, and build intuition for what each statistic reveals about a distribution's skew and spread.

Approach
Loaded the Titanic dataset (891 rows, 12 columns) with pandas.
Selected 5 numeric columns to summarize: Age, Fare, SibSp, Parch, Pclass.
Computed count, missing values, mean, median, mode, standard deviation, min/max, the 10th/25th/50th/75th/90th percentiles, IQR, and skewness for each column — once in Python (descriptive_stats.py) and once as live Excel formulas (Titanic_Descriptive_Statistics.xlsx), cross-checked to confirm they match.
Plotted Age and Fare distributions with mean/median markers to visualize skew.
Wrote up the findings, including answers to the two interview questions, in Titanic_Descriptive_Statistics_Writeup.docx.
Files in this repository
File	Description
Titanic-Dataset.csv	Source data
descriptive_stats.py	Python/pandas script that computes all statistics and exports summary_statistics.csv
summary_statistics.csv	Script output — one row per column
Titanic_Descriptive_Statistics.xlsx	Excel workbook: raw data + a Summary Statistics sheet using live formulas (AVERAGE, MEDIAN, MODE, STDEV, PERCENTILE, SKEW)
Titanic_Descriptive_Statistics_Writeup.docx	Full write-up: summary table, interpretation, charts, and interview-question answers
distributions.png	Age and Fare histograms with mean/median lines
Key Findings
Age is mildly right-skewed (skew = 0.39); mean (29.7) and median (28.0) are close.
Fare is strongly right-skewed (skew = 4.79); the mean (£32.20) is more than double the median (£14.45) because of a small number of very high first-class fares.
SibSp and Parch are sparse and right-skewed — most passengers travelled alone or with very few relatives.
Pclass is slightly left-skewed (skew = -0.63) since 3rd class was the most common ticket type.
How to reproduce
bash
pip install pandas numpy openpyxl matplotlib
python descriptive_stats.py
Interview Questions

When is median a better measure of center than mean? When the distribution is skewed or has outliers — Fare is the clearest example: a few very expensive tickets pull the mean well above what most passengers actually paid.

What does a large standard deviation tell you about a dataset? It signals that values are widely spread rather than clustered near the mean — Fare's standard deviation (£49.69) even exceeds its own mean, marking a highly dispersed, outlier-heav
