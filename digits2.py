from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

numbers = load_digits()
X = numbers.data
y = numbers.target
# for i in range(43):
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.25, random_state = 37)
model = SVC()
model.fit(X_train, y_train)
a = model.score(X_test, y_test) * 100
    # if a > 99:
    #     print(i)
print(a)