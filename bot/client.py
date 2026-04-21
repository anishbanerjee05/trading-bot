import os
import time
import hmac
import hashlib
import requests
from dotenv import load_dotenv
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger()

BASE_URL = "https://demo-fapi.binance.com"

class BinanceClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.secret_key = os.getenv("BINANCE_SECRET_KEY")

        if not self.api_key or not self.secret_key:
            raise EnvironmentError("API credentials missing. Check your .env file.")

        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded"
        })

    def _sign(self, params: dict) -> dict:
        params["timestamp"] = int(time.time() * 1000)
        query_string = "&".join(f"{k}={v}" for k, v in params.items())
        signature = hmac.new(
            self.secret_key.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def place_order(self, symbol: str, side: str, order_type: str,
                    quantity: float, price: float = None) -> dict:
        endpoint = "/fapi/v1/order"
        url = BASE_URL + endpoint

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        params = self._sign(params)
        logger.debug(f"POST {endpoint} | Params: { {k: v for k, v in params.items() if k != 'signature'} }")

        try:
            response = self.session.post(url, data=params)
            logger.debug(f"Response [{response.status_code}]: {response.text}")
            response.raise_for_status()
            return response.json()

        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTP Error: {e} | Response: {response.text}")
            raise
        except requests.exceptions.ConnectionError:
            logger.error("Network error — could not reach Binance Futures Demo.")
            raise
        except requests.exceptions.Timeout:
            logger.error("Request timed out.")
            raise