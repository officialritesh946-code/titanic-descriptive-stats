"""
Task 9 - Descriptive Statistics Primer
Computes mean, median, mode, standard deviation, and percentiles
for 5 key numeric columns of the Titanic dataset.

Usage:
    python descriptive_stats.py
"""

import pandas as pd
import numpy as np

CSV_PATH = "Titanic-Dataset.csv"
COLUMNS = ["Age", "Fare", "SibSp", "Parch", "Pclass"]
PERCENTILES = [10, 25, 50, 75, 90]


def describe_column(series: pd.Series) -> dict:
    clean = series.dropna()
    stats = {
        "count": int(clean.count()),
        "missing": int(series.isna().sum()),
        "mean": round(clean.mean(), 2),
        "median": round(clean.median(), 2),
        "mode": clean.mode().tolist()[0] if not clean.mode().empty else None,
        "std": round(clean.std(), 2),
        "min": clean.min(),
        "max": clean.max(),
        "skew": round(clean.skew(), 2),
    }
    for p in PERCENTILES:
        stats[f"p{p}"] = round(np.percentile(clean, p), 2)
    stats["iqr"] = round(stats["p75"] - stats["p25"], 2)
    return stats


def main():
    df = pd.read_csv(CSV_PATH)
    summary = {col: describe_column(df[col]) for col in COLUMNS}
    summary_df = pd.DataFrame(summary).T
    summary_df.index.name = "column"

    pd.set_option("display.width", 120)
    print("\nTitanic Dataset - Descriptive Statistics Summary\n")
    print(summary_df)

    summary_df.to_csv("summary_statistics.csv")
    print("\nSaved -> summary_statistics.csv")


if __name__ == "__main__":
    main()
