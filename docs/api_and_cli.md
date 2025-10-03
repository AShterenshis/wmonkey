# Trading Signal System API

This document describes the API for the Trading Signal System.

## Endpoints

- `GET /strategies`: Get all trading strategies
- `POST /strategies`: Create a new trading strategy
- `GET /strategies/{strategy_id}`: Get a trading strategy
- `POST /backtests`: Run a new backtest
- `GET /backtests/{backtest_id}`: Get the results of a backtest

# Trading Signal System CLI

This document describes the CLI for the Trading Signal System.

## Commands

- `trading-cli strategies create`: Create a new trading strategy
- `trading-cli backtest`: Run a new backtest
- `trading-cli papertrade`: Start paper trading a strategy
