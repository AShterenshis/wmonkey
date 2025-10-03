import unittest
from lib.src.services.strategy_service import StrategyService

class TestStrategyService(unittest.TestCase):

    def test_create_strategy(self):
        strategy_service = StrategyService()
        strategy = strategy_service.create_strategy(
            name="Test Strategy",
            description="A test strategy",
            code="print('hello')"
        )
        self.assertIsNotNone(strategy.id)
        self.assertEqual(strategy.name, "Test Strategy")

if __name__ == '__main__':
    unittest.main()