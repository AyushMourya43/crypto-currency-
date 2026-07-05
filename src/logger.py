import logging
from datetime import date

log_format = '%(asctime)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s'
today = str(date.today())

logging.basicConfig(
    filename=f"logs/{today}_app.log",
    level=logging.INFO,
    format=log_format,
    datefmt='%Y-%m-%d %H:%M:%S',
    force=True
)