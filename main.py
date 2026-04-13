import pandas as pd
import matplotlib.pyplot as plt


df =pd.read_csv('Amazon-books.csv')

print(df.head())
print(df.shape)
print(df.columns)
print(df.describe())

df.drop_duplicates(inplace=True)
df.rename(columns={"Name": "Title", "Year": "Publication Year", "User Rating": "Rating"},inplace=True)

df["Price"]=df["Price"].astype(float)

author_counts= df['Author'].value_counts()
print(author_counts)
avg_rating_by_genre = df.groupby('Genre')['Rating'].mean()
print(avg_rating_by_genre)

author_counts.head(10).to_csv("top_authors.csv")

avg_rating_by_genre.to_csv("avg_rating_by_genre.csv")

df["Genre"].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title('Distribution of Book Genres')
plt.show()
plt.savefig('genre_distribution.png')

df["Author"].value_counts().head(10).plot(kind='bar')
plt.title('Top 10 Authors by Book Count')
plt.show()
plt.savefig('top_authors.png')