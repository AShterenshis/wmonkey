"""
Simple Moving Average Crossover Strategy

This strategy buys when the short-term MA crosses above the long-term MA
and sells when it crosses below.
"""

def handle_bar(context, bar):
    """
    Strategy logic called for each price bar.

    Args:
        context: Trading context with methods and state
        bar: Current price bar data
    """
    # Calculate moving averages
    short_ma = context.ma(10)  # 10-period moving average
    long_ma = context.ma(30)   # 30-period moving average

    # Simple crossover logic
    if short_ma > long_ma:
        # Bullish signal - buy
        context.order(context.symbol, 100)
    else:
        # Bearish signal - sell
        context.order(context.symbol, -100)
