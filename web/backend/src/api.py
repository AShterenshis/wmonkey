from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from lib.src.services.strategy_service import StrategyService
from lib.src.services.backtesting_service import BacktestingService
from lib.src.services.tuning_service import TuningService
from lib.src.core.database import get_db_connection
import os

app = FastAPI()
strategy_service = StrategyService()
backtesting_service = BacktestingService()
tuning_service = TuningService()

# Set up templates
template_dir = os.path.join(os.path.dirname(__file__), "../../../web/frontend/templates")
templates = Jinja2Templates(directory=template_dir)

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
