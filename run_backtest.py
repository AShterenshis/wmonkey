#!/usr/bin/env python3
"""
Run a backtest for the simple moving average strategy on BTC-USDT for 2024
"""

from lib.src.services.strategy_service import StrategyService
from lib.src.services.backtesting_service import BacktestingService

def main():
    print("=" * 60)
    print("Simple Moving Average Strategy Backtest")
    print("Symbol: BTC-USDT")
    print("Period: 2024-01-01 to 2024-12-31")
    print("=" * 60)
    print()

    # Read strategy code
    with open('sma_strategy.py', 'r') as f:
        strategy_code = f.read()

    # Create strategy
    print("Creating strategy...")
    strategy_service = StrategyService()
    strategy = strategy_service.create_strategy(
        name="Simple Moving Average Crossover",
        description="10/30 MA crossover strategy for BTC-USDT",
        code=strategy_code
    )
    print(f"✓ Strategy created with ID: {strategy.id}")
    print()

    # Run backtest
    print("Running backtest...")
    backtesting_service = BacktestingService()
    result = backtesting_service.backtest_strategy(
        strategy_id=strategy.id,
        start_time="2024-01-01T00:00:00Z",
        end_time="2024-12-31T23:59:59Z"
    )
    print(f"✓ Backtest completed with ID: {result.id}")
    print()

    # Display results
    print("=" * 60)
    print("BACKTEST RESULTS")
    print("=" * 60)
    print(f"Strategy ID:              {result.strategy_id}")
    print(f"Period:                   {result.start_time} to {result.end_time}")
    print()
    print("Performance Metrics:")
    print(f"  Total P/L:              ${result.total_pl:,.2f}")
    print(f"  Positive Trades:        {getattr(result, 'positive_trades', 'N/A')}")
    print(f"  Negative Trades:        {getattr(result, 'negative_trades', 'N/A')}")
    print(f"  Win/Loss Ratio:         {result.win_loss_ratio:.2f}")
    print(f"  Sharpe Ratio:           {result.sharpe_ratio:.2f}")
    print(f"  Max Drawdown:           {result.max_drawdown:.2%}")
    print(f"  Avg Trade Duration:     {result.average_trade_duration:.2f} hours")
    print("=" * 60)
    print()
    print("Note: This is a demo backtest with placeholder values.")
    print("Real implementation would execute strategy against actual market data.")

if __name__ == "__main__":
    main()
