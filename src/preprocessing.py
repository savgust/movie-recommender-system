def preprocess_data(df):
    # Удалим timestamp, он нам не нужен
    df = df.drop(columns=["timestamp"])
    return df
