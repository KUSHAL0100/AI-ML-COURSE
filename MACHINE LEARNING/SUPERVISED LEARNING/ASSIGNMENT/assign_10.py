import math
import pandas as pd
from sklearn.linear_model import LogisticRegression
def sigmoid(x):
    return 1/(1+ math.exp(-x))

print("sigmoid(-2)",sigmoid(-2))
print("sigmoid(0)",sigmoid(0))
print("sigmoid(-3)",sigmoid(-3))

data = {
    'likes': [100, 250, 500, 150, 800, 50, 700, 300, 900, 200],
    'has_caption': [1, 1, 1, 0, 1, 0, 1, 0, 1, 0],
    'viral': [0, 0, 1, 0, 1, 0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

# Select features and target
X = df[['likes', 'has_caption']]
y = df['viral']

# Create and train the model
model = LogisticRegression()
model.fit(X, y)

print("Model coefficient: ",model.coef_)
print("Model Intercept:", model.intercept_)