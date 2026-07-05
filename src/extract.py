import logging
from src import logger 
import requests
import json

from config.settings import (
    API_URL,
    VS_CURRENCY,
    ORDER,
    PER_PAGE,
    PAGE,
    SPARKLINE,
    REQUEST_TIMEOUT
)


def fetch_crypto_data():

    logging.info("Fetching cryptocurrency data...\n")

    # Query Parameters
    params = {
        "vs_currency": VS_CURRENCY,
        "order": ORDER,
        "per_page": PER_PAGE,
        "page": PAGE,
        "sparkline": SPARKLINE
    }

    try:

        response = requests.get(
            API_URL,
            params=params,
            timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()

        logging.info("Data fetched successfully.\n")

        raw_data = response.json()
        with open("data/raw/crypto_raw.json", "w") as file:
             json.dump(raw_data, file, indent=4)
        return raw_data

    except requests.exceptions.Timeout:
        logging.error("Request timed out.")

    except requests.exceptions.ConnectionError:
        logging.error("Internet connection error.")

    except requests.exceptions.HTTPError as error:
        logging.error(f"HTTP Error: {error}")

    except requests.exceptions.RequestException as error:
        logging.error(f"Something went wrong: {error}")

    return None