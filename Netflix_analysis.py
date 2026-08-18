# ============================================================
# NETFLIX DATA ANALYSIS PROJECT
# ============================================================

print("Netflix Data Analysis Project Started")

# ============================================================
# 1. IMPORT LIBRARIES
# ============================================================

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# 2. PROJECT SETTINGS
# ============================================================

CHART_FOLDER = "charts"

# Create charts folder if it does not exist
os.makedirs(CHART_FOLDER, exist_ok=True)

sns.set_theme(style="whitegrid")


# ============================================================
# 3. LOAD DATASET
# ============================================================

df = pd.read_csv("netflix_titles.csv")

print("\nPandas Version:", pd.__version__)

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()


# ============================================================
# 4. DATA CLEANING
# ============================================================

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())


# Fix incorrect values in rating column
# These values are actually movie durations
wrong_ratings = ["74 min", "84 min", "66 min"]

for value in wrong_ratings:
    mask = df["rating"] == value
    df.loc[mask, "duration"] = value
    df.loc[mask, "rating"] = "Not Rated"


# Fill missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["date_added"] = df["date_added"].fillna("Not Available")
df["rating"] = df["rating"].fillna("Not Rated")
df["duration"] = df["duration"].fillna("Not Available")


print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


# Check duplicate rows
duplicate_count = df.duplicated().sum()

print("\nDuplicate Rows:", duplicate_count)


# ============================================================
# 5. CONTENT TYPE ANALYSIS
# ============================================================

type_counts = df["type"].value_counts()

type_percentage = (
    df["type"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print("\nContent Type:")
print(type_counts)

print("\nContent Type Percentage:")
print(type_percentage)


# ============================================================
# 6. MOVIES VS TV SHOWS - CHART
# ============================================================

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="type")

plt.title("Netflix Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "movies_vs_tvshows.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ============================================================
# 7. RELEASE YEAR ANALYSIS
# ============================================================

year_counts = (
    df["release_year"]
    .value_counts()
    .sort_index()
)

print("\nContent by Release Year:")
print(year_counts)


# Release year trend
plt.figure(figsize=(12, 6))

plt.plot(
    year_counts.index,
    year_counts.values,
    marker="o"
)

plt.title("Netflix Content by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "content_by_release_year.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ============================================================
# 8. RATING ANALYSIS
# ============================================================

rating_counts = df["rating"].value_counts()

print("\nContent by Rating:")
print(rating_counts)


top_ratings = rating_counts.head(8)

plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    y="rating",
    order=rating_counts.head(10).index
)

plt.title("Top 10 Netflix Content Ratings")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "top_ratings.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ============================================================
# 9. COUNTRY ANALYSIS
# ============================================================

country_counts = (
    df["country"]
    .str.split(", ")
    .explode()
    .value_counts()
)

print("\nTop 10 Countries:")
print(country_counts.head(10))


top_countries = (
    country_counts[country_counts.index != "Unknown"]
    .head(10)
)


plt.figure(figsize=(10, 6))

top_countries.sort_values().plot(kind="barh")

plt.title("Top 10 Countries by Netflix Titles")
plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "top_countries.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ============================================================
# 10. GENRE ANALYSIS
# ============================================================

genre_counts = (
    df["listed_in"]
    .str.split(", ")
    .explode()
    .value_counts()
)

print("\nTop 10 Genres:")
print(genre_counts.head(10))


top_genres = genre_counts.head(10)


plt.figure(figsize=(10, 6))

top_genres.sort_values().plot(kind="barh")

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "top_genres.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ============================================================
# 11. MOVIE VS TV SHOW GENRE ANALYSIS
# ============================================================

movie_genres = (
    df[df["type"] == "Movie"]["listed_in"]
    .str.split(", ")
    .explode()
    .value_counts()
)

tv_genres = (
    df[df["type"] == "TV Show"]["listed_in"]
    .str.split(", ")
    .explode()
    .value_counts()
)


print("\nTop 10 Movie Genres:")
print(movie_genres.head(10))

print("\nTop 10 TV Show Genres:")
print(tv_genres.head(10))


# Movie genres chart
plt.figure(figsize=(10, 6))

movie_genres.head(10).sort_values().plot(kind="barh")

plt.title("Top 10 Movie Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "top_movie_genres.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# TV show genres chart
plt.figure(figsize=(10, 6))

tv_genres.head(10).sort_values().plot(kind="barh")

plt.title("Top 10 TV Show Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "top_tvshow_genres.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ============================================================
# 12. MOVIE DURATION & TV SHOW SEASONS
# ============================================================

movies = df[df["type"] == "Movie"].copy()

tv_shows = df[df["type"] == "TV Show"].copy()


# Movie duration in minutes
movies["duration_min"] = (
    movies["duration"]
    .str.replace(" min", "", regex=False)
    .replace("Not Available", pd.NA)
    .astype(float)
)


# TV show seasons
tv_shows["seasons"] = (
    tv_shows["duration"]
    .str.extract(r"(\d+)")
    .astype(float)
)


print("\nMovie Duration Summary:")
print(movies["duration_min"].describe())

print("\nTV Show Seasons Summary:")
print(tv_shows["seasons"].describe())


# Movie duration chart
plt.figure(figsize=(10, 6))

movies["duration_min"].dropna().plot(
    kind="hist",
    bins=20
)

plt.title("Distribution of Movie Durations")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Movies")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "movie_duration.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# TV show seasons chart
plt.figure(figsize=(10, 6))

tv_shows["seasons"].dropna().value_counts().sort_index().plot(
    kind="bar"
)

plt.title("TV Shows by Number of Seasons")
plt.xlabel("Number of Seasons")
plt.ylabel("Number of TV Shows")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "tv_show_seasons.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ============================================================
# 13. CONTENT ADDED TO NETFLIX BY YEAR
# ============================================================

# Convert date_added to datetime
df["date_added_dt"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)


df["added_year"] = df["date_added_dt"].dt.year
df["added_month"] = df["date_added_dt"].dt.month


added_year_counts = (
    df["added_year"]
    .value_counts()
    .sort_index()
)


print("\nContent Added by Year:")
print(added_year_counts)


# Content added by year chart
plt.figure(figsize=(12, 6))

plt.plot(
    added_year_counts.index,
    added_year_counts.values,
    marker="o"
)

plt.title("Netflix Content Added by Year")
plt.xlabel("Year Added")
plt.ylabel("Number of Titles")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "content_added_by_year.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ============================================================
# 14. MOVIES VS TV SHOWS BY RELEASE YEAR
# ============================================================

movie_year_counts = (
    df[df["type"] == "Movie"]["release_year"]
    .value_counts()
    .sort_index()
)

tv_year_counts = (
    df[df["type"] == "TV Show"]["release_year"]
    .value_counts()
    .sort_index()
)


year_comparison = pd.DataFrame({
    "Movies": movie_year_counts,
    "TV Shows": tv_year_counts
}).fillna(0)


print("\nMovies vs TV Shows by Release Year:")
print(year_comparison.tail(10))


# Recent years comparison
recent_years = year_comparison.loc[2015:2021]


plt.figure(figsize=(12, 6))

plt.plot(
    recent_years.index,
    recent_years["Movies"],
    marker="o",
    label="Movies"
)

plt.plot(
    recent_years.index,
    recent_years["TV Shows"],
    marker="o",
    label="TV Shows"
)

plt.title("Movies vs TV Shows by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.legend()

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "movies_vs_tvshows_by_year.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ============================================================
# 15. FINAL PROJECT SUMMARY
# ============================================================

print("\n" + "=" * 60)
print("PROJECT COMPLETED SUCCESSFULLY")
print("=" * 60)

print(f"\nTotal Titles: {len(df):,}")

print(
    f"Movies: {type_counts.get('Movie', 0):,} "
    f"({type_percentage.get('Movie', 0):.2f}%)"
)

print(
    f"TV Shows: {type_counts.get('TV Show', 0):,} "
    f"({type_percentage.get('TV Show', 0):.2f}%)"
)

print(
    f"\nTop Country: "
    f"{top_countries.index[0]} "
    f"({top_countries.iloc[0]:,} titles)"
)

print(
    f"Top Genre: "
    f"{top_genres.index[0]} "
    f"({top_genres.iloc[0]:,} titles)"
)

print(
    f"Most Common Rating: "
    f"{rating_counts.index[0]} "
    f"({rating_counts.iloc[0]:,} titles)"
)

print("\nCharts saved in:", CHART_FOLDER)

print("\nNetflix Data Analysis Project Finished!")
