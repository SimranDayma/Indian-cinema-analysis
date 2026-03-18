# ============================================
# INDIAN CINEMA ANALYSIS (1950-2019)
# By Sim
# ============================================

# Step 1 — Import libraries
# Think of libraries as toolboxes
# pandas  = toolbox for working with data (like Excel but in Python)
# matplotlib = toolbox for making charts and graphs
# seaborn = toolbox for making beautiful charts (built on top of matplotlib)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================
# Step 2 — Load the dataset
# ============================================

# pd.read_csv() opens the CSV file and loads it into Python
# We store it in a variable called 'df'
# 'df' stands for DataFrame — which is just a table with rows and columns
# Think of it exactly like an Excel sheet inside Python!

df = pd.read_csv('bollywood_full.csv')

# ============================================
# Step 3 — Explore the data
# ============================================

# Let's see what's inside!

print("=== FIRST 5 ROWS ===")
print(df.head())          # shows first 5 rows of the table

print("\n=== SHAPE OF DATA ===")
print(df.shape)           # shows (number of rows, number of columns)
                          # like asking "how big is this table?"

print("\n=== COLUMN NAMES ===")
print(df.columns.tolist()) # shows all column names

print("\n=== BASIC INFO ===")
print(df.info())          # shows column names + data types + missing values

print("\n=== BASIC STATISTICS ===")
print(df.describe())      # shows min, max, average etc for number columns

# ============================================
# Step 4 — Clean the data
# ============================================

# Before we analyse anything we need to CLEAN the data
# Real datasets are always messy — missing values, wrong formats etc
# This is called "Data Cleaning" — a HUGE part of real data science work

# First let's see the year_of_release column more clearly
print("=== SAMPLE YEARS ===")
print(df['year_of_release'].head(10))

# The year column might have extra spaces or be stored as text
# Let's convert it to a proper number so we can do math with it
df['year_of_release'] = pd.to_numeric(df['year_of_release'], errors='coerce')
# errors='coerce' means — if something can't be converted to number, just make it NaN (empty)
# NaN stands for "Not a Number" — it's Python's way of saying "missing value"

# Now drop rows where rating or year is missing
# dropna() removes rows with missing values
# subset means "only check these specific columns"
df = df.dropna(subset=['imdb_rating', 'year_of_release'])

print("\n=== AFTER CLEANING ===")
print(f"Total movies remaining: {len(df)}")
print(f"Years range: {int(df['year_of_release'].min())} to {int(df['year_of_release'].max())}")
print(f"Highest rated movie score: {df['imdb_rating'].max()}")
print(f"Average movie rating: {df['imdb_rating'].mean():.2f}")

# ============================================
# Step 5 — Find the best movies!
# ============================================

# Sort movies by rating — highest first
# sort_values() sorts the dataframe by a column
# ascending=False means highest first (descending order)
top_movies = df.sort_values('imdb_rating', ascending=False).head(10)

print("\n=== TOP 10 HIGHEST RATED INDIAN MOVIES ===")
for index, row in top_movies.iterrows():
    print(f"{row['title_x']} ({int(row['year_of_release'])}) — Rating: {row['imdb_rating']}")

# ============================================
# Step 6 — Search for a specific movie!
# ============================================

# Let's search for a movie — change the name to any movie you like!
search = df[df['title_x'].str.contains('Sholay', case=False, na=False)]
print("\n=== SEARCHING FOR SHOLAY ===")
print(search[['title_x', 'year_of_release', 'imdb_rating', 'genres']])


# ============================================
# Step 7 — Make your first chart!
# ============================================

# seaborn has a style called 'darkgrid' that makes charts look clean
sns.set_style("darkgrid")

# -----------------------------------------------
# CHART 1: How many movies were made each decade?
# -----------------------------------------------

# First create a new column called 'decade'
# // means integer division — so 1975 // 10 = 197, then * 10 = 1970
# This groups every year into its decade!
df['decade'] = (df['year_of_release'] // 10) * 10

# Count how many movies per decade
# value_counts() counts how many times each value appears
# sort_index() sorts by decade (1950, 1960, 1970...)
movies_per_decade = df['decade'].value_counts().sort_index()

print("=== MOVIES PER DECADE ===")
print(movies_per_decade)

# Now make the chart!
plt.figure(figsize=(10, 6))
# figsize=(10,6) means the chart is 10 inches wide and 6 inches tall

plt.bar(movies_per_decade.index,   # x axis = decades
        movies_per_decade.values,  # y axis = number of movies
        color='orange',
        edgecolor='black',
        width=8)                   # width of each bar

# Add labels and title — always label your charts!
plt.title('Number of Bollywood Movies Per Decade (1950-2019)', fontsize=16)
plt.xlabel('Decade', fontsize=12)
plt.ylabel('Number of Movies', fontsize=12)

# Add the exact number on top of each bar
for i, value in enumerate(movies_per_decade.values):
    plt.text(movies_per_decade.index[i],  # x position
             value + 5,                   # y position (slightly above bar)
             str(value),                  # the text to show
             ha='center',                 # center aligned
             fontsize=10)

plt.tight_layout()  # makes sure nothing gets cut off
plt.savefig('chart1_movies_per_decade.png')  # saves the chart as an image file!
plt.show()          # displays the chart on screen

print("Chart 1 saved!")

# -----------------------------------------------
# CHART 2: Average rating per decade
# -----------------------------------------------

avg_rating_per_decade = df.groupby('decade')['imdb_rating'].mean()
# groupby() groups data by decade
# then we calculate mean (average) rating for each group

plt.figure(figsize=(10, 6))
plt.plot(avg_rating_per_decade.index,   # x axis = decades
         avg_rating_per_decade.values,  # y axis = average rating
         marker='o',                    # 'o' puts a circle at each point
         color='red',
         linewidth=2,
         markersize=8)

plt.title('Average IMDB Rating of Bollywood Movies Per Decade', fontsize=16)
plt.xlabel('Decade', fontsize=12)
plt.ylabel('Average IMDB Rating', fontsize=12)
plt.ylim(0, 10)    # y axis goes from 0 to 10 (rating scale)

plt.tight_layout()
plt.savefig('chart2_ratings_per_decade.png')
plt.show()

print("Chart 2 saved!")

# ============================================
# CHART 3 — Top 10 Most Prolific Actors
# ============================================

# The actors column looks like "Actor1|Actor2|Actor3"
# We need to split each row by "|" to get individual actors
# This is called "exploding" a column

# Step 1 — Drop rows where actors column is empty
actors_df = df.dropna(subset=['actors'])

# Step 2 — Split the actors column by "|" and explode
# split('|') turns "Amitabh|Dharmendra" into ["Amitabh", "Dharmendra"]
# explode() creates a separate row for each actor
all_actors = actors_df['actors'].str.split('|').explode()

# Step 3 — Clean up extra spaces around names
all_actors = all_actors.str.strip()

# Step 4 — Count how many movies each actor appeared in
actor_counts = all_actors.value_counts().head(10)

print("=== TOP 10 MOST PROLIFIC ACTORS ===")
print(actor_counts)

# Step 5 — Make the chart!
plt.figure(figsize=(12, 7))

# barh means horizontal bar chart — easier to read long names!
plt.barh(actor_counts.index[::-1],    # [::-1] reverses so highest is on top
         actor_counts.values[::-1],
         color='crimson',
         edgecolor='black')

plt.title('Top 10 Most Prolific Bollywood Actors (1950-2019)', fontsize=16)
plt.xlabel('Number of Movies', fontsize=12)
plt.ylabel('Actor', fontsize=12)

# Add numbers at the end of each bar
for i, value in enumerate(actor_counts.values[::-1]):
    plt.text(value + 1,    # slightly to the right of bar end
             i,            # same height as bar
             str(value),
             va='center',  # vertically centered
             fontsize=10)

plt.tight_layout()
plt.savefig('chart3_top_actors.png')
plt.show()
print("Chart 3 saved!")