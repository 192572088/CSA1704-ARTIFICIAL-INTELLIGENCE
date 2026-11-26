
from sklearn.tree import DecisionTreeClassifier

X = [[1], [2], [3], [4]]
y = ['Low', 'Low', 'High', 'High']

model = DecisionTreeClassifier(random_state=0)
model.fit(X, y)

print("Prediction:", model.predict([[3]])[0])
