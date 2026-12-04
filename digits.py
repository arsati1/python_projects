import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import cross_val_score, train_test_split, StratifiedKFold
from sklearn.svm import SVC

numbers = load_digits()
X = numbers.data
y = numbers.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.4, stratify = y, random_state = 43)
model = SVC()
model.fit(X_train, y_train)
print(model.score(X_test, y_test) * 100)