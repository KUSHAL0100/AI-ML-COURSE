
import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.datasets import fetch_openml

data = fetch_openml('titanic', version=1, as_frame=True)
X = data.data
y = data.target

print(data.feature_names)
print(data.target_names)

# Fill missing values
X = X.dropna()


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=0
)

model = DecisionTreeClassifier(
    criterion='gini',
    max_depth=4,
    random_state=42
)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Accuracy score:", accuracy_score(y_test, y_pred))

importance = model.feature_importances_
print("Feature importance:", importance)
