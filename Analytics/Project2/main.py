# ================================================================
# PROJECT NAME : IGN Game Reviews Analytics
# FILE NAME   : main.py
# DATASET     : ign.csv
#
# This project uses:
#   1. Pandas      - loading, cleaning, grouping and filtering data
#   2. NumPy       - converting data to arrays and calculating np.diff()
#   3. Matplotlib  - creating and saving charts
#
# HOW TO RUN:
#   Keep ign.csv and main.py in the same project folder.
#   Install libraries if needed:
#       pip install pandas numpy matplotlib
#   Run:
#       python main.py
#
# All graph images are automatically saved in the "graphs" folder.
# ================================================================


# ------------------------------------------------
# IMPORTS : Libraries used in this project
# ------------------------------------------------
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ------------------------------------------------
# PROJECT PATHS
# ------------------------------------------------
# Get the folder in which this main.py file is stored.
PROJECT_FOLDER = os.path.dirname(os.path.abspath(__file__))

# Dataset path: ign.csv must be placed beside main.py.
CSV_FILE = os.path.join(PROJECT_FOLDER, "ign.csv")

# Create a folder named "graphs" if it does not already exist.
GRAPHS_FOLDER = os.path.join(PROJECT_FOLDER, "graphs")
os.makedirs(GRAPHS_FOLDER, exist_ok=True)


# ================================================================
# SCENARIO 1 : DATA LOADING & PREPROCESSING
# ================================================================

print("\n" + "=" * 65)
print("SCENARIO 1 : DATA LOADING & PREPROCESSING")
print("=" * 65)

# Load the IGN game reviews CSV file into a Pandas DataFrame.
df = pd.read_csv(CSV_FILE)

# Display the first 5 records.
print("\nFirst 5 rows:")
print(df.head())

# Display the last 5 records.
print("\nLast 5 rows:")
print(df.tail())

# Display the number of rows and columns.
print("\nDataset shape (rows, columns):", df.shape)

# Remove the unnecessary index column if it is present.
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])

# Display missing-value counts for the columns requested.
print("\nMissing values before cleaning:")
for column in ["score", "genre", "platform"]:
    if column in df.columns:
        print(f"{column}: {df[column].isna().sum()}")

# Convert score to numeric. Invalid values become NaN.
df["score"] = pd.to_numeric(df["score"], errors="coerce")

# Fill missing score values with the mean score.
score_mean = df["score"].mean()
if pd.notna(score_mean):
    df["score"] = df["score"].fillna(score_mean)

# Fill missing genre values with the most frequently occurring genre.
genre_mode = df["genre"].mode(dropna=True)
if not genre_mode.empty:
    df["genre"] = df["genre"].fillna(genre_mode.iloc[0])

# Convert release date parts to numeric values.
# Any invalid or missing date values are filled with the mode, then integer.
for column in ["release_year", "release_month", "release_day"]:
    df[column] = pd.to_numeric(df[column], errors="coerce")
    column_mode = df[column].mode(dropna=True)
    if not column_mode.empty:
        df[column] = df[column].fillna(column_mode.iloc[0])
    # Nullable integer type safely supports any remaining missing values.
    df[column] = df[column].astype("Int64")

# Ensure score is a floating-point column.
df["score"] = df["score"].astype(float)

print("\nData types after cleaning:")
print(df.dtypes)

print("\nMissing values after cleaning:")
print(df[["score", "genre", "platform"]].isna().sum())

print("\nCleaned dataset shape:", df.shape)


# ================================================================
# SCENARIO 2 : LINE GRAPH - AVERAGE SCORE TREND + SAVE
# ================================================================

print("\n" + "=" * 65)
print("SCENARIO 2 : AVERAGE GAME SCORE TREND")
print("=" * 65)

# Group games by release year and calculate the average score for each year.
yearly_average = (
    df.dropna(subset=["release_year", "score"])
      .groupby("release_year")["score"]
      .mean()
      .sort_index()
)

# Convert the grouped Pandas Series into NumPy arrays.
years = yearly_average.index.to_numpy(dtype=int)
average_scores = yearly_average.to_numpy(dtype=float)

print("\nAverage score per release year:")
print(yearly_average)

# Create a line graph of average game score over the years.
plt.figure(figsize=(12, 6))
plt.plot(years, average_scores, marker="o", linewidth=1.5)
plt.title("Average Game Score Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save the graph inside the graphs folder.
plt.savefig(os.path.join(GRAPHS_FOLDER, "avg_score_trend.png"), dpi=300)
plt.close()
print("\nSaved: graphs/avg_score_trend.png")


# ================================================================
# SCENARIO 3 : FILTERING + BAR CHART - TOP 10 PLATFORMS
# ================================================================

print("\n" + "=" * 65)
print("SCENARIO 3 : TOP PLATFORMS WITH HIGH-RATED GAMES")
print("=" * 65)

# Select only games with a score greater than 7.
high_rated_games = df[df["score"] > 7]

# Count high-rated games for each platform and select the top 10.
top_platforms = high_rated_games["platform"].value_counts().head(10)

# Convert platform names and counts into NumPy arrays.
platform_names = top_platforms.index.to_numpy()
platform_counts = top_platforms.to_numpy()

print("\nTop 10 platforms by number of games scoring above 7:")
print(top_platforms)

# Draw a bar chart to compare the top 10 platforms.
plt.figure(figsize=(12, 6))
plt.bar(platform_names, platform_counts)
plt.title("Top 10 Platforms with High-Rated Games (Score > 7)")
plt.xlabel("Platform")
plt.ylabel("Number of High-Rated Games")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save the bar chart.
plt.savefig(os.path.join(GRAPHS_FOLDER, "top_platforms_bar.png"), dpi=300)
plt.close()
print("\nSaved: graphs/top_platforms_bar.png")


# ================================================================
# SCENARIO 4 : AGGREGATION + PIE CHART - TOP 5 GENRES
# ================================================================

print("\n" + "=" * 65)
print("SCENARIO 4 : GAME GENRE DISTRIBUTION")
print("=" * 65)

# Count the number of games belonging to each genre.
genre_counts = df["genre"].value_counts().head(5)

# Prepare genre labels and counts for the pie chart.
genre_labels = genre_counts.index.to_numpy()
genre_values = genre_counts.to_numpy()

print("\nTop 5 genres by number of games:")
print(genre_counts)

# Draw a pie chart showing the percentage distribution of the top 5 genres.
plt.figure(figsize=(9, 7))
plt.pie(
    genre_values,
    labels=genre_labels,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Top 5 Game Genres Distribution")
plt.tight_layout()

# Save the pie chart.
plt.savefig(os.path.join(GRAPHS_FOLDER, "genre_distribution.png"), dpi=300)
plt.close()
print("\nSaved: graphs/genre_distribution.png")


# ================================================================
# SCENARIO 5 : ADVANCED ANALYSIS + MULTIPLE GRAPHS
# ================================================================

print("\n" + "=" * 65)
print("SCENARIO 5 : ADVANCED ANALYSIS")
print("=" * 65)


# ------------------------------------------------
# PART 1 : FEATURE ENGINEERING
# ------------------------------------------------

# Create score_category based on the score:
# score >= 9       -> Excellent
# 7 <= score < 9   -> Good
# score < 7        -> Average
df["score_category"] = np.select(
    [
        df["score"] >= 9,
        (df["score"] >= 7) & (df["score"] < 9)
    ],
    ["Excellent", "Good"],
    default="Average"
)

# Convert editors_choice values from Y/N to 1/0.
# Unknown or missing values are kept as NaN.
df["editors_choice_numeric"] = (
    df["editors_choice"].map({"Y": 1, "N": 0})
)

print("\nScore category counts:")
print(df["score_category"].value_counts())

print("\nEditors' choice numeric counts (1 = Yes, 0 = No):")
print(df["editors_choice_numeric"].value_counts(dropna=False))


# ------------------------------------------------
# PART 2 : NUMPY ANALYSIS - YEARLY SCORE GROWTH
# ------------------------------------------------

# Calculate average score and number of reviews per year.
yearly_scores_all = (
    df.dropna(subset=["release_year", "score"])
      .groupby("release_year")["score"]
      .mean()
      .sort_index()
)
yearly_review_counts = (
    df.dropna(subset=["release_year", "score"])
      .groupby("release_year")["score"]
      .count()
      .sort_index()
)

# Keep years with at least 10 reviews for the advanced growth calculation.
# This avoids treating a year represented by only one game as a reliable trend.
yearly_scores = yearly_scores_all[yearly_review_counts >= 10]

# Convert the filtered yearly averages into NumPy arrays.
yearly_score_array = yearly_scores.to_numpy(dtype=float)
year_array = yearly_scores.index.to_numpy(dtype=int)

# Report any years excluded from the advanced trend because they have few reviews.
excluded_years = yearly_review_counts[yearly_review_counts < 10]
if not excluded_years.empty:
    print("\nNote: Years with fewer than 10 reviews are excluded from the "
          "advanced trend calculation:")
    print(excluded_years)

# np.diff() calculates the difference between consecutive yearly averages.
yearly_score_growth = np.diff(yearly_score_array)

print("\nYearly average score changes (current year minus previous year):")
for i, growth in enumerate(yearly_score_growth):
    print(f"{year_array[i]} to {year_array[i + 1]}: {growth:.3f}")

if len(yearly_score_growth) > 0:
    highest_growth_index = int(np.argmax(yearly_score_growth))
    lowest_growth_index = int(np.argmin(yearly_score_growth))
    print(
        "\nHighest yearly score increase:",
        f"{year_array[highest_growth_index]} to "
        f"{year_array[highest_growth_index + 1]} "
        f"({yearly_score_growth[highest_growth_index]:.3f})"
    )
    print(
        "Largest yearly score decrease:",
        f"{year_array[lowest_growth_index]} to "
        f"{year_array[lowest_growth_index + 1]} "
        f"({yearly_score_growth[lowest_growth_index]:.3f})"
    )


# ------------------------------------------------
# PART 3 : VISUALIZATION 1 - LINE GRAPH
# ------------------------------------------------

# Plot average score per release year.
plt.figure(figsize=(12, 6))
plt.plot(year_array, yearly_score_array, marker="o", linewidth=1.5)
plt.title("Average Game Score Per Release Year (Years with 10+ Reviews)")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save the line graph.
plt.savefig(os.path.join(GRAPHS_FOLDER, "score_trend.png"), dpi=300)
plt.close()
print("\nSaved: graphs/score_trend.png")


# ------------------------------------------------
# PART 3 : VISUALIZATION 2 - STACKED BAR CHART
# ------------------------------------------------

# Group games by release year and score category.
# unstack() converts categories into separate columns for stacked plotting.
category_by_year = pd.crosstab(
    df["release_year"],
    df["score_category"]
).sort_index()

# Ensure all expected categories appear, even if a category has zero games.
category_order = ["Average", "Good", "Excellent"]
category_by_year = category_by_year.reindex(
    columns=category_order, fill_value=0
)

# Plot the number of Average, Good and Excellent games for each year.
ax = category_by_year.plot(
    kind="bar",
    stacked=True,
    figsize=(14, 7)
)
ax.set_title("Score Category Count Per Release Year")
ax.set_xlabel("Release Year")
ax.set_ylabel("Number of Games")
ax.legend(title="Score Category")
plt.xticks(rotation=90)
plt.tight_layout()

# Save the stacked bar chart.
plt.savefig(
    os.path.join(GRAPHS_FOLDER, "score_category_stacked.png"),
    dpi=300
)
plt.close()
print("Saved: graphs/score_category_stacked.png")


# ------------------------------------------------
# PART 3 : VISUALIZATION 3 - HISTOGRAM
# ------------------------------------------------

# A histogram shows how game scores are distributed across score ranges.
plt.figure(figsize=(10, 6))
plt.hist(df["score"].dropna().to_numpy(dtype=float), bins=20, edgecolor="black")
plt.title("Distribution of Game Scores")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.tight_layout()

# Save the histogram.
plt.savefig(
    os.path.join(GRAPHS_FOLDER, "score_distribution.png"),
    dpi=300
)
plt.close()
print("Saved: graphs/score_distribution.png")


# ------------------------------------------------
# PART 5 : INSIGHTS
# ------------------------------------------------

print("\n" + "=" * 65)
print("FINAL INSIGHTS")
print("=" * 65)

# Find the highest average-score year among years with at least 10 reviews.
if not yearly_scores.empty:
    best_year = yearly_scores.idxmax()
    best_average_score = yearly_scores.max()
    print(
        f"1. Highest average score year (10+ reviews): {best_year} "
        f"(average score = {best_average_score:.2f})"
    )

# Also report the raw highest year, while warning if it has very few reviews.
if not yearly_scores_all.empty:
    raw_best_year = yearly_scores_all.idxmax()
    raw_best_count = int(yearly_review_counts.loc[raw_best_year])
    print(
        f"   Raw highest year: {raw_best_year} "
        f"(average = {yearly_scores_all.max():.2f}, "
        f"reviews = {raw_best_count})"
    )
    if raw_best_count < 10:
        print("   Note: This raw result is based on fewer than 10 reviews "
              "and should not be treated as a reliable yearly trend.")

# Compare the first and last yearly averages with at least 10 reviews.
if len(yearly_scores) >= 2:
    first_year_score = yearly_scores.iloc[0]
    last_year_score = yearly_scores.iloc[-1]
    if last_year_score > first_year_score:
        trend = "increased"
    elif last_year_score < first_year_score:
        trend = "decreased"
    else:
        trend = "remained approximately the same"
    print(
        f"2. Average score overall {trend} from "
        f"{first_year_score:.2f} in {yearly_scores.index[0]} "
        f"to {last_year_score:.2f} in {yearly_scores.index[-1]}."
    )

# Compare average scores for Editor's Choice Yes and No.
editor_score_comparison = df.groupby("editors_choice")["score"].mean()
print("\nAverage score by Editor's Choice:")
print(editor_score_comparison)

# Calculate correlation between the numeric Editor's Choice flag and score.
correlation_data = df[["editors_choice_numeric", "score"]].dropna()
if (
    len(correlation_data) > 1
    and correlation_data["editors_choice_numeric"].nunique() > 1
):
    editor_score_correlation = correlation_data[
        "editors_choice_numeric"
    ].corr(correlation_data["score"])
    print(
        "\n3. Correlation between Editor's Choice and score:",
        f"{editor_score_correlation:.3f}"
    )
    print(
        "   A positive value means Editor's Choice games tend to have "
        "higher scores; correlation does not by itself prove causation."
    )
else:
    print(
        "\n3. Correlation could not be calculated because there are "
        "not enough valid Y/N Editor's Choice values."
    )

# Print the most common score category.
most_common_category = df["score_category"].value_counts().idxmax()
print(f"\nMost common score category: {most_common_category}")

print("\nAll 6 graphs have been saved successfully in the 'graphs' folder.")
print("PROJECT 2 - IGN GAME REVIEWS ANALYTICS COMPLETED.")
