from dotenv import load_dotenv
import os

load_dotenv()

API_URL = os.getenv("API_URL")
VS_CURRENCY = os.getenv("VS_CURRENCY")
ORDER = os.getenv("ORDER")
PER_PAGE = os.getenv("PER_PAGE")
PAGE = os.getenv("PAGE")
SPARKLINE = os.getenv("SPARKLINE")
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT"))