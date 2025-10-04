from dataclasses import dataclass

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
