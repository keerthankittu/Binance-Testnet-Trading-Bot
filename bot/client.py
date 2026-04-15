import os
from binance.client import Client
from .logging_config import logger

def get_client() -> Client:
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')

    if not api_key or not api_secret:
        logger.error("API credentials missing. Please check your .env file.")
        raise ValueError("API_KEY and API_SECRET must be set in the .env file.")

    try:
        client = Client(api_key, api_secret, testnet=True)
        logger.info("Successfully initialized Binance testnet client.")
        return client
    except Exception as e:
        logger.error(f"Failed to initialize client: {e}")
        raise