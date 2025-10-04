from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from lib.src.services.strategy_service import StrategyService
from lib.src.services.backtesting_service import BacktestingService
from lib.src.services.tuning_service import TuningService
from lib.src.core.database import get_db_connection
import os
from typing import Dict
from collections import OrderedDict

app = FastAPI()
strategy_service = StrategyService()
backtesting_service = BacktestingService()
tuning_service = TuningService()

# In-memory cache for backtest chart data (LRU cache with max 100 entries)
backtest_chart_cache: Dict[str, dict] = OrderedDict()

# Set up templates
template_dir = os.path.join(os.path.dirname(__file__), "../../../web/frontend/templates")
templates = Jinja2Templates(directory=template_dir)

# Set up static files
static_dir = os.path.join(os.path.dirname(__file__), "../../../web/frontend/static")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

# HTML Routes (must come before API routes to avoid conflicts)
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page with navigation"""
    return templates.TemplateResponse("home.html", {"request": request})

@app.get("/strategies/view", response_class=HTMLResponse)
async def view_strategies(request: Request):
    """View all strategies"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM strategies ORDER BY id DESC")
    strategies = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return templates.TemplateResponse("strategies.html", {"request": request, "strategies": strategies})

@app.get("/backtests/view", response_class=HTMLResponse)
async def view_backtests(request: Request):
    """View all backtest results"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT b.*, s.name as strategy_name
        FROM backtests b
        LEFT JOIN strategies s ON b.strategy_id = s.id
        ORDER BY b.id DESC
    """)
    backtests = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return templates.TemplateResponse("backtest_list.html", {"request": request, "backtests": backtests})

@app.get("/backtests/{backtest_id}/view", response_class=HTMLResponse)
async def view_backtest_detail(request: Request, backtest_id: str):
    """View detailed backtest results"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT b.*, s.name as strategy_name, s.description as strategy_description
        FROM backtests b
        LEFT JOIN strategies s ON b.strategy_id = s.id
        WHERE b.id = ?
    """, (backtest_id,))
    backtest = cursor.fetchone()
    conn.close()

    if backtest is None:
        raise HTTPException(status_code=404, detail="Backtest not found")

    backtest_dict = dict(backtest)
    return templates.TemplateResponse("backtest_detail.html", {"request": request, "backtest": backtest_dict})

@app.get("/backtests/run", response_class=HTMLResponse)
async def run_backtest_form(request: Request):
    """Display backtest form with user-selectable parameters"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM strategies ORDER BY name")
    strategies = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return templates.TemplateResponse("run_backtest.html", {
        "request": request,
        "strategies": strategies,
        "symbols": ["BTCUSDT", "ETHUSDT"],
        "intervals": ["1m", "5m", "15m", "1h", "4h", "1d"]
    })

@app.get("/backtests/{backtest_id}/chart", response_class=HTMLResponse)
async def view_backtest_chart(request: Request, backtest_id: str):
    """Display TradingView chart with backtest results"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT b.*, s.name as strategy_name
        FROM backtests b
        LEFT JOIN strategies s ON b.strategy_id = s.id
        WHERE b.id = ?
    """, (backtest_id,))
    backtest = cursor.fetchone()
    conn.close()

    if backtest is None:
        raise HTTPException(status_code=404, detail="Backtest not found")

    backtest_dict = dict(backtest)

    # For now, return to detail view
    # TODO: Implement full chart visualization with trades and market data
    return templates.TemplateResponse("backtest_chart.html", {
        "request": request,
        "backtest": backtest_dict
    })

# API Routes
@app.get("/strategies")
def get_strategies():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM strategies")
    strategies = cursor.fetchall()
    conn.close()
    return strategies

@app.post("/strategies", status_code=201)
def create_strategy(strategy: dict):
    return strategy_service.create_strategy(strategy["name"], strategy["description"], strategy["code"])

@app.get("/strategies/{strategy_id}")
def get_strategy(strategy_id: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM strategies WHERE id = ?", (strategy_id,))
    strategy = cursor.fetchone()
    conn.close()
    if strategy is None:
        raise HTTPException(status_code=404, detail="Strategy not found")
    return strategy

@app.post("/backtests")
def run_backtest(backtest: dict):
    return backtesting_service.backtest_strategy(backtest["strategy_id"], backtest["start_time"], backtest["end_time"])

@app.post("/backtests/run")
async def execute_backtest(request: dict):
    """
    Execute a backtest with user-specified parameters.

    Request body:
    - strategy_id: UUID of the strategy
    - symbol: Trading instrument (BTCUSDT, ETHUSDT)
    - interval: Timeframe (1m, 5m, 15m, 1h, 4h, 1d)
    - start_date: Start date (ISO 8601)
    - end_date: End date (ISO 8601)
    - initial_balance: Starting balance (default 10000.0)
    """
    strategy_id = request.get("strategy_id")
    symbol = request.get("symbol", "BTCUSDT")
    interval = request.get("interval", "1d")
    start_date = request.get("start_date")
    end_date = request.get("end_date")
    initial_balance = float(request.get("initial_balance", 10000.0))

    # Validation
    if not strategy_id:
        raise HTTPException(status_code=400, detail="strategy_id is required")
    if not start_date or not end_date:
        raise HTTPException(status_code=400, detail="start_date and end_date are required")
    if symbol not in ["BTCUSDT", "ETHUSDT"]:
        raise HTTPException(status_code=400, detail="Invalid symbol. Supported: BTCUSDT, ETHUSDT")
    if interval not in ["1m", "5m", "15m", "1h", "4h", "1d"]:
        raise HTTPException(status_code=400, detail="Invalid interval. Supported: 1m, 5m, 15m, 1h, 4h, 1d")

    # Check if strategy exists
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM strategies WHERE id = ?", (strategy_id,))
    strategy = cursor.fetchone()
    conn.close()

    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")

    # Convert dates to ISO 8601 datetime format
    start_time = f"{start_date}T00:00:00Z"
    end_time = f"{end_date}T23:59:59Z"

    try:
        # Execute backtest
        result = backtesting_service.backtest_strategy(
            strategy_id=strategy_id,
            start_time=start_time,
            end_time=end_time,
            symbol=symbol,
            initial_balance=initial_balance,
            interval=interval
        )

        backtest_result = result['backtest_result']
        trades = result['trades']
        market_data = result['market_data']

        # Convert Trade objects to dicts for JSON serialization
        trades_dict = []
        for trade in trades:
            trades_dict.append({
                "timestamp": trade.timestamp,
                "direction": trade.direction,
                "price": trade.price,
                "quantity": trade.quantity,
                "commission": trade.commission,
                "pl": trade.pl
            })

        # Convert market data timestamps to ISO format
        market_data_formatted = []
        for bar in market_data:
            timestamp = bar['timestamp']
            if isinstance(timestamp, int):
                from datetime import datetime
                timestamp = datetime.fromtimestamp(timestamp / 1000).isoformat() + 'Z'
            market_data_formatted.append({
                "timestamp": timestamp,
                "open": bar['open'],
                "high": bar['high'],
                "low": bar['low'],
                "close": bar['close'],
                "volume": bar['volume']
            })

        # Cache the chart data for later retrieval
        backtest_id = backtest_result.id
        backtest_chart_cache[backtest_id] = {
            "trades": trades_dict,
            "market_data": market_data_formatted
        }

        # Keep cache size manageable (max 100 entries, FIFO)
        if len(backtest_chart_cache) > 100:
            backtest_chart_cache.popitem(last=False)

        return {
            "backtest_id": backtest_id,
            "strategy_name": dict(strategy)['name'],
            "symbol": symbol,
            "interval": interval,
            "start_date": start_date,
            "end_date": end_date,
            "total_pl": backtest_result.total_pl,
            "return_pct": (backtest_result.total_pl / initial_balance) * 100,
            "total_trades": backtest_result.positive_trades + backtest_result.negative_trades,
            "positive_trades": backtest_result.positive_trades,
            "negative_trades": backtest_result.negative_trades,
            "sharpe_ratio": backtest_result.sharpe_ratio,
            "max_drawdown": backtest_result.max_drawdown,
            "trades": trades_dict,
            "market_data": market_data_formatted
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Backtest execution failed: {str(e)}")

@app.get("/api/backtests/{backtest_id}")
def get_backtest(backtest_id: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM backtests WHERE id = ?", (backtest_id,))
    backtest = cursor.fetchone()
    conn.close()
    if backtest is None:
        raise HTTPException(status_code=404, detail="Backtest not found")
    return backtest

@app.get("/api/backtests/{backtest_id}/chart-data")
def get_backtest_chart_data(backtest_id: str):
    """
    Retrieve chart data (trades and market_data) for a backtest.
    Data is only available for backtests run through the new API (POST /backtests/run).
    """
    if backtest_id not in backtest_chart_cache:
        raise HTTPException(
            status_code=404,
            detail="Chart data not found. This backtest may have been run before chart visualization was implemented, or the server was restarted."
        )

    return JSONResponse(content=backtest_chart_cache[backtest_id])

@app.post("/tune")
def tune_strategy(request: dict):
    """
    Run parameter tuning using grid search.

    Request body:
    - strategy_id: ID of the strategy to tune
    - param_grid: Dictionary mapping parameter names to lists of values
    - start_time: Start time for backtesting
    - end_time: End time for backtesting
    - metric: Metric to optimize (default: sharpe_ratio)
    """
    strategy_id = request["strategy_id"]
    param_grid = request["param_grid"]
    start_time = request["start_time"]
    end_time = request["end_time"]
    metric = request.get("metric", "sharpe_ratio")

    # Run grid search
    results = tuning_service.grid_search(
        strategy_id=strategy_id,
        param_grid=param_grid,
        start_time=start_time,
        end_time=end_time
    )

    # Get best result
    best = tuning_service.get_best_result(results, metric=metric)

    return {
        "best_parameters": best["parameters"],
        "best_result": best["backtest_result"],
        "all_results": results
    }
