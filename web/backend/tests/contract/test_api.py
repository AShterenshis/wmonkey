import unittest
from fastapi.testclient import TestClient
from web.backend.src.api import app

class TestApi(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def test_get_strategies(self):
        response = self.client.get("/strategies")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), [])

    def test_create_strategy(self):
        response = self.client.post("/strategies", json={"name": "Test Strategy", "description": "A test strategy", "code": "print('hello')"})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["name"], "Test Strategy")

    def test_get_strategy(self):
        # This will fail until we have a way to get a strategy by id
        response = self.client.get("/strategies/123")
        self.assertEqual(response.status_code, 404)

    def test_run_backtest(self):
        response = self.client.post("/backtests", json={"strategy_id": "123", "start_time": "2023-01-01T00:00:00Z", "end_time": "2023-12-31T23:59:59Z"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("id", response.json())

    def test_get_backtest(self):
        # This will fail until we have a way to get a backtest by id
        response = self.client.get("/backtests/123")
        self.assertEqual(response.status_code, 404)

    def test_tune_strategy(self):
        response = self.client.post("/tune", json={
            "strategy_id": "123",
            "param_grid": {
                "ma_period": [10, 20, 30],
                "threshold": [0.01, 0.02]
            },
            "start_time": "2023-01-01T00:00:00Z",
            "end_time": "2023-12-31T23:59:59Z",
            "metric": "sharpe_ratio"
        })
        self.assertEqual(response.status_code, 200)
        result = response.json()
        self.assertIn("best_parameters", result)
        self.assertIn("best_result", result)
        self.assertIn("all_results", result)

if __name__ == '__main__':
    unittest.main()
