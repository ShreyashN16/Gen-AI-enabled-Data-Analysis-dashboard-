def generate_explanation(risk_score: int, df_features) -> str:
    """
    Explainability Engine: Generate human-readable reasons for alerts.
    """
    if risk_score < 40:
        return "Normal operating conditions. No significant anomalous activity."
        
    reasons = []
    
    if 'sales_growth_rate' in df_features.columns:
        recent_sales = df_features['sales_growth_rate'].tail(5).mean()
        if recent_sales < 0:
            reasons.append(f"a {abs(recent_sales)*100:.1f}% drop in sales growth trend")
            
    if 'inventory_turnover' in df_features.columns:
        turnover = df_features['inventory_turnover'].tail(5).mean()
        if turnover < 0.5:
            reasons.append("low inventory turnover indicating weak demand")
            
    if 'vendor_delay_rate' in df_features.columns:
        delay = df_features['vendor_delay_rate'].tail(5).mean()
        if delay > 2.0:
            reasons.append("increasing delays from vendors")
            
    if not reasons:
        reasons.append("multiple weak signals and anomalous data points detected across sources")
        
    base_msg = "Risk alert triggered due to: "
    return base_msg + ", ".join(reasons) + "."
