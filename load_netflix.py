import sqlite3
import pandas as pd

df = pd.read_csv('netflix_titles.csv')
df['director'].fillna('Unknown', inplace=True)
df['cast'].fillna('Unknown', inplace=True)
df['country'].fillna('Unknown', inplace=True)
df.dropna(subset=['rating', 'duration', 'date_added'], inplace=True)

conn = sqlite3.connect('netflix.db')
df.to_sql('netflix', conn, if_exists='replace', index=False)
print("Data loaded:", pd.read_sql("SELECT COUNT(*) FROM netflix", conn))
conn.close()