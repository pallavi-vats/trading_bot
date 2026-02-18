import time
import hmac
import hashlib
import requests
import os
from urllib.parse import urlencode
from dotenv import load_dotenv
from .logging_config import setup_logger

load_dotenv()
logger = setup_logger()

BASE_URL = "https://testnet.binancefuture.com"

class BinanceClient:

    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.secret = os.getenv("BINANCE_SECRET_KEY")

        if not self.api_key or not self.secret:
            raise ValueError("Missing API keys in .env file")

    def _sign(self, params: dict):
        query = urlencode(params)
        signature = hmac.new(
            self.secret.encode(),
            query.encode(),
            hashlib.sha256
        ).hexdigest()
        return signature

    def _headers(self):
        return {"X-MBX-APIKEY": self.api_key}

    def place_order(self, params: dict):
        try:
            params["timestamp"] = int(time.time() * 1000)
            params["signature"] = self._sign(params)

            logger.info(f"Request: {params}")

            response = requests.post(
                BASE_URL + "/fapi/v1/order",
                headers=self._headers(),
                params=params,
                timeout=10
            )

            data = response.json()
            logger.info(f"Response: {data}")

            if response.status_code != 200:
                raise Exception(data)

            return data

        except requests.RequestException as e:
            logger.error(f"Network Error: {e}")
            raise
