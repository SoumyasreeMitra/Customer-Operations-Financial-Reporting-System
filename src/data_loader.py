import pandas as pd
import logging

def load_data(path):
    logging.info("Loading dataset...")
    
    df = pd.read_csv(path)

    # Clean amount column
    df["amount"] = df["amount"].replace(r'[\$,]', '', regex=True)
    df["amount"] = df["amount"].astype(float)

    df["date"] = pd.to_datetime(df["date"], dayfirst=True)

    logging.info("Dataset loaded and cleaned successfully.")
    return df