import requests
from datetime import datetime
from typing import List, Dict
import time

# Supported trading pairs for v1.0
SUPPORTED_SYMBOLS = ["BTCUSDT", "ETHUSDT"]

class BinanceAPI:

    def __init__(self):
        self.base_url = "https://api.binance.com/api/v3"

    def get_klines(self, symbol: str, interval: str, start_time: str, end_time: str):
        """
        Fetch historical kline/candlestick data from Binance.

        Args:
            symbol: Trading pair (e.g., "BTCUSDT")
            interval: Kline interval (e.g., "1d", "1h", "15m")
            start_time: Start time in ISO format or timestamp
            end_time: End time in ISO format or timestamp

        Returns:
            List of klines with OHLCV data
        """
        # Convert ISO format to timestamp if needed
        if isinstance(start_time, str) and 'T' in start_time:
            start_time = int(datetime.fromisoformat(start_time.replace('Z', '+00:00')).timestamp() * 1000)
        if isinstance(end_time, str) and 'T' in end_time:
            end_time = int(datetime.fromisoformat(end_time.replace('Z', '+00:00')).timestamp() * 1000)

        params = {
            "symbol": symbol,
            "interval": interval,
            "startTime": start_time,
            "endTime": end_time,
            "limit": 1000  # Max limit per request
        }
        response = requests.get(f"{self.base_url}/klines", params=params)
        response.raise_for_status()
        return response.json()

    def get_historical_data(self, symbol: str, start_time: str, end_time: str, interval: str = "1d") -> List[Dict]:
        """
        Fetch and parse historical data into a more usable format.
        Handles pagination for large date ranges.

        Returns:
            List of dicts with keys: timestamp, open, high, low, close, volume
        """
        all_data = []

        # Convert to timestamps
        start_ts = int(datetime.fromisoformat(start_time.replace('Z', '+00:00')).timestamp() * 1000)
        end_ts = int(datetime.fromisoformat(end_time.replace('Z', '+00:00')).timestamp() * 1000)

        current_start = start_ts

        # Fetch data in chunks (Binance limits to 1000 candles per request)
        while current_start < end_ts:
            try:
                klines = self.get_klines(symbol, interval, current_start, end_ts)

                if not klines:
                    break

                for kline in klines:
                    all_data.append({
                        "timestamp": kline[0],
                        "open": float(kline[1]),
                        "high": float(kline[2]),
                        "low": float(kline[3]),
                        "close": float(kline[4]),
                        "volume": float(kline[5])
                    })

                # Move to next chunk
                current_start = klines[-1][0] + 1

                # Rate limiting
                time.sleep(0.1)

            except Exception as e:
                print(f"Error fetching data: {e}")
                break

        return all_data
