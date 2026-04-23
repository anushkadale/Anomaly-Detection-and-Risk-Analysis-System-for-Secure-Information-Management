from sklearn.ensemble import IsolationForest

def detect_anomalies(df):
    model = IsolationForest(contamination=0.2, random_state=42)
    
    features = df[['status', 'hour']]
    
    df['anomaly'] = model.fit_predict(features)
    
    # Convert (-1 = anomaly, 1 = normal)
    df['anomaly'] = df['anomaly'].map({1: 0, -1: 1})
    
    return df