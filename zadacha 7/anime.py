import pandas as pd
df = pd.read_csv(
    r'data\anime-dataset-2023.csv',
    na_values=['UNKNOWN'],
    usecols=['Genres', 'Score'],
).dropna()
df['Score'] = df['Score'].astype(float)
splited = df.assign(Genre=df['Genres'].str.split(',')).explode('Genre')
splited['Genre'] = splited['Genre'].str.strip()
average_genre = (
    splited.groupby('Genre', as_index=False)['Score']
    .mean()
    .sort_values(by='Score', ascending=False, ignore_index=True)
)
print(average_genre)