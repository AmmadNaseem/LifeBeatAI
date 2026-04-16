import streamlit as st
import joblib
import pandas as pd

# Load
model = joblib.load("model/heart_model.pkl")
scaler = joblib.load("model/scaler.pkl")
features = joblib.load("model/features.pkl")

st.title("❤️ LifeBeatAI - Heart Disease Prediction")

# Inputs
age = st.number_input("Age", 1, 120, 30)
gender = st.selectbox("Gender", ["Male", "Female"])
ap_hi = st.number_input("Systolic BP", 80, 200, 120)
ap_lo = st.number_input("Diastolic BP", 60, 140, 80)

chol = st.selectbox("Cholesterol", ["Normal", "Above Normal", "High"])
gluc = st.selectbox("Glucose", ["Normal", "Above Normal", "High"])

smoke = st.selectbox("Smoke", ["No", "Yes"])
alco = st.selectbox("Alcohol", ["No", "Yes"])
active = st.selectbox("Active", ["Yes", "No"])

# Convert values
gender = 1 if gender == "Male" else 0
chol = {"Normal": 1, "Above Normal": 2, "High": 3}[chol]
gluc = {"Normal": 1, "Above Normal": 2, "High": 3}[gluc]
smoke = 1 if smoke == "Yes" else 0
alco = 1 if alco == "Yes" else 0
active = 1 if active == "Yes" else 0

if st.button("Predict"):

    input_data = {
        "age": age,
        "gender": gender,
        "ap_hi": ap_hi,
        "ap_lo": ap_lo,
        "cholesterol": chol,
        "gluc": gluc,
        "smoke": smoke,
        "alco": alco,
        "active": active
    }

    input_df = pd.DataFrame([input_data])

    # 🔥 FIX ORDER HERE
    input_df = input_df.reindex(columns=features, fill_value=0)

    input_scaled = scaler.transform(input_df)
    prediction = model.predict(input_scaled)

    if prediction[0] == 1:
        st.error("⚠️ High Risk of Heart Disease")
    else:
        st.success("❤️ Low Risk of Heart Disease")