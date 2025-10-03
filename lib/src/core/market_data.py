import requests

class BinanceAPI:

    def __init__(self):
        self.base_url = "https://api.binance.com/api/v3"

    def get_klines(self, symbol: str, interval: str, start_time: str, end_time: str):
        params = {
            "symbol": symbol,
            "interval": interval,
            "startTime": start_time,
            "endTime": end_time,
        }
        response = requests.get(f"{self.base_url}/klines", params=params)
        response.raise_for_status()
        return response.json()
