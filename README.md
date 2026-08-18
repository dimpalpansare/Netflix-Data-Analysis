# Netflix Data Analysis using Python

## Project Overview

This project analyzes the Netflix Titles dataset using Python to understand the content available on Netflix and identify useful patterns and trends.

The project covers data cleaning, exploratory data analysis (EDA), statistical summaries, and data visualization using Python.

## Dataset

The dataset contains information about Netflix Movies and TV Shows, including:

* Title
* Content Type
* Director
* Cast
* Country
* Date Added
* Release Year
* Rating
* Duration
* Genre
* Description

**Dataset size:** 8,807 titles and 12 columns.

## Tools & Technologies

* Python
* Pandas
* Matplotlib
* Seaborn
* VS Code

## Data Cleaning

The following data-cleaning steps were performed:

* Checked dataset shape and column information
* Identified missing values
* Handled missing values using appropriate replacements
* Checked for duplicate rows
* Corrected inconsistent rating values
* Converted `date_added` into datetime format
* Extracted year and month from the date
* Prepared country and genre data for analysis
* Separated Movies and TV Shows for specific analysis

After cleaning, there were **0 missing values** and **0 duplicate rows**.

## Exploratory Data Analysis

The project analyzes:

* Movies vs TV Shows
* Content distribution by release year
* Content ratings
* Top countries by number of titles
* Top Netflix genres
* Top Movie genres
* Top TV Show genres
* Movie duration
* TV Show seasons
* Content added by year
* Movies vs TV Shows by release year

## Key Insights

* Netflix contains **8,807 titles** in the dataset.
* **6,131 titles (69.62%)** are Movies.
* **2,676 titles (30.38%)** are TV Shows.
* The **United States** has the highest number of titles with **3,689**.
* **International Movies** is the largest genre category with **2,752 titles**.
* **TV-MA** is the most common content rating with **3,207 titles**.
* The average movie duration is approximately **99.6 minutes**.
* The average number of seasons for TV Shows is approximately **1.76**.
* The highest number of titles were added in **2019**, with **1,999 titles** in the dataset.

## Visualizations

The project includes visualizations created using Matplotlib and Seaborn.

The charts cover:

* Movies vs TV Shows
* Netflix content by release year
* Content ratings
* Top countries
* Top genres
* Movie and TV Show genre comparison
* Movie duration distribution
* TV Show seasons
* Content added by year
* Movies vs TV Shows by release year

All generated charts are available in the `charts` folder.

## Project Structure

```text
Netflix-Data-Analysis/
│
├── Netflix_analysis.py
├── netflix_titles.csv
├── charts/
│   ├── Movies vs TV Shows chart
│   ├── Ratings chart
│   ├── Countries chart
│   ├── Genres chart
│   └── Other analysis charts
│
└── README.md
```

## How to Run

1. Clone or download the repository.
2. Make sure Python is installed.
3. Install the required libraries:

```bash
pip install pandas matplotlib seaborn
```

4. Keep `netflix_titles.csv` in the same folder as `Netflix_analysis.py`.
5. Run the Python file:

```bash
python Netflix_analysis.py
```

## Project Outcome

This project demonstrates an end-to-end Python data analysis workflow:

**Data → Cleaning → Exploration → Visualization → Insights**

It helped analyze Netflix's content library and identify patterns in content type, ratings, genres, countries, release years, and content additions.

