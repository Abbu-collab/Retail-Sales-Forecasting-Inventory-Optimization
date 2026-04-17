from sklearn.ensemble import RandomForestRegressor
import pandas as pd

def train_model(df):
    features = ['day', 'month', 'day_of_week', 'lag_1', 'lag_7', 'rolling_mean_7']
    
    X = df[features]
    y = df['sales']

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)

    return model


def forecast_future(model, df, days=30):
    last_row = df.iloc[-1:].copy()
    future_predictions = []

    for i in range(days):
        row = last_row.copy()

        # Update date
        row['date'] = row['date'] + pd.Timedelta(days=1)

        row['day'] = row['date'].dt.day
        row['month'] = row['date'].dt.month
        row['day_of_week'] = row['date'].dt.dayofweek

        features = ['day', 'month', 'day_of_week', 'lag_1', 'lag_7', 'rolling_mean_7']
        
        pred = model.predict(row[features])[0]

        future_predictions.append({
            "date": row['date'].values[0],
            "predicted_sales": pred
        })

        # Update lag values
        last_row = row.copy()
        last_row['sales'] = pred

    return pd.DataFrame(future_predictions)