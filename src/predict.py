import joblib
import numpy as np

def load_model(path="../models/model.pkl"):
    return joblib.load(path)

def predict_failure(model, temperature, vibration, current):
    data = np.array([[temperature, vibration, current]])
    pred = model.predict(data)[0]
    return "Failure" if pred == 1 else "Normal"
