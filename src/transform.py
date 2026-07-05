import json
import logging
import numpy as np
import pandas as pd
from src import logger  


def transform_crypto_data():
    logging.info("Starting data transformation...")

    with open("data/raw/crypto_raw.json", "r", encoding="utf-8") as file:
        raw_data = json.load(file)

    df = pd.DataFrame(raw_data)

    df = df[
        [
            "name",
            "symbol",
            "current_price",
            "price_change_percentage_24h",
            "market_cap",
            "market_cap_rank",
            "total_volume",
            "high_24h",
            "low_24h",
            "last_updated",
        ]
    ]

    df = df.rename(
        columns={
            "name": "Name",
            "symbol": "Symbol",
            "current_price": "Current Price",
            "price_change_percentage_24h": "24 Hour Change (%)",
            "market_cap": "Market Cap",
            "market_cap_rank": "Market Cap Rank",
            "total_volume": "Total Volume",
            "high_24h": "High 24h",
            "low_24h": "Low 24h",
            "last_updated": "Last Updated",
        }
    )

    df["Symbol"] = df["Symbol"].str.upper()

    df = df.fillna(
        {
            "24 Hour Change (%)": 0,
            "Market Cap": 0,
            "Total Volume": 0,
        }
    )

    df["24 Hour Change (%)"] = np.round(df["24 Hour Change (%)"], 2)

    df = df.reset_index(drop=True)

    logging.info("Data transformed successfully.")

    return df