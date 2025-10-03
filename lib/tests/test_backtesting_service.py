import unittest
from lib.src.services.backtesting_service import BacktestingService

class TestBacktestingService(unittest.TestCase):

    def test_backtest_strategy(self):
        backtesting_service = BacktestingService()
        # This test will require a strategy to be created first
        # For now, we will just assert that the service can be instantiated
        self.assertIsNotNone(backtesting_service)

if __name__ == '__main__':
    unittest.main()