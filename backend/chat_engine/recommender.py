def recommend_charts(profile):

    charts = []

    numeric = profile["numeric_columns"]
    categorical = profile["categorical_columns"]
    dates = profile["date_columns"]

    if dates and numeric:
        charts.append({
            "type": "line",
            "x": dates[0],
            "y": numeric[0],
            "title": f"{numeric[0]} over time"
        })

    if categorical and numeric:
        charts.append({
            "type": "bar",
            "x": categorical[0],
            "y": numeric[0],
            "title": f"{numeric[0]} by {categorical[0]}"
        })

    if categorical:
        charts.append({
            "type": "pie",
            "category": categorical[0],
            "title": f"Distribution of {categorical[0]}"
        })

    return charts