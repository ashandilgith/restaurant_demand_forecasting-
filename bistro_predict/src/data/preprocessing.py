import pandas as pd

def create_features(df):
    """
    Creates Lag and Rolling features for Time Series.
    Input: DataFrame with 'date' and 'customers'
    """
    df = df.copy()
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')
    
    # 1. Extract Date Parts (Categorical features)
    df['day_of_week'] = df['date'].dt.dayofweek
    df['is_weekend'] = df['day_of_week'].isin([4, 5, 6]).astype(int)
    
    # 2. Create Lags (Past values)
    # Shift(1) takes the customer count from 1 day ago and puts it on today's row
    df['customers_lag_1'] = df['customers'].shift(1)
    df['customers_lag_7'] = df['customers'].shift(7) # Same day last week
    
    # 3. Create Rolling Mean (Moving Average)
    # Average of the last 7 days (excluding today)
    df['rolling_mean_7'] = df['customers'].shift(1).rolling(window=7).mean()
    
    # 4. Drop NaN values
    # Lags create empty rows at the start (e.g., Day 1 has no "yesterday")
    df = df.dropna()
    
    return df