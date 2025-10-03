from lib.src.core.context import Context
from lib.src.core.strategy_runner import run_strategy

def run_backtest(strategy_code: str, start_time: str, end_time: str):
    context = Context()
    # TODO: Load historical data
    dummy_data = [
        {"timestamp": "2023-01-01T00:00:00Z", "close": 100},
        {"timestamp": "2023-01-01T00:01:00Z", "close": 101},
        {"timestamp": "2023-01-01T00:02:00Z", "close": 102},
    ]

    for bar in dummy_data:
        context.current_time = bar["timestamp"]
        run_strategy(strategy_code, context, bar)

    # TODO: Calculate backtest results
    return {
        "total_pl": 0.0,
        "win_loss_ratio": 0.0,
        "sharpe_ratio": 0.0,
        "max_drawdown": 0.0,
        "average_trade_duration": 0.0,
    }
