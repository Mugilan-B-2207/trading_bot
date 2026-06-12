import os
from binance.client import Client
from .logging_config import setup_logging

logger = setup_logging()

def get_binance_client() -> Client:
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.error("API credentials missing. Please check your .env file.")
        raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set.")

    logger.debug("Initializing Binance Client (Testnet)")
    client = Client(api_key, api_secret, testnet=True)
    
    try:
        client.futures_ping()
        logger.debug("Successfully connected to Binance Futures Testnet.")
        return client
    except Exception as e:
        logger.error(f"Failed to connect to Binance API: {e}")
        raise
