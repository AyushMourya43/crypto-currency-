import logging
from src import logger
from src.extract import fetch_crypto_data
from src.transform import transform_crypto_data
from src.load import save_processed_data


def run_pipeline():
    logging.info("Pipeline started.")

    raw_data = fetch_crypto_data()

    if raw_data is None:
        logging.warning("Pipeline stopped - no raw data available.")
        return

    df = transform_crypto_data()
    save_processed_data(df)

    logging.info("Pipeline completed successfully.")

    return df