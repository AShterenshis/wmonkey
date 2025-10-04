import unittest
from click.testing import CliRunner
from cli.src.commands import cli

class TestCommands(unittest.TestCase):

    def test_strategies_create(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["strategies", "create", "--name", "Test Strategy", "--description", "A test strategy", "--code-file", "dummy_strategy.py"])
        self.assertEqual(result.exit_code, 0)
        self.assertIn("Strategy created", result.output)

    def test_backtest(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["backtest", "run", "--strategy-id", "123", "--start-time", "2024-01-01T00:00:00Z", "--end-time", "2024-12-31T23:59:59Z"])
        self.assertEqual(result.exit_code, 0)
        self.assertIn("Backtest completed", result.output)

    def test_papertrade(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["papertrade", "--strategy-id", "123"])
        self.assertEqual(result.exit_code, 0)
        self.assertIn("Papertrade completed", result.output)

    def test_backtest_get(self):
        runner = CliRunner()
        # This test will require a backtest to be created first
        # For now, we will just assert that the command can be called
        result = runner.invoke(cli, ["backtest", "get", "--backtest-id", "123"])
        self.assertEqual(result.exit_code, 0)
        self.assertIn("Backtest not found", result.output)

    def test_tune(self):
        runner = CliRunner()
        result = runner.invoke(cli, [
            "tune",
            "--strategy-id", "123",
            "--param", "ma_period:10,20,30",
            "--param", "threshold:0.01,0.02",
            "--start-time", "2023-01-01T00:00:00Z",
            "--end-time", "2023-12-31T23:59:59Z",
            "--metric", "sharpe_ratio"
        ])
        self.assertEqual(result.exit_code, 0)
        self.assertIn("Tuning completed", result.output)
        self.assertIn("Best parameters", result.output)

if __name__ == '__main__':
    unittest.main()
