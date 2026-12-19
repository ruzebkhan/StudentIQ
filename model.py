
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import pickle

# Load dataset
data = pd.read_csv("dataset.csv")

# Input features
X = data[[
    "study_hours",
    "attendance",
    "previous_score",
    "sleep_hours"
]]

# Target
y = data["final_score"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train AI model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)
error = mean_absolute_error(y_test, predictions)

print("Model training completed!")
print("Mean Absolute Error:", round(error, 2))

# Save trained model
with open("student_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved successfully!")
