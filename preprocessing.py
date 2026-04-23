import pandas as pd

def preprocess_data(df, time_col, status_col):
    
    # Convert timestamp
    df['timestamp'] = pd.to_datetime(df[time_col], errors='coerce')
    
    df = df.dropna(subset=['timestamp'])

    # Handle status column
    if status_col != "None":
        df['status'] = df[status_col].astype(str).str.lower()
        df['status'] = df['status'].map({'success': 0, 'failed': 1}).fillna(0)
    else:
        df['status'] = 0

    # Feature engineering
    df['hour'] = df['timestamp'].dt.hour

    return df