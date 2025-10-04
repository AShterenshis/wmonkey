import uuid
from lib.src.models.models import BacktestResult
from lib.src.core.database import get_db_connection

class BacktestingService:

    def backtest_strategy(self, strategy_id: str, start_time: str, end_time: str) -> BacktestResult:
        backtest_id = str(uuid.uuid4())
        # TODO: Implement actual backtesting logic
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO backtests (id, strategy_id, start_time, end_time) VALUES (?, ?, ?, ?)",
            (backtest_id, strategy_id, start_time, end_time)
        )
        conn.commit()
        conn.close()
        return BacktestResult(
            id=backtest_id,
            strategy_id=strategy_id,
            start_time=start_time,
            end_time=end_time,
            total_pl=0.0,
            win_loss_ratio=0.0,
            sharpe_ratio=0.0,
            max_drawdown=0.0,
            average_trade_duration=0.0
        )

    def get_backtest_result(self, backtest_id: str) -> BacktestResult:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM backtests WHERE id = ?", (backtest_id,))
        row = cursor.fetchone()
        conn.close()
        if row is None:
            return None
        return BacktestResult(**dict(row))
