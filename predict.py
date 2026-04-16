import joblib
import numpy as np

# Load model and scaler
model = joblib.load("model/heart_model.pkl")
scaler = joblib.load("model/scaler.pkl")

# Example input (same order as training data)
sample = np.array([[50, 1, 120, 200, 1, 0, 1, 150, 0, 2.3, 0, 0, 1]])

# Scale input
sample = scaler.transform(sample)

# Predict
prediction = model.predict(sample)

if prediction[0] == 1:
    print("High Risk of Heart Disease")
else:
    print("Low Risk of Heart Disease")