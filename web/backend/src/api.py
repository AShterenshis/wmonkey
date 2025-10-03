from fastapi import FastAPI, HTTPException
from lib.src.services.strategy_service import StrategyService
from lib.src.services.backtesting_service import BacktestingService
from lib.src.core.database import get_db_connection

app = FastAPI()
strategy_service = StrategyService()
backtesting_service = BacktestingService()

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

@app.get("/backtests/{backtest_id}")
def get_backtest(backtest_id: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM backtests WHERE id = ?", (backtest_id,))
    backtest = cursor.fetchone()
    conn.close()
    if backtest is None:
        raise HTTPException(status_code=404, detail="Backtest not found")
    return backtest
