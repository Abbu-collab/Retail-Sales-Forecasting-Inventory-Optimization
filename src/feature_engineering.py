def create_features(df):
    df['day'] = df['date'].dt.day
    df['month'] = df['date'].dt.month
    df['day_of_week'] = df['date'].dt.dayofweek

    # Lag features (important for forecasting)
    df['lag_1'] = df['sales'].shift(1)
    df['lag_7'] = df['sales'].shift(7)

    # Rolling mean
    df['rolling_mean_7'] = df['sales'].rolling(window=7).mean()

    # Drop NA rows after lagging
    df = df.dropna()

    return df