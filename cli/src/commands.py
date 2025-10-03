import click

from lib.src.services.strategy_service import StrategyService

@click.group()
def cli():
    pass

@cli.group()
def strategies():
    pass

@strategies.command()
@click.option('--name', required=True)
@click.option('--description', required=True)
@click.option('--code-file', required=True, type=click.Path(exists=True))
def create(name, description, code_file):
    with open(code_file, 'r') as f:
        code = f.read()
    strategy_service = StrategyService()
    strategy = strategy_service.create_strategy(name, description, code)
    click.echo(f"Strategy created with ID: {strategy.id}")

from lib.src.services.backtesting_service import BacktestingService

@cli.command()
@click.option('--strategy-id', required=True)
@click.option('--start-time', required=True)
@click.option('--end-time', required=True)
def backtest(strategy_id, start_time, end_time):
    backtesting_service = BacktestingService()
    result = backtesting_service.backtest_strategy(strategy_id, start_time, end_time)
    click.echo(f"Backtest completed. Result ID: {result.id}")

from lib.src.services.paper_trading_service import PaperTradingService

@cli.command()
@click.option('--strategy-id', required=True)
def papertrade(strategy_id):
    paper_trading_service = PaperTradingService()
    account = paper_trading_service.paper_trade_strategy(strategy_id)
    click.echo(f"Papertrade completed. Account ID: {account.id}")
