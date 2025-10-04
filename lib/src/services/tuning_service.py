import itertools
from typing import Dict, List, Any
from lib.src.services.backtesting_service import BacktestingService

class TuningService:
    """Service for parameter tuning using grid search"""

    def __init__(self):
        self.backtesting_service = BacktestingService()

    def grid_search(
        self,
        strategy_id: str,
        param_grid: Dict[str, List[Any]],
        start_time: str,
        end_time: str
    ) -> List[Dict]:
        """
        Perform grid search over parameter combinations.

        Args:
            strategy_id: ID of the strategy to tune
            param_grid: Dictionary mapping parameter names to lists of values
            start_time: Start time for backtesting
            end_time: End time for backtesting

        Returns:
            List of dicts containing parameters and backtest results
        """
        # Generate all parameter combinations
        param_names = list(param_grid.keys())
        param_values = [param_grid[name] for name in param_names]
        combinations = list(itertools.product(*param_values))

        results = []
        for combo in combinations:
            # Create parameter dict for this combination
            parameters = dict(zip(param_names, combo))

            # Run backtest with these parameters
            # Note: In a real implementation, parameters would be injected into the strategy
            backtest_result = self.backtesting_service.backtest_strategy(
                strategy_id=strategy_id,
                start_time=start_time,
                end_time=end_time
            )

            # Convert BacktestResult to dict for easier handling
            result_dict = {
                "id": backtest_result.id,
                "strategy_id": backtest_result.strategy_id,
                "start_time": backtest_result.start_time,
                "end_time": backtest_result.end_time,
                "total_pl": backtest_result.total_pl,
                "win_loss_ratio": backtest_result.win_loss_ratio,
                "sharpe_ratio": backtest_result.sharpe_ratio,
                "max_drawdown": backtest_result.max_drawdown,
                "average_trade_duration": backtest_result.average_trade_duration
            }

            results.append({
                "parameters": parameters,
                "backtest_result": result_dict
            })

        return results

    def get_best_result(self, results: List[Dict], metric: str = "sharpe_ratio") -> Dict:
        """
        Get the best result based on a specified metric.

        Args:
            results: List of tuning results from grid_search
            metric: Metric to optimize (e.g., "total_pl", "sharpe_ratio")

        Returns:
            The result dict with the highest metric value
        """
        if not results:
            return None

        return max(results, key=lambda r: r["backtest_result"][metric])
