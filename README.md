# AI-Powered Predictive Maintenance System for IoT Devices

## 📌 Project Overview

This project implements a **machine learning–based predictive maintenance pipeline** for **industrial IoT devices** using sensor data such as temperature, vibration, and current.

The objective is to automatically detect and predict potential machine failures before they occur, enabling **proactive maintenance** and reducing operational downtime.  
The workflow reflects **industry-grade predictive maintenance practices** used in manufacturing, power systems, and Industry 4.0 environments.

Synthetic sensor data is used to simulate realistic machine behavior under normal and faulty conditions while preserving **practical industrial patterns**, enabling reproducible experimentation and model validation.

---

## 📊 Results & Outputs

This section summarizes the key outcomes of the project using saved plots, metrics, and model artifacts generated from the analysis notebooks.  
All outputs are organized under the `outputs/` directory for clear separation between **exploratory analysis** and **final model results**.

---

### 🔹 Exploratory Data Analysis & Feature Validation

Saved EDA plots:

- `outputs/plots/feature_distributions.png`
- `outputs/plots/correlation_heatmap.png`
- `outputs/plots/failure_distribution.png`
- `outputs/plots/temperature_vs_failure.png`
- `outputs/plots/vibration_vs_failure.png`
- `outputs/plots/current_vs_failure.png`

These analyses confirm realistic sensor behavior and strong correlation with failure conditions.

---

### 🔹 Failure Prediction Performance

![Confusion Matrix](outputs/plots/confusion_matrix.png)

Saved plot:
- `outputs/plots/confusion_matrix.png`

Demonstrates strong classification performance and clear separation of failure cases.

---

### 🔹 Model Evaluation Metrics

Saved metrics:
- `outputs/metrics/model_metrics.csv`
- `outputs/metrics/classification_report.csv`

Includes:
- Accuracy (~90–95%)
- Precision
- Recall
- F1-score

---

### 🔹 Feature Importance & Interpretability

![Feature Importance](outputs/plots/feature_importance.png)

Saved plot:
- `outputs/plots/feature_importance.png`

Highlights vibration and temperature as dominant predictors.

---

### 🔹 Trained Model Artifact

Saved model:
- `models/model.pkl`

Reusable for real-time prediction and deployment.

---

## 🛠 Tools & Technologies

- Python  
- NumPy, pandas  
- scikit-learn  
- Matplotlib, Seaborn  
- Streamlit  
- Jupyter Notebook  

---

## ▶️ How to Run

1. Generate dataset:
   `python src/generate_data.py`

2. Run notebooks:
   - `01_eda_predictive_maintenance.ipynb`
   - `02_model_training.ipynb`

3. Train model:
   `python src/train.py`

4. Launch dashboard:
   `python -m streamlit run dashboard.py`

---

## 📂 Project Structure

```
AI-Predictive-Maintenance-IoT/
├── data/
├── notebooks/
├── src/
├── models/
├── outputs/
├── dashboard.py
├── requirements.txt
└── README.md
```

---

## 📌 Author
Akash Das
