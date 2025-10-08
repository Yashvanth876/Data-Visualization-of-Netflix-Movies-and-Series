# step 1 : import required libraries

import pandas as pd
import matplotlib.pyplot as plt

# step 2 : load the data

df = pd.read_csv("netflix.csv")

# step 3 : clean the data

df = df.dropna(subset = ["type", "director", "cast", "country", "release_year", "rating", "duration"])  # drop all rows where the mentioned column has NaN

# step 4 : creating a bar graph to know countof movies versus tv shows

type_counts = df["type"].value_counts()   # this line counts how many times each unique value appears in the "type" column of the dataset
                                          # returns a series with values as index, and their counts as data
plt.figure(figsize = (6, 4))
plt.bar(type_counts.index, type_counts.values, color = ["skyblue", "orange"])
plt.title("Number of Movies vs TV Shows on Netflix")
plt.xlabel("Type of content")
plt.ylabel("Count of the content")
plt.tight_layout()
# plt.savefig("movie_vs_tvshow.png")
# plt.show()

# step 5 : creating a pie chart to visualise the rating percentage

rating_counts = df["rating"].value_counts()
plt.figure(figsize = (8, 6))
plt.pie(rating_counts, labels = rating_counts.index, autopct = "%1.1f%%", startangle = 90)
plt.title("Percentage of content rating")
plt.tight_layout()
# plt.savefig("content_ratings.png")
# plt.show()

# step 6 : creating a histogram to visualise the duration of movies

movie_df = df[df["type"] == "Movie"].copy()
movie_df["duration_int"] = movie_df["duration"].str.replace(" min", "").astype(int)
# this line creates a new column duration_int in the movie_df dataframe by extracting the numeric duration(in minutes) from the existing "duration" column

plt.figure(figsize = (8, 6))
plt.hist(movie_df["duration_int"], bins = 30, color = "purple", edgecolor = "black")
plt.title("Distribution of Movie Duration")
plt.xlabel("Duration (minutes)")
plt.ylabel("Number of Movies")
plt.tight_layout()
# plt.savefig("movie_duration.png")
# plt.show()

# step 7 : creating a scatter plot to visualise no.of shows released in a year

show_df = df[df["type"] == "TV Show"].copy()
release_counts = show_df["release_year"].value_counts().sort_index()
plt.figure(figsize = (10, 6))
plt.scatter(release_counts.index, release_counts.values, color = "blue", marker = "o")
plt.title("Release year vs Number of shows")
plt.xlabel("Release year")
plt.ylabel("Number of Shows")
plt.tight_layout()
# plt.savefig("releaseyear_vs_shows.png")
# plt.show()

# step 8 : creating a horizontal bar graph to visualise top 10 country which have produced the maximum content

country_counts = df["country"].value_counts().head(10)
plt.figure(figsize = (8, 6))
plt.barh(country_counts.index, country_counts.values, color = "red")
plt.title("Top 10 countries producing the most content")
plt.xlabel("Number of movies and shows")
plt.ylabel("Country")
plt.tight_layout()
# plt.savefig("top10_countries.png")
# plt.show()

# step 9 : creating a plot with subplots

content_by_year = df.groupby(["release_year", "type"]).size().unstack().fillna(0)
fig, ax = plt.subplots(1, 2, figsize = (12, 5))

# first subplot : movies over the years
ax[0].plot(content_by_year.index, content_by_year["Movie"], color = "blue")
ax[0].set_title("Movies released per year")
ax[0].set_xlabel("Year")
ax[0].set_ylabel("Number of movies")

# second subplot : tv shows over the years
ax[1].plot(content_by_year.index, content_by_year["TV Show"], color = "teal")
ax[1].set_title("TV Shows released per year")
ax[1].set_xlabel("Year")
ax[1].set_ylabel("Number of TV Shows")

fig.suptitle("Comparison of Movies and TV Shows released over years in Netflix")

plt.tight_layout()
plt.savefig("content_over_years.png")
plt.show()