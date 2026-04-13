import pandas as pd

def load_data(path="data/sensor_data.csv"):
    return pd.read_csv(path)

def split_features_target(df):
    X = df[['temperature', 'vibration', 'current']]
    y = df['failure']
    return X, y
