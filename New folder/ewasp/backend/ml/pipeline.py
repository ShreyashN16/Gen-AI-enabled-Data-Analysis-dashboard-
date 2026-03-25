def process_data(df):
    """
    Main orchestration function for the ML pipeline.
    Expects a pandas DataFrame containing historical enterprise data.
    """
    from ml.features import engineer_features
    from ml.anomaly import detect_anomalies
    from ml.risk_scorer import compute_risk_score
    
    # 1. Feature Engineering (6 Categories)
    df_features = engineer_features(df)
    
    # 2. Anomaly Detection
    anomalies = detect_anomalies(df_features)
    
    # 3. Forecasting (Optional trigger)
    # forecasts = run_forecasts(df_features)
    
    # 4. Signal Fusion & Risk Scoring
    risk_results = compute_risk_score(df_features, anomalies)
    
    return {
        "status": "success",
        "anomalies_count": int(anomalies['is_anomaly'].sum()) if 'is_anomaly' in anomalies.columns else 0,
        "overall_risk_score": risk_results.get("score", 0),
        "severity": risk_results.get("severity", "unknown")
    }
