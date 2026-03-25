from sklearn.ensemble import IsolationForest
import pandas as pd


def detect_anomalies(df: pd.DataFrame, column: str) -> dict:
    """
    Run Isolation Forest on `column` and return anomalous rows.
    """
    model = IsolationForest(contamination=0.05, random_state=42)

    df = df.dropna(subset=[column]).copy()
    df["anomaly"] = model.fit_predict(df[[column]])

    anomalies = df[df["anomaly"] == -1]

    result = {
        "column": column,
        "total_rows": int(len(df)),
        "anomaly_count": int(len(anomalies)),
        "anomaly_rows": [int(i) for i in anomalies.index.tolist()],
        "anomaly_values": [float(v) for v in anomalies[column].tolist()],
    }

    return result