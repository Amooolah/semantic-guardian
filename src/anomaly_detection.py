
import pandas as pd
from sklearn.ensemble import IsolationForest


def detect_anomalies(df):

    features = df[
        ["age", "years_experience"]
    ].copy()

    # Handle missing values
    features = features.fillna(
        features.median()
    )

    # Train Isolation Forest
    model = IsolationForest(
        contamination=0.15,
        random_state=42
    )

    predictions = model.fit_predict(features)

    scores = model.decision_function(features)

    results = df[["record_id"]].copy()

    results["anomaly_label"] = predictions
    results["anomaly_score"] = scores

    results["status"] = results[
        "anomaly_label"
    ].map({
        1: "Normal",
        -1: "Anomaly"
    })

    return results
