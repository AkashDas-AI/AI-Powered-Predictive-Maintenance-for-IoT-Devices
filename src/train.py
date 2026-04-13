import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

from preprocess import load_data, split_features_target

def train_model():
    df = load_data()
    X, y = split_features_target(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    joblib.dump(model, "models/model.pkl")

    return model, X_test, y_test

if __name__ == "__main__":
    model, X_test, y_test = train_model()
    print("Model trained and saved.")
