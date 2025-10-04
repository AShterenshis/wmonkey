from dataclasses import dataclass
from enum import Enum
from typing import Optional

class Timeframe(str, Enum):
    """Supported trading timeframes/intervals"""
    ONE_MIN = "1m"
    FIVE_MIN = "5m"
    FIFTEEN_MIN = "15m"
    ONE_HOUR = "1h"
    FOUR_HOUR = "4h"
    ONE_DAY = "1d"

@dataclass
class Strategy:
    id: str
    name: str
    description: str
    code: str

@dataclass
class BacktestResult:
    id: str
    strategy_id: str
    start_time: str
    end_time: str
    total_pl: float
    positive_trades: int
    negative_trades: int
    win_loss_ratio: float
    sharpe_ratio: float
    max_drawdown: float
    average_trade_duration: float

@dataclass
class PaperTradingAccount:
    id: str
    user_id: str
    balance: float

@dataclass
class TradeSignal:
    id: str
    strategy_id: str
    timestamp: str
    symbol: str
    action: str
    price: float

@dataclass
class MarketData:
    symbol: str
    timestamp: str
    open: float
    high: float
    low: float
    close: float
    volume: float

@dataclass
class Trade:
    """Individual trade execution record for chart visualization"""
    timestamp: str  # ISO 8601 datetime
    direction: str  # "BUY" or "SELL"
    price: float
    quantity: float
    commission: float
    pl: float  # Profit/loss for this trade (0 for opening trade)

@dataclass
class BacktestRequest:
    """Request payload for user-initiated backtest"""
    strategy_id: str  # UUID
    symbol: str  # e.g., "BTCUSDT"
    interval: str  # e.g., "1d", "1h", "15m"
    start_date: str  # ISO 8601 date
    end_date: str  # ISO 8601 date
    initial_balance: float = 10000.0
