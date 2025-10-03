# Quickstart

This guide will walk you through the process of creating, backtesting, and paper trading a trading strategy using the CLI.

## 1. Create a Strategy

First, you need to create a trading strategy. You can do this by creating a Python file with your strategy code, for example `my_strategy.py`:

```python
def handle_bar(context, bar):
    if context.ma1 > context.ma2:
        context.order(context.symbol, 100)
    else:
        context.order(context.symbol, -100)
```

Then, you can create the strategy using the CLI:

```bash
trading-cli strategies create --name "My First Strategy" --description "A simple moving average crossover strategy" --code-file my_strategy.py
```

## 2. Backtest the Strategy

Once you have created a strategy, you can backtest it using the CLI:

```bash
trading-cli backtest --strategy-id <strategy_id> --start-time "2023-01-01T00:00:00Z" --end-time "2023-12-31T23:59:59Z"
```

The CLI will output the results of the backtest, including the total profit/loss, Sharpe ratio, and other metrics.

## 3. Paper Trade the Strategy

If you are satisfied with the backtest results, you can start paper trading the strategy using the CLI:

```bash
trading-cli papertrade --strategy-id <strategy_id>
```

You can monitor the performance of the paper trading account using the CLI:

```bash
trading-cli papertrade status --account-id <account_id>
```
