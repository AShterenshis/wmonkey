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

## Phase 5: User-Initiated Backtest via Web Interface

### 4. Run Backtest with Custom Parameters (Web UI)

Navigate to the backtest form page:

1. Open your browser to `http://localhost:8077/backtests/run`
2. Select a strategy from the dropdown (e.g., "Simple Test Strategy")
3. Select trading instrument: BTC-USDT or ETH-USDT
4. Select timeframe: 1m, 5m, 15m, 1h, 4h, or 1d
5. Choose start date: e.g., 2024-01-01
6. Choose end date: e.g., 2024-12-31
7. (Optional) Set initial balance: default is 10,000
8. Click "Run Backtest"

**Expected Result**: System executes backtest and displays:
- Summary metrics (Total P/L, Return %, Win Rate, Sharpe Ratio)
- Redirect to chart view at `/backtests/{backtest_id}/chart`

### 5. View Backtest Results on TradingView Chart

After backtest completes, the chart page displays:

1. **Candlestick Chart**: Price action for the selected symbol and timeframe
2. **Trade Markers**:
   - Green arrows pointing up for BUY trades
   - Red arrows pointing down for SELL trades
3. **Trade Details on Hover**: Timestamp, price, quantity, P/L
4. **Summary Panel**: Key metrics at the top of the page

**Validation**:
- Chart renders within 1 second
- All trades are visible as markers
- Hovering over a marker shows trade details
- Chart is responsive to window resizing

### 6. Error Handling

**Insufficient Data Error**:
1. Select dates outside available range (e.g., 2020-01-01 to 2020-12-31)
2. Click "Run Backtest"
3. Error message displays: "Requested 2020-01-01 to 2020-12-31, but data only available from 2024-03-15"
4. Form remains populated with user selections
5. User can adjust dates and retry

**Invalid Strategy Error**:
1. Attempt backtest with deleted or non-existent strategy
2. Error message displays: "Strategy not found"
3. User redirected to strategy selection
