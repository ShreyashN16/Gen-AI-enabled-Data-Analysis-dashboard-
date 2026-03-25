import pandas as pd
from prophet import Prophet

def run_forecasts(df: pd.DataFrame, target_col: str = 'sales', periods: int = 30) -> pd.DataFrame:
    """
    Run time-series forecasting using Prophet.
    """
    if 'date' not in df.columns or target_col not in df.columns:
        return pd.DataFrame()
        
    df_prophet = df[['date', target_col]].rename(columns={'date': 'ds', target_col: 'y'}).dropna()
    if len(df_prophet) < 20:
        return pd.DataFrame() # Not enough data
        
    m = Prophet(daily_seasonality=True, yearly_seasonality=True)
    m.fit(df_prophet)
    future = m.make_future_dataframe(periods=periods)
    forecast = m.predict(future)
    
    return forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(periods)
