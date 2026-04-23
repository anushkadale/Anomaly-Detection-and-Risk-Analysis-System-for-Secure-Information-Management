def calculate_risk(df):
    def risk_level(row):
        if row['anomaly'] == 1 and row['status'] == 1:
            return "High Risk"
        elif row['anomaly'] == 1:
            return "Medium Risk"
        else:
            return "Low Risk"
    
    df['risk'] = df.apply(risk_level, axis=1)
    
    return df
