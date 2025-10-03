import unittest
from click.testing import CliRunner
from cli.src.commands import cli

class TestCommands(unittest.TestCase):

    def test_strategies_create(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["strategies", "create", "--name", "Test Strategy", "--description", "A test strategy", "--code-file", "/path/to/dummy/file.py"])
        self.assertEqual(result.exit_code, 0)
        self.assertIn("Strategy created", result.output)

    def test_backtest(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["backtest", "--strategy-id", "123"])
        self.assertEqual(result.exit_code, 0)
        self.assertIn("Backtest completed", result.output)

    def test_papertrade(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["papertrade", "--strategy-id", "123"])
        self.assertEqual(result.exit_code, 0)
        self.assertIn("Papertrade completed", result.output)

if __name__ == '__main__':
    unittest.main()
