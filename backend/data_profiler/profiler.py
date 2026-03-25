import pandas as pd


def profile_dataset(df: pd.DataFrame) -> dict:
    """
    Return a structured summary of the DataFrame.
    Date columns are detected only from object/string columns that
    successfully parse as datetime — numeric columns are never labelled dates.
    """
    numeric_cols = df.select_dtypes(include=["int64", "float64", "int32", "float32"]).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()

    # Only try to parse object/string columns as dates (not numeric ones)
    date_cols = []
    for col in df.select_dtypes(include=["object"]).columns:
        try:
            parsed = pd.to_datetime(df[col], infer_datetime_format=True, errors="coerce")
            # Accept as a date column if ≥ 80 % of non-null values parsed successfully
            valid_ratio = parsed.notna().sum() / max(len(df), 1)
            if valid_ratio >= 0.8:
                date_cols.append(col)
        except Exception:
            pass

    missing = df.isnull().sum().to_dict()
    # Convert numpy int to plain int so JSON serialisation works
    missing = {k: int(v) for k, v in missing.items()}

    summary = {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "numeric_columns": numeric_cols,
        "categorical_columns": categorical_cols,
        "date_columns": date_cols,
        "missing_values": missing,
    }

    return summary