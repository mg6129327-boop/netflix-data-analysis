import pandas as pd
import matplotlib.pyplot as plt

# load
df = pd.read_csv('netflix_titles.csv')

# cleaning
df['director'].fillna('Unknown', inplace=True)
df['cast'].fillna('Unknown', inplace=True)
df['country'].fillna('Unknown', inplace=True)
df.dropna(subset=['rating', 'duration', 'date_added'], inplace=True)
df['date_added'] = pd.to_datetime(df['date_added'].str.strip())

# Analysis - 1 Movies vs TV Shows    
type_count = df['type'].value_counts()
plt.figure(figsize=(6,6))
plt.pie(type_count, labels=type_count.index, autopct='%1.1f%%', colors=['#E50914', '#221F1F'])
plt.title('Distribution of Content Types on Netflix')
plt.savefig('movies_vs_tvshows.png', dpi=150, bbox_inches='tight')
plt.show()

# Analysis - 2 Top 10 Countries
df['main_country'] = df['country'].str.split(',').str[0].str.strip()
top_countries = df['main_country'].value_counts().head(10)
plt.figure(figsize=(10,6))
top_countries.plot(kind='bar', color='#E50914')
plt.title('Top 10 Countries by Number of Titles on Netflix')
plt.xlabel('Country')
plt.ylabel('Number of Titles')
plt.tight_layout()
plt.savefig('top_10_countries.png', dpi=150, bbox_inches='tight')
plt.show()

# Analysis - 3 Content added per year 
df['year_added'] = df['date_added'].dt.year
yearly = df['year_added'].value_counts().sort_index()
print(yearly)
plt.figure(figsize=(12,5))
plt.plot(yearly.index, yearly.values, color='#E50914', marker='o', linewidth=2)
plt.title('Number of Titles Added to Netflix Each Year')
plt.xlabel('year')
plt.ylabel('Number of Titles')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('titles_added_per_year.png', dpi=150, bbox_inches='tight')
plt.show()

# Analysis - Ratings Distribution
rating_count = df['rating'].value_counts()
plt.figure(figsize=(10,5))
rating_count.plot(kind='bar', color='#E50914', edgecolor='black')
plt.title('Distribution of Ratings on Netflix')
plt.xlabel('Rating')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('ratings_distribution.png', dpi=150, bbox_inches='tight')           
plt.show()

# Genre Analysis
from collections import Counter
all_genres = df['listed_in'].str.split(',').explode().str.strip()
top_genres = pd.Series(Counter(all_genres)).sort_values(ascending=False).head(10)
print(top_genres)
plt.figure(figsize=(10, 6))
top_genres.plot(kind='barh', color='#E50914')
plt.title('Top 10 Genres on Netflix')
plt.xlabel('Number of Titles')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('top_genres.png', dpi=150, bbox_inches='tight')
plt.show()
