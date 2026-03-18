# Indian Cinema Data Analysis (1950–2019)

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.0-green)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7-orange)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

## Overview
Exploratory Data Analysis (EDA) on 4316 Indian films spanning 70 years.
This project demonstrates data cleaning, transformation, statistical analysis 
and visualisation on a real-world dataset using Python.

## Problem Statement
Raw film data is unstructured and difficult to interpret.
This project applies data science techniques to extract measurable insights 
about production trends, quality metrics and actor performance across decades.

## Dataset
| Property | Value |
|----------|-------|
| Source | TIMDB — Indian Movie Database |
| Size | 4316 rows × 18 columns |
| Period | 1950 – 2019 |
| Key Features | title, year, genre, imdb_rating, imdb_votes, actors |

## Technical Approach

### 1. Data Cleaning
- Converted `year_of_release` from string to numeric type
- Handled missing values using `dropna()` on critical columns
- Removed duplicate entries
- Stripped whitespace from multi-value actor column

### 2. Feature Engineering
- Created `decade` column using integer division:
```python
  df['decade'] = (df['year_of_release'] // 10) * 10
```
- Exploded pipe-separated actor strings into individual rows:
```python
  all_actors = df['actors'].str.split('|').explode()
```

### 3. Analysis
- Grouped data by decade using `groupby()`
- Calculated production volume and average ratings per decade
- Ranked actors by total film appearances using `value_counts()`

## Results

| Metric | Finding |
|--------|---------|
| Total movies analysed | 4316 |
| Year range | 1950 – 2019 |
| Highest rated film | 9.4 / 10 |
| Average IMDB rating | 5.91 / 10 |
| Most prolific actor | Shakti Kapoor (281 films) |
| Production growth | 224 films (1950s) → 899 films (2010s) |

## Visualisations

### Production volume per decade
![Movies Per Decade](chart1_movies_per_decade.png)

### Average IMDB rating per decade
![Ratings Per Decade](chart2_ratings_per_decade.png)

### Top 10 most prolific actors
![Top Actors](chart3_top_actors.png)

## Key Insights
- Bollywood production grew by **300%** from 1950s to 2010s
- Films from 1960s–1970s score consistently higher on IMDB than modern films
- Classic films maintain high ratings decades after release (Sholay 1975 → 8.2)
- Top 10 actors each appeared in 198–281 films across 40+ year careers

## Tech Stack
```
Python 3.13
├── pandas      — data loading, cleaning, transformation
├── matplotlib  — data visualisation
└── seaborn     — chart styling
```

## How To Run
bash
git clone https://github.com/YOUR_USERNAME/indian-cinema-analysis
cd indian-cinema-analysis
pip install pandas matplotlib seaborn
python analysis.py

## Skills Demonstrated
- Exploratory Data Analysis (EDA)
- Data cleaning and preprocessing
- Feature engineering
- Statistical aggregation
- Data visualisation

---

