print("Program started")

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("data.csv")

# Features (input)
X = data[["study_hours", "sleep_hours", "attendance"]]

# Target (output)
y = data["marks"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
prediction = model.predict([[4, 10, 90]])

# Print result
print("Predicted Marks:", prediction[0])