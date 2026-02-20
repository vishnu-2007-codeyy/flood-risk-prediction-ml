# 🌊 Flood Risk Prediction using Machine Learning

## 📌 Problem Statement
Urban flooding during heavy rainfall is a major issue, especially in typhoon-prone regions like Taiwan.  
This project predicts flood risk using weather and river data.

## Objective
Build a machine learning classification model to identify whether flood risk is present based on:
- Rainfall
- Temperature
- Humidity
- River water level

## Machine Learning Models
- Logistic Regression (baseline)
- Random Forest Classifier (final model)

## Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- Streamlit
- Joblib

## Features
✔ Data preprocessing and scaling  
✔ Random Forest training  
✔ Model evaluation with accuracy and classification report  
✔ Feature-based flood prediction  
✔ Streamlit web interface  

## Model Performance
Accuracy: 100% (on sample dataset)

## 🌐 Web App
User inputs weather and river data → system predicts:
- ⚠️ Flood Risk  
- ✅ No Flood Risk  

## 📁 Project Structure

flood-risk-prediction-ml/
│── data/
│── src/
│── model/
│── app/
│── README.md
│── requirements.txt


## ▶️ How to Run

```bash
pip install -r requirements.txt
python src/train.py
streamlit run app/app.py
🌍 SDG Mapping

SDG 11 — Sustainable Cities

SDG 13 — Climate Action


Save.

---

# STEP 8 — GitHub Upload

In terminal (inside project folder):

```bash id="j6x2pr"
git init
git add .
git commit -m "Flood risk prediction using machine learning with Streamlit app"
git branch -M main