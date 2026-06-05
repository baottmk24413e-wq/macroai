import pandas as pd

def load_excel(path):
    return pd.read_excel(path)

def save_csv(df, path):
    df.to_csv(path, index=False)