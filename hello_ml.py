# Simple Machine Learning Example
# Author: Siddhi Kishor Dhote

from sklearn.linear_model import LinearRegression

# Sample training data
X = [[1], [2], [3], [4], [5]]
y = [3, 6, 9, 12, 15]

# Create and train model
model = LinearRegression()
model.fit(X, y)

# Predict
prediction = model.predict([[10]])

print("Prediction for input 10 is:", prediction[0])
