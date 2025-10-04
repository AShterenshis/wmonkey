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

@cli.group()
def backtest():
    pass

@backtest.command()
@click.option('--strategy-id', required=True)
@click.option('--start-time', required=True)
@click.option('--end-time', required=True)
def run(strategy_id, start_time, end_time):
    backtesting_service = BacktestingService()
    result = backtesting_service.backtest_strategy(strategy_id, start_time, end_time)
    click.echo(f"Backtest completed. Result ID: {result.id}")
@backtest.command()
@click.option('--backtest-id', required=True)
def get(backtest_id):
    backtesting_service = BacktestingService()
    result = backtesting_service.get_backtest_result(backtest_id)
    if result is None:
        click.echo("Backtest not found")
    else:
        click.echo("Backtest result:")
        click.echo(f"  ID: {result.id}")
        click.echo(f"  Strategy ID: {result.strategy_id}")
        click.echo(f"  Start Time: {result.start_time}")
        click.echo(f"  End Time: {result.end_time}")
        click.echo(f"  Total P/L: {result.total_pl}")
        click.echo(f"  Win/Loss Ratio: {result.win_loss_ratio}")
        click.echo(f"  Sharpe Ratio: {result.sharpe_ratio}")
        click.echo(f"  Max Drawdown: {result.max_drawdown}")
        click.echo(f"  Average Trade Duration: {result.average_trade_duration}")

@backtest.command()
@click.option('--backtest-id', required=True)
def get(backtest_id):
    backtesting_service = BacktestingService()
    result = backtesting_service.get_backtest_result(backtest_id)
    if result is None:
        click.echo("Backtest not found")
    else:
        click.echo("Backtest result:")
        click.echo(f"  ID: {result.id}")
        click.echo(f"  Strategy ID: {result.strategy_id}")
        click.echo(f"  Start Time: {result.start_time}")
        click.echo(f"  End Time: {result.end_time}")
        click.echo(f"  Total P/L: {result.total_pl}")
        click.echo(f"  Win/Loss Ratio: {result.win_loss_ratio}")
        click.echo(f"  Sharpe Ratio: {result.sharpe_ratio}")
        click.echo(f"  Max Drawdown: {result.max_drawdown}")
        click.echo(f"  Average Trade Duration: {result.average_trade_duration}")

from lib.src.services.paper_trading_service import PaperTradingService

@cli.command()
@click.option('--strategy-id', required=True)
def papertrade(strategy_id):
    paper_trading_service = PaperTradingService()
    account = paper_trading_service.paper_trade_strategy(strategy_id)
    click.echo(f"Papertrade completed. Account ID: {account.id}")

from lib.src.services.tuning_service import TuningService

@cli.command()
@click.option('--strategy-id', required=True)
@click.option('--param', multiple=True, required=True, help='Parameter in format name:val1,val2,val3')
@click.option('--start-time', required=True)
@click.option('--end-time', required=True)
@click.option('--metric', default='sharpe_ratio', help='Metric to optimize (default: sharpe_ratio)')
def tune(strategy_id, param, start_time, end_time, metric):
    """Run parameter tuning using grid search"""
    # Parse parameter specifications
    param_grid = {}
    for p in param:
        name, values = p.split(':')
        # Convert string values to appropriate types
        value_list = []
        for v in values.split(','):
            try:
                # Try to convert to float/int
                if '.' in v:
                    value_list.append(float(v))
                else:
                    value_list.append(int(v))
            except ValueError:
                # Keep as string if conversion fails
                value_list.append(v)
        param_grid[name] = value_list

    tuning_service = TuningService()

    click.echo(f"Running grid search with {len(param_grid)} parameters...")
    results = tuning_service.grid_search(
        strategy_id=strategy_id,
        param_grid=param_grid,
        start_time=start_time,
        end_time=end_time
    )

    click.echo(f"Tuning completed. Tested {len(results)} parameter combinations.")

    # Get best result
    best = tuning_service.get_best_result(results, metric=metric)

    click.echo("\nBest parameters:")
    for key, value in best["parameters"].items():
        click.echo(f"  {key}: {value}")
    click.echo(f"\n{metric.capitalize()}: {best['backtest_result'][metric]}")
