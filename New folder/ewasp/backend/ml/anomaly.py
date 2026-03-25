import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from scipy.stats import zscore

def detect_anomalies(df: pd.DataFrame) -> pd.DataFrame:
    """
    Detect anomalies using Isolation Forest with Z-score fallback.
    Looks for targeted columns across sales, cost, vendor, and inventory.
    """
    target_cols = [c for c in ['sales', 'operational_cost', 'vendor_delay_days', 'inventory_level'] if c in df.columns]
    
    df_out = df.copy()
    if not target_cols:
        df_out['is_anomaly'] = 0
        return df_out
        
    X = df_out[target_cols].fillna(0)
    df_out['is_anomaly'] = 0
    
    if len(X) > 10:
        # Isolation Forest
        iso = IsolationForest(contamination=0.05, random_state=42)
        preds = iso.fit_predict(X)
        df_out['is_anomaly'] = np.where(preds == -1, 1, 0)
    elif len(X) > 1:
        # Z-score Fallback
        z_scores = np.abs(zscore(X))
        df_out['is_anomaly'] = (z_scores > 3).any(axis=1).astype(int)
        
    return df_out
