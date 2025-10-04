#!/usr/bin/env python3
"""Run a simple test backtest"""

from lib.src.services.strategy_service import StrategyService
from lib.src.services.backtesting_service import BacktestingService

def main():
    print("=" * 70)
    print("SIMPLE TEST STRATEGY BACKTEST - 2024 BTC-USDT")
    print("=" * 70)
    print()

    # Read strategy code
    with open('simple_test_strategy.py', 'r') as f:
        strategy_code = f.read()

    # Create strategy
    print("1. Creating strategy...")
    strategy_service = StrategyService()
    strategy = strategy_service.create_strategy(
        name="Simple Test Strategy",
        description="Mean reversion strategy for testing - buy below MA7, sell above",
        code=strategy_code
    )
    print(f"   ✓ Strategy ID: {strategy.id}\n")

    # Run backtest
    print("2. Running backtest with real Binance data...")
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
    print("=" * 70)
    print("BACKTEST RESULTS")
    print("=" * 70)
    print(f"Backtest ID:              {result.id}")
    print(f"Symbol:                   BTC-USDT")
    print(f"Period:                   Jan 1, 2024 - Dec 31, 2024")
    print(f"Initial Balance:          $10,000.00")
    print()
    print("PERFORMANCE:")
    print(f"  Final P/L:              ${result.total_pl:+,.2f}")
    print(f"  Return:                 {(result.total_pl/10000)*100:+.2f}%")
    print(f"  Final Equity:           ${10000 + result.total_pl:,.2f}")
    print()
    print("TRADING ACTIVITY:")
    print(f"  Total Trades:           {result.positive_trades + result.negative_trades}")
    print(f"  Winning Trades:         {result.positive_trades}")
    print(f"  Losing Trades:          {result.negative_trades}")
    print(f"  Win Rate:               {(result.positive_trades/(result.positive_trades+result.negative_trades)*100) if (result.positive_trades+result.negative_trades) > 0 else 0:.1f}%")
    print()
    print("RISK METRICS:")
    print(f"  Sharpe Ratio:           {result.sharpe_ratio:.3f}")
    print(f"  Max Drawdown:           {result.max_drawdown:.2%}")
    print(f"  Win/Loss Ratio:         {result.win_loss_ratio:.2f}x")
    print(f"  Avg Trade Duration:     {result.average_trade_duration:.1f} hours ({result.average_trade_duration/24:.1f} days)")
    print("=" * 70)
    print()

    if result.positive_trades + result.negative_trades > 0:
        print("✅ Backtest completed successfully with real market data!")
        print(f"   Strategy generated {result.positive_trades + result.negative_trades} trades in 2024")
    else:
        print("⚠️  No trades were generated (strategy may need tuning)")

if __name__ == "__main__":
    main()
