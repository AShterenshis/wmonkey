#!/usr/bin/env python3
"""
Run a backtest for the FIXED simple moving average strategy on BTC-USDT for 2024
"""

from lib.src.services.strategy_service import StrategyService
from lib.src.services.backtesting_service import BacktestingService

def main():
    print("=" * 60)
    print("Simple Moving Average Strategy Backtest (FIXED)")
    print("Symbol: BTC-USDT")
    print("Period: 2024-01-01 to 2024-12-31")
    print("Strategy: 10/30 MA Crossover with Signal Detection")
    print("=" * 60)
    print()

    # Read strategy code
    with open('sma_strategy_fixed.py', 'r') as f:
        strategy_code = f.read()

    # Create strategy
    print("Creating strategy...")
    strategy_service = StrategyService()
    strategy = strategy_service.create_strategy(
        name="SMA Crossover (10/30) - Fixed",
        description="10/30 MA crossover with proper signal detection for BTC-USDT",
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
        end_time="2024-12-31T23:59:59Z",
        symbol="BTCUSDT",
        initial_balance=10000.0
    )
    print()

    # Display results
    print("=" * 60)
    print("BACKTEST RESULTS")
    print("=" * 60)
    print(f"Strategy ID:              {result.strategy_id}")
    print(f"Backtest ID:              {result.id}")
    print(f"Period:                   {result.start_time} to {result.end_time}")
    print()
    print("Performance Metrics:")
    print(f"  Total P/L:              ${result.total_pl:,.2f}")
    print(f"  Return:                 {(result.total_pl/10000)*100:.2f}%")
    print(f"  Positive Trades:        {result.positive_trades}")
    print(f"  Negative Trades:        {result.negative_trades}")
    print(f"  Total Trades:           {result.positive_trades + result.negative_trades}")
    print(f"  Win Rate:               {(result.positive_trades/(result.positive_trades+result.negative_trades)*100) if (result.positive_trades+result.negative_trades) > 0 else 0:.2f}%")
    print(f"  Win/Loss Ratio:         {result.win_loss_ratio:.2f}")
    print(f"  Sharpe Ratio:           {result.sharpe_ratio:.2f}")
    print(f"  Max Drawdown:           {result.max_drawdown:.2%}")
    print(f"  Avg Trade Duration:     {result.average_trade_duration:.2f} hours")
    print("=" * 60)
    print()
    print("✓ Real backtest completed with actual Binance market data!")

if __name__ == "__main__":
    main()
