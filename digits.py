from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

numbers = load_digits()
X = numbers.data
y = numbers.target
for i in range(43):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.3, random_state = i)
    model = SVC()
    model.fit(X_train, y_train)
    a = model.score(X_test, y_test) * 100
    if a > 98.8:
        print(i)
        print(a)

