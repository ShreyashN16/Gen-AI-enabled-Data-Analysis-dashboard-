import pandas as pd
import numpy as np

def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply feature engineering for the 6 signal categories.
    Uses rolling averages, trend slopes, volatility, etc.
    """
    df_feat = df.copy()
    
    if 'date' in df_feat.columns:
        df_feat['date'] = pd.to_datetime(df_feat['date'])
        df_feat = df_feat.sort_values('date')
        
    # 1. Demand & Sales Signals
    if 'sales' in df_feat.columns:
        df_feat['sales_growth_rate'] = df_feat['sales'].pct_change()
        df_feat['sales_volatility'] = df_feat['sales'].rolling(window=7, min_periods=1).std()
        df_feat['demand_trend'] = df_feat['sales'].rolling(window=14, min_periods=1).mean()
        
    # 2. Cost & Financial Signals
    if 'operational_cost' in df_feat.columns:
        df_feat['cost_growth'] = df_feat['operational_cost'].pct_change()
        if 'revenue' in df_feat.columns:
            df_feat['profit_margin'] = (df_feat['revenue'] - df_feat['operational_cost']) / df_feat['revenue'].replace(0, 1)
            
    # 3. Vendor & Supply Chain
    if 'vendor_delay_days' in df_feat.columns:
        df_feat['vendor_delay_rate'] = df_feat['vendor_delay_days'].rolling(window=30, min_periods=1).mean()
        
    # 4. Inventory & Operations
    if 'inventory_level' in df_feat.columns and 'sales' in df_feat.columns:
        df_feat['inventory_turnover'] = df_feat['sales'] / (df_feat['inventory_level'].replace(0, 1))
        
    # 5. Infrastructure
    if 'downtime_minutes' in df_feat.columns:
        df_feat['downtime_frequency'] = df_feat['downtime_minutes'].rolling(window=7, min_periods=1).sum()
        
    df_feat.fillna(0, inplace=True)
    return df_feat
