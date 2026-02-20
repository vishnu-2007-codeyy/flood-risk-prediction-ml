import joblib
import numpy as np

# Load model and scaler
model = joblib.load("model/flood_model.pkl")
scaler = joblib.load("model/scaler.pkl")

def predict_flood(rainfall, temperature, humidity, river_level):
    data = np.array([[rainfall, temperature, humidity, river_level]])
    data = scaler.transform(data)
    prediction = model.predict(data)[0]
    
    if prediction == 1:
        return "Flood Risk"
    else:
        return "No Flood Risk"

# Test prediction (for terminal run)
if __name__ == "__main__":
    result = predict_flood(150, 26, 90, 4.7)
    print("Prediction:", result)