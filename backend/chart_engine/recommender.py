import pandas as pd


def recommend_charts(df: pd.DataFrame, profile: dict) -> list:
    """
    Return chart configs with ACTUAL data arrays extracted from the DataFrame.
    Each chart has: type, title, x_data (labels), y_data (values), x_label, y_label.
    """
    charts = []
    numeric = profile.get("numeric_columns", [])
    categorical = profile.get("categorical_columns", [])
    date_cols = profile.get("date_columns", [])

    MAX_CATEGORIES = 15   # cap to avoid overcrowded charts
    MAX_POINTS = 60       # cap line/scatter points

    # ── 1. Line chart: date × first numeric ─────────────────────────────────
    if date_cols and numeric:
        date_col = date_cols[0]
        val_col = numeric[0]
        try:
            tmp = df[[date_col, val_col]].dropna().copy()
            tmp[date_col] = pd.to_datetime(tmp[date_col], errors="coerce")
            tmp = tmp.dropna().sort_values(date_col)
            tmp[date_col] = tmp[date_col].dt.strftime("%Y-%m-%d")
            # Downsample if needed
            if len(tmp) > MAX_POINTS:
                tmp = tmp.iloc[::len(tmp) // MAX_POINTS]
            charts.append({
                "type": "line",
                "title": f"{val_col} over Time",
                "x_label": date_col,
                "y_label": val_col,
                "x_data": tmp[date_col].tolist(),
                "y_data": [round(float(v), 2) for v in tmp[val_col].tolist()],
            })
        except Exception:
            pass

    # ── 2. Bar chart: top categories × first numeric (sum) ──────────────────
    if categorical and numeric:
        cat_col = categorical[0]
        val_col = numeric[0]
        try:
            grouped = (
                df[[cat_col, val_col]]
                .dropna()
                .groupby(cat_col)[val_col]
                .sum()
                .sort_values(ascending=False)
                .head(MAX_CATEGORIES)
            )
            charts.append({
                "type": "bar",
                "title": f"{val_col} by {cat_col}",
                "x_label": cat_col,
                "y_label": f"Total {val_col}",
                "x_data": [str(x) for x in grouped.index.tolist()],
                "y_data": [round(float(v), 2) for v in grouped.values.tolist()],
            })
        except Exception:
            pass

    # ── 3. Pie chart: distribution of first categorical column ───────────────
    if categorical:
        cat_col = categorical[0]
        try:
            counts = (
                df[cat_col]
                .dropna()
                .value_counts()
                .head(MAX_CATEGORIES)
            )
            charts.append({
                "type": "pie",
                "title": f"Distribution of {cat_col}",
                "x_label": cat_col,
                "y_label": "Count",
                "x_data": [str(x) for x in counts.index.tolist()],
                "y_data": [int(v) for v in counts.values.tolist()],
            })
        except Exception:
            pass

    # ── 4. Bar chart: second categorical × second numeric ────────────────────
    if len(categorical) > 1 and len(numeric) > 1:
        cat_col = categorical[1]
        val_col = numeric[1]
        try:
            grouped = (
                df[[cat_col, val_col]]
                .dropna()
                .groupby(cat_col)[val_col]
                .mean()
                .sort_values(ascending=False)
                .head(MAX_CATEGORIES)
            )
            charts.append({
                "type": "bar",
                "title": f"Avg {val_col} by {cat_col}",
                "x_label": cat_col,
                "y_label": f"Avg {val_col}",
                "x_data": [str(x) for x in grouped.index.tolist()],
                "y_data": [round(float(v), 2) for v in grouped.values.tolist()],
            })
        except Exception:
            pass

    # ── 5. Scatter plot: first two numeric columns ───────────────────────────
    if len(numeric) >= 2:
        col_x = numeric[0]
        col_y = numeric[1]
        try:
            tmp = df[[col_x, col_y]].dropna()
            if len(tmp) > MAX_POINTS:
                tmp = tmp.sample(MAX_POINTS, random_state=42)
            charts.append({
                "type": "scatter",
                "title": f"{col_y} vs {col_x}",
                "x_label": col_x,
                "y_label": col_y,
                "x_data": [round(float(v), 2) for v in tmp[col_x].tolist()],
                "y_data": [round(float(v), 2) for v in tmp[col_y].tolist()],
            })
        except Exception:
            pass

    # ── 6. Horizontal bar: numeric column means comparison ───────────────────
    if len(numeric) >= 2:
        try:
            means = {col: round(float(df[col].mean()), 2) for col in numeric[:6] if df[col].notna().any()}
            charts.append({
                "type": "hbar",
                "title": "Column Averages Comparison",
                "x_label": "Average Value",
                "y_label": "Column",
                "x_data": list(means.values()),
                "y_data": list(means.keys()),
            })
        except Exception:
            pass

    return charts


def compute_kpis(df: pd.DataFrame, profile: dict) -> dict:
    """
    Return KPI summaries for each numeric column:
    sum, mean, min, max, std, non-null count.
    """
    kpis = {}
    for col in profile.get("numeric_columns", []):
        series = df[col].dropna()
        if series.empty:
            continue
        kpis[col] = {
            "sum":   round(float(series.sum()), 2),
            "mean":  round(float(series.mean()), 2),
            "min":   round(float(series.min()), 2),
            "max":   round(float(series.max()), 2),
            "std":   round(float(series.std()), 2),
            "count": int(series.count()),
        }
    return kpis