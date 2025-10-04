# Trading Signal System - Web Interface Guide

## Quick Start

### 1. Start the Web Server

```bash
cd /Users/alex/dev/wmonkey
./start_web.sh
```

Or manually:
```bash
python3 -m uvicorn web.backend.src.api:app --host 0.0.0.0 --port 8000
```

### 2. Access the Web Interface

Open your browser and navigate to:

**Main URL**: http://localhost:8000

## Available Pages

### Home Page
- **URL**: http://localhost:8000/
- Overview dashboard with navigation to all features

### View All Backtest Results
- **URL**: http://localhost:8000/backtests/view
- Table showing all your backtest results with key metrics
- Click "View Details" on any row to see full analysis

### View Specific Backtest
- **URL**: http://localhost:8000/backtests/{backtest_id}/view
- Detailed performance metrics and risk analysis
- Shows winning/losing trades, Sharpe ratio, drawdown, etc.

### View All Strategies
- **URL**: http://localhost:8000/strategies/view
- List of all your trading strategies

## Your Recent Backtest

Your latest backtest ID from the simple test strategy is:
**f4a0c391-da9e-45de-8779-96883a09fec7**

View it directly at:
http://localhost:8000/backtests/f4a0c391-da9e-45de-8779-96883a09fec7/view

## API Endpoints

The web interface also exposes REST API endpoints:

- GET `/strategies` - List all strategies
- POST `/strategies` - Create a new strategy
- GET `/backtests` - List all backtests
- GET `/backtests/{id}` - Get specific backtest
- POST `/backtests` - Run a new backtest
- POST `/tune` - Run parameter tuning

## Features

✅ Real-time data from Binance API
✅ Interactive web interface
✅ Detailed performance metrics
✅ Visual performance indicators
✅ Responsive design with Tailwind CSS
✅ REST API for programmatic access

## Stopping the Server

Press `CTRL+C` in the terminal where the server is running.

## Troubleshooting

If the server won't start:
1. Check if port 8000 is already in use: `lsof -i :8000`
2. Make sure all dependencies are installed: `pip install fastapi uvicorn jinja2`
3. Check you're in the correct directory: `/Users/alex/dev/wmonkey`
