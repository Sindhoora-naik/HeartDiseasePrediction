import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score

import pickle

# Load dataset

data = pd.read_csv("heart.csv")

# Features and Target

X = data.drop("target", axis=1)

y = data["target"]

# Split dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

# Train

model.fit(X_train, y_train)

# Predict

y_pred = model.predict(X_test)

# Accuracy

accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy * 100)

# Save model

pickle.dump(model, open("heart_model.pkl", "wb"))

print("✅ Model Saved")