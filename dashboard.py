import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("models/model.pkl")

st.set_page_config(page_title="Predictive Maintenance", layout="centered")

st.title("🔧 AI-Powered Predictive Maintenance")
st.write("Enter sensor values to predict machine failure.")

# Input sliders
temperature = st.slider("Temperature (°C)", 0, 120, 60)
vibration = st.slider("Vibration Level", 0.0, 5.0, 2.0)
current = st.slider("Current (A)", 0.0, 20.0, 10.0)

# Predict button
if st.button("Predict"):
    features = np.array([[temperature, vibration, current]])
    prediction = model.predict(features)[0]

    if prediction == 1:
        st.error("⚠️ Machine Failure Predicted!")
    else:
        st.success("✅ Machine Operating Normally")
