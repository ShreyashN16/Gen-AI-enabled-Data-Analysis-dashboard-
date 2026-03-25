import pandas as pd


def root_cause_analysis(df: pd.DataFrame, target: str) -> dict:
    """
    Return the top-5 columns most correlated with `target`.
    """
    numeric_df = df.select_dtypes(include=["int64", "float64", "int32", "float32"]).dropna()

    if target not in numeric_df.columns:
        return {"error": f"Target column '{target}' is not numeric."}

    if numeric_df.shape[1] < 2:
        return {"error": "Not enough numeric columns to compute correlations."}

    correlations = numeric_df.corr()[target].drop(target, errors="ignore")
    correlations = correlations.abs().sort_values(ascending=False).head(5)

    # Convert numpy float → Python float for JSON serialisation
    result = {col: float(val) for col, val in correlations.items()}

    return result