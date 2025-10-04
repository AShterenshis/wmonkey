import unittest
from lib.src.services.tuning_service import TuningService

class TestTuningService(unittest.TestCase):

    def test_grid_search(self):
        """Test that grid search runs backtests for all parameter combinations"""
        tuning_service = TuningService()
        strategy_id = "test-strategy-123"

        # Define parameter grid
        param_grid = {
            "ma_period": [10, 20, 30],
            "threshold": [0.01, 0.02]
        }

        start_time = "2023-01-01T00:00:00Z"
        end_time = "2023-12-31T23:59:59Z"

        # Run grid search
        results = tuning_service.grid_search(
            strategy_id=strategy_id,
            param_grid=param_grid,
            start_time=start_time,
            end_time=end_time
        )

        # Should have 3 * 2 = 6 combinations
        self.assertEqual(len(results), 6)

        # Each result should have parameters and backtest result
        for result in results:
            self.assertIn("parameters", result)
            self.assertIn("backtest_result", result)
            self.assertIn("ma_period", result["parameters"])
            self.assertIn("threshold", result["parameters"])

    def test_get_best_result(self):
        """Test that get_best_result returns the result with highest metric value"""
        tuning_service = TuningService()

        # Create mock results
        results = [
            {"parameters": {"ma": 10}, "backtest_result": {"total_pl": 100.0, "sharpe_ratio": 1.5}},
            {"parameters": {"ma": 20}, "backtest_result": {"total_pl": 200.0, "sharpe_ratio": 2.0}},
            {"parameters": {"ma": 30}, "backtest_result": {"total_pl": 150.0, "sharpe_ratio": 1.8}},
        ]

        # Get best by total_pl
        best = tuning_service.get_best_result(results, metric="total_pl")
        self.assertEqual(best["parameters"]["ma"], 20)

        # Get best by sharpe_ratio
        best = tuning_service.get_best_result(results, metric="sharpe_ratio")
        self.assertEqual(best["parameters"]["ma"], 20)

if __name__ == '__main__':
    unittest.main()
