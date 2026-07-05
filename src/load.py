import logging
from pathlib import Path
from datetime import datetime
from src import logger  


def save_processed_data(df):
    if df is None:
        logging.warning("No data to save.")
        return

    df["Fetched At"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    processed_folder = Path("data/processed")
    processed_folder.mkdir(parents=True, exist_ok=True)

    file_path = processed_folder / "crypto_processed.xlsx"
    df.to_excel(file_path, index=False)

    logging.info(f"Processed data saved successfully: {file_path}")