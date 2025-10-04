import uuid
from lib.src.models.models import BacktestResult
from lib.src.core.database import get_db_connection
from lib.src.core.market_data import BinanceAPI
from lib.src.core.strategy_executor import StrategyExecutor
from lib.src.core.metrics import PerformanceMetrics

class BacktestingService:

    def backtest_strategy(self, strategy_id: str, start_time: str, end_time: str, symbol: str = "BTCUSDT", initial_balance: float = 10000.0, interval: str = "1d") -> dict:
        backtest_id = str(uuid.uuid4())

        # Get strategy code from database
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT code FROM strategies WHERE id = ?", (strategy_id,))
        row = cursor.fetchone()

        if not row:
            raise ValueError(f"Strategy {strategy_id} not found")

        strategy_code = row['code']

        print(f"Fetching market data for {symbol} from {start_time} to {end_time}...")

        # Fetch market data
        binance = BinanceAPI()
        try:
            market_data = binance.get_historical_data(symbol, start_time, end_time, interval=interval)
            print(f"✓ Fetched {len(market_data)} data points")
        except Exception as e:
            print(f"Error fetching market data: {e}")
            market_data = []

        if not market_data:
            print("Warning: No market data available, using placeholder values")
            # Use placeholder values if data fetch fails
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
                positive_trades=0,
                negative_trades=0,
                win_loss_ratio=0.0,
                sharpe_ratio=0.0,
                max_drawdown=0.0,
                average_trade_duration=0.0
            )

        print("Executing strategy...")

        # Execute strategy
        executor = StrategyExecutor()
        execution_result = executor.execute(strategy_code, market_data, symbol, initial_balance)

        print(f"✓ Strategy executed, {len(execution_result['trades'])} trades")

        # Calculate metrics
        print("Calculating performance metrics...")
        metrics = PerformanceMetrics.calculate_metrics(
            execution_result['equity_curve'],
            execution_result['trades'],
            initial_balance
        )

        print("✓ Metrics calculated")

        # Store results in database
        cursor.execute(
            """INSERT INTO backtests (id, strategy_id, start_time, end_time, total_pl, positive_trades,
               negative_trades, win_loss_ratio, sharpe_ratio, max_drawdown, average_trade_duration)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (backtest_id, strategy_id, start_time, end_time,
             metrics['total_pl'], metrics['positive_trades'], metrics['negative_trades'],
             metrics['win_loss_ratio'], metrics['sharpe_ratio'],
             metrics['max_drawdown'], metrics['average_trade_duration'])
        )
        conn.commit()
        conn.close()

        backtest_result = BacktestResult(
            id=backtest_id,
            strategy_id=strategy_id,
            start_time=start_time,
            end_time=end_time,
            total_pl=metrics['total_pl'],
            positive_trades=metrics['positive_trades'],
            negative_trades=metrics['negative_trades'],
            win_loss_ratio=metrics['win_loss_ratio'],
            sharpe_ratio=metrics['sharpe_ratio'],
            max_drawdown=metrics['max_drawdown'],
            average_trade_duration=metrics['average_trade_duration']
        )

        # Return enhanced result with trades and market data for visualization
        return {
            'backtest_result': backtest_result,
            'trades': execution_result['trades'],
            'market_data': market_data,
            'interval': interval,
            'symbol': symbol
        }

    def get_backtest_result(self, backtest_id: str) -> BacktestResult:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM backtests WHERE id = ?", (backtest_id,))
        row = cursor.fetchone()
        conn.close()
        if row is None:
            return None
        return BacktestResult(**dict(row))
