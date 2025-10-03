# Quickstart

This guide will walk you through the process of creating, backtesting, and paper trading a trading strategy.

## 1. Create a Strategy

First, you need to create a trading strategy. You can do this by sending a POST request to the `/strategies` endpoint with the following payload:

```json
{
  "name": "My First Strategy",
  "description": "A simple moving average crossover strategy",
  "code": "def handle_bar(context, bar):
    if context.ma1 > context.ma2:
        context.order(context.symbol, 100)
    else:
        context.order(context.symbol, -100)"
}
```

## 2. Backtest the Strategy

Once you have created a strategy, you can backtest it by sending a POST request to the `/strategies/{strategy_id}/backtest` endpoint. You will need to provide the start and end times for the backtest.

```json
{
  "start_time": "2023-01-01T00:00:00Z",
  "end_time": "2023-12-31T23:59:59Z"
}
```

The response will contain the results of the backtest, including the total profit/loss, Sharpe ratio, and other metrics.

## 3. Paper Trade the Strategy

If you are satisfied with the backtest results, you can start paper trading the strategy by sending a POST request to the `/strategies/{strategy_id}/papertrade` endpoint. This will create a simulated trading account and start executing trades based on the strategy's signals.

You can monitor the performance of the paper trading account by querying the `/papertradingaccounts/{account_id}` endpoint.

```