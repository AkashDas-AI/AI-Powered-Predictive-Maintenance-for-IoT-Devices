import pandas as pd
import numpy as np
import os

def generate_dataset(output_path="../data/sensor_data.csv", n=1000, seed=42):
    np.random.seed(seed)
    data = pd.DataFrame({
        'temperature': np.random.normal(60, 10, n),
        'vibration': np.random.normal(2, 0.5, n),
        'current': np.random.normal(10, 2, n)
    })

    data['failure'] = (
        (data['temperature'] > 80) |
        (data['vibration'] > 3) |
        (data['current'] > 15)
    ).astype(int)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    data.to_csv(output_path, index=False)
    return data

if __name__ == "__main__":
    df = generate_dataset()
    print("Dataset generated:", df.shape)
