import numpy as np
import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, r2_score


def generate_warehouse_data():
    np.random.seed(42)

    samples = 500

    data = pd.DataFrame({
        "active_agvs": np.random.randint(1, 15, samples),
        "pending_orders": np.random.randint(5, 100, samples),
        "aisle_occupancy": np.random.uniform(0.1, 1.0, samples),
        "average_wait_time": np.random.uniform(1, 30, samples)
    })

    data["congestion_score"] = (
        data["active_agvs"] * 2
        + data["pending_orders"] * 0.25
        + data["aisle_occupancy"] * 30
        + data["average_wait_time"] * 0.8
        + np.random.normal(0, 3, samples)
    )

    return data


def train_model():
    data = generate_warehouse_data()

    X = data.drop(columns=["congestion_score"])
    y = data["congestion_score"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("neural_network", MLPRegressor(
            hidden_layer_sizes=(32, 16),
            activation="relu",
            solver="adam",
            max_iter=1000,
            random_state=42,
            early_stopping=True
        ))
    ])

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("\n===== AGV CONGESTION FORECASTING =====")
    print("Model: Scikit-learn MLPRegressor")
    print("Mean Absolute Error:",
          round(mean_absolute_error(y_test, predictions), 2))
    print("R2 Score:", round(r2_score(y_test, predictions), 3))

    os.makedirs("outputs/reports", exist_ok=True)

    joblib.dump(
        model,
        "outputs/reports/congestion_model.pkl"
    )

    sample = pd.DataFrame([{
        "active_agvs": 8,
        "pending_orders": 60,
        "aisle_occupancy": 0.75,
        "average_wait_time": 15
    }])

    forecast = model.predict(sample)[0]

    print("\n===== SAMPLE CONGESTION PREDICTION =====")
    print("Predicted Congestion Score:", round(float(forecast), 2))

    if forecast > 65:
        print("Status: HIGH CONGESTION")
    elif forecast > 40:
        print("Status: MODERATE CONGESTION")
    else:
        print("Status: LOW CONGESTION")

    print("\nModel saved successfully!")


if __name__ == "__main__":
    train_model()
