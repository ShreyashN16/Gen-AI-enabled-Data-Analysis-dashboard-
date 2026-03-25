from prophet import Prophet
import pandas as pd


def forecast_trend(df: pd.DataFrame, date_col: str, value_col: str) -> list:
    """
    Fast Prophet forecast — samples up to 500 rows and uses fewer MCMC
    iterations so it finishes in 2-4 s instead of 20+ s.
    """
    data = df[[date_col, value_col]].dropna().copy()
    data.columns = ["ds", "y"]
    data["ds"] = pd.to_datetime(data["ds"], infer_datetime_format=True, errors="coerce")
    data = data.dropna(subset=["ds", "y"]).sort_values("ds")

    if len(data) < 2:
        raise ValueError(
            f"Not enough valid rows ({len(data)}) to build a forecast — need ≥ 2."
        )

    # ── Speed-up: cap training rows ───────────────────────────────────────
    MAX_TRAIN = 500
    if len(data) > MAX_TRAIN:
        data = data.tail(MAX_TRAIN)   # use most-recent rows (better for trends)

    model = Prophet(
        daily_seasonality=False,
        weekly_seasonality=False,
        yearly_seasonality=True,
        # Use MAP estimation (no MCMC) — much faster
        uncertainty_samples=0,
    )
    model.fit(data)

    future = model.make_future_dataframe(periods=30)
    forecast = model.predict(future)

    result = forecast[["ds", "yhat"]].tail(30).copy()
    result["ds"] = result["ds"].dt.strftime("%Y-%m-%d")

    return result.to_dict(orient="records")