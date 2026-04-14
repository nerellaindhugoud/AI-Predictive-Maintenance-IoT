import pandas as pd
import numpy as np

def generate_sensor_data(rows=1000):

    np.random.seed(42)

    data = {
        "temperature": np.random.normal(70, 10, rows),
        "vibration": np.random.normal(0.5, 0.2, rows),
        "pressure": np.random.normal(30, 5, rows),
        "rpm": np.random.normal(1500, 300, rows)
    }

    df = pd.DataFrame(data)

    # Create failure condition
    df["failure"] = (
        (df["temperature"] > 85) |
        (df["vibration"] > 0.8) |
        (df["pressure"] > 45)
    ).astype(int)

    return df


if __name__ == "__main__":
    df = generate_sensor_data(1000)
    df.to_csv("data/sensor_data.csv", index=False)
    print("Dataset created successfully!")