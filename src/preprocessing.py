import pandas as pd

def preprocess_data(df):
    df['date'] = pd.to_datetime(df['date'], dayfirst=True)
    df = df.sort_values('date')

    # Fill missing values safely
    df = df.ffill()

    return df