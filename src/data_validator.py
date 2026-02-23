import logging

def validate_data(df):

    logging.info("Validating data...")

    required_columns = [
        "date",
        "amount",
        "merchant_state",
        "use_chip",
        "errors"
    ]

    for col in required_columns:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    if df.empty:
        raise ValueError("Dataset is empty.")

    logging.info("Data validation completed successfully.")