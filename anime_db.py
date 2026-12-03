import pandas as pd
top = 10
minimum = 20
anime = pd.read_csv(r'anime-dataset-2023.csv')
anime = anime[['Name', 'Score']]
# print(anime)
anime = anime[anime['Score'] != 'UNKNOWN']
anime['Score'] = anime['Score'].astype(float)
anime['Word'] = anime['Name'].str.lower().str.split()
all_words = anime.explode('Word')
all_words = all_words[all_words['Word'].str.len() > 2]
#print(all_words[['Name', 'Word', 'Score']].head(50))
average = all_words.groupby('Word')['Score'].mean().sort_values(ascending = False)
counter = all_words.groupby('Word')['Score'].count()
popular = average[counter >= minimum]
print(popular.head(top))

