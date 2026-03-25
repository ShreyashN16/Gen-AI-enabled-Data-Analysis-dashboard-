import pandas as pd

def compute_risk_score(df_features: pd.DataFrame, df_anomalies: pd.DataFrame) -> dict:
    """
    Signal Fusion Engine Simulator.
    Takes all signals, engineered features, and anomalies, to calculate a risk score (0-100).
    """
    score = 0
    severity = "low"
    
    if 'is_anomaly' in df_anomalies.columns and len(df_anomalies) > 0:
        recent_anomalies = df_anomalies['is_anomaly'].tail(5).sum()
        score += recent_anomalies * 10
        
    if 'sales_growth_rate' in df_features.columns:
        recent_growth = df_features['sales_growth_rate'].tail(5).mean()
        if recent_growth < 0:
            score += 20
            
    if 'inventory_turnover' in df_features.columns:
        recent_turnover = df_features['inventory_turnover'].tail(5).mean()
        if recent_turnover < 0.5:
            score += 15
            
    if 'vendor_delay_rate' in df_features.columns:
        recent_delay = df_features['vendor_delay_rate'].tail(5).mean()
        if recent_delay > 2.0:
            score += 15

    if 'downtime_frequency' in df_features.columns:
        recent_downtime = df_features['downtime_frequency'].tail(5).max()
        if recent_downtime > 60:
            score += 15
            
    score = min(max(int(score), 0), 100)
    
    if score >= 75:
        severity = "high"
    elif score >= 40:
        severity = "medium"
        
    return {
        "score": score,
        "severity": severity,
        "confidence": 0.88
    }
