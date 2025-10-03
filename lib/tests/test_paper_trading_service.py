import unittest
from lib.src.services.paper_trading_service import PaperTradingService

class TestPaperTradingService(unittest.TestCase):

    def test_paper_trade_strategy(self):
        paper_trading_service = PaperTradingService()
        # This test will require a strategy to be created first
        # For now, we will just assert that the service can be instantiated
        self.assertIsNotNone(paper_trading_service)

if __name__ == '__main__':
    unittest.main()