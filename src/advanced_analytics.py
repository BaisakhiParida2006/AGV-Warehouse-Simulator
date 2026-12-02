import numpy as np
import pandas as pd
import statsmodels.api as sm

from pathlib import Path
from patsy import dmatrices
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


def generate_warehouse_data():
    """Generate sample warehouse telemetry for analysis."""

    rng = np.random.default_rng(42)
    rows = 350

    congestion = rng.uniform(0.1, 1.0, rows)
    active_agvs = rng.integers(1, 6, rows)
    order_size = rng.integers(1, 16, rows)
    station_load = rng.uniform(0.1, 1.0, rows)

    noise = rng.normal(0, 2, rows)

    # Simulated order fulfillment cycle time
    cycle_time = (
        5
        + 8 * congestion
        + 1.2 * active_agvs
        + 4 * order_size
        + 5 * congestion * active_agvs
        + 3 * station_load
        + noise
    )

    # Determine whether station pressure is high
    pressure = (
        0.55 * station_load
        + 0.65 * congestion
        + 0.12 * active_agvs
    )

    bottleneck = (pressure > 1.0).astype(int)

    df = pd.DataFrame({
        "congestion": congestion,
        "active_agvs": active_agvs,
        "order_size": order_size,
        "station_load": station_load,
        "cycle_time": cycle_time,
        "bottleneck": bottleneck
    })

    Path("data").mkdir(exist_ok=True)

    df.to_csv(
        "data/warehouse_telemetry.csv",
        index=False
    )

    return df


def run_regression(df):
    print("\n===== PATSY AND OLS REGRESSION =====")

    # Patsy converts the statistical formula into matrices
    formula = (
        "cycle_time ~ congestion * active_agvs "
        "+ order_size + station_load"
    )

    y, X = dmatrices(
        formula,
        data=df,
        return_type="dataframe"
    )

    model = sm.OLS(y, X).fit()

    print(model.summary())

    # ANOVA analysis
    print("\n===== ANOVA ANALYSIS =====")

    anova_result = anova_lm(
        ols(formula, data=df).fit(),
        typ=2
    )

    print(anova_result)

    # OLS diagnostics
    print("\n===== OLS DIAGNOSTICS =====")

    print("R-squared:", round(model.rsquared, 4))
    print("Adjusted R-squared:", round(model.rsquared_adj, 4))
    print("Durbin-Watson:", round(sm.stats.stattools.durbin_watson(model.resid), 4))
    print("AIC:", round(model.aic, 4))

    Path("outputs/reports").mkdir(
        parents=True,
        exist_ok=True
    )

    anova_result.to_csv(
        "outputs/reports/anova_results.csv"
    )

    with open(
        "outputs/reports/ols_summary.txt",
        "w"
    ) as file:
        file.write(model.summary().as_text())


def train_bottleneck_classifier(df):
    print("\n===== BOTTLENECK PREDICTION MODEL =====")

    features = [
        "congestion",
        "active_agvs",
        "station_load"
    ]

    X = df[features]
    y = df["bottleneck"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Scaling and classification
    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print(
        "Model accuracy:",
        round(accuracy_score(y_test, predictions) * 100, 2),
        "%"
    )

    print("\nClassification Report:")
    print(classification_report(y_test, predictions))

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, predictions))


if __name__ == "__main__":

    print("Generating warehouse telemetry...")

    df = generate_warehouse_data()

    print("Dataset created:", df.shape)

    run_regression(df)

    train_bottleneck_classifier(df)

    print("\n===== ANALYTICS COMPLETED =====")
