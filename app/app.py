import streamlit as st
import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.predict import predict_flood

st.set_page_config(page_title="Flood Risk Prediction", layout="centered")

st.title("🌊 Flood Risk Prediction System")

st.write("Enter weather and river data to predict flood risk.")

rainfall = st.number_input("Rainfall (mm)", min_value=0.0)
temperature = st.number_input("Temperature (°C)", min_value=0.0)
humidity = st.number_input("Humidity (%)", min_value=0.0)
river_level = st.number_input("River Level (m)", min_value=0.0)

if st.button("Predict"):
    result = predict_flood(rainfall, temperature, humidity, river_level)

    if result == "Flood Risk":
        st.error("⚠️ Flood Risk Detected")
    else:
        st.success("✅ No Flood Risk")