# Importing necessary libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Import the dataset using Pandas
url = 'https://drive.google.com/file/d/1ZIMKkik1Bjdo3qeXAIE7VrI9XMP1gZ-S/view'  # Replace with the actual dataset link
df = pd.read_csv(url)


print(df.head(3))
print(df.tail(3))

print(df.info())

print(df.isnull().sum())

subset_df = df.iloc[40:75]

highest_votes_movie = df.loc[df['Votes'].idxmax()]
print(highest_votes_movie)

plt.figure(figsize=(12, 6))
sns.boxplot(data=df[['IMDB_Rating', 'Runtime']])
plt.title('Boxplot of IMDB Rating and Runtime')
plt.show()

plt.figure(figsize=(10, 6))
plt.scatter(df['Runtime'], df['IMDB_Rating'])
plt.title('Relationship between IMDB Rating and Runtime')
plt.xlabel('Runtime')
plt.ylabel('IMDB Rating')
plt.show()

plt.figure(figsize=(12, 6))
sns.histplot(df['IMDB_Rating'], bins=20, kde=True)
plt.title('Distribution of IMDB Rating')
plt.show()

plt.figure(figsize=(12, 6))
sns.histplot(df['Runtime'], bins=20, kde=True)
plt.title('Distribution of Runtime')
plt.show()

plt.figure(figsize=(12, 6))
sns.countplot(data=df, x='Rating')
plt.title('Count of Movies by Rating')
plt.xticks(rotation=45)
plt.show()
