import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

wine = pd.read_csv(r'winequality-red.csv')
print(wine.head())
print(wine.shape)
wine2 = wine.drop_duplicates()
print(wine2.shape)
print(wine2['quality'].value_counts())

X = wine2.drop('quality', axis=1)
y = wine2['quality']
X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.3, random_state=42
)
print(X_train.shape, X_test.shape)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
prediction = model.predict(X_test)
prediction = np.zeros(len(prediction))
prediction += 6
# print(prediction)
# print(type(prediction))
print((abs(y_test - prediction) <= 1).mean() * 100)