"""
Simple Moving Average Crossover Strategy - Fixed Version

This strategy buys when short MA crosses above long MA
and sells when it crosses below, with proper signal logic.
"""

def handle_bar(context, bar):
    """
    Strategy logic called for each price bar.

    Args:
        context: Trading context with methods and state
        bar: Current price bar data
    """
    # Need enough data for MAs
    if len(context.price_history) < 31:
        return

    # Calculate moving averages
    short_ma = context.ma(10)  # 10-period moving average
    long_ma = context.ma(30)   # 30-period moving average

    # Track previous state (initialize if not exists)
    if not hasattr(context, 'prev_short_ma'):
        context.prev_short_ma = short_ma
        context.prev_long_ma = long_ma
        return

    # Detect crossover
    prev_short_ma = context.prev_short_ma
    prev_long_ma = context.prev_long_ma

    # Golden cross - short MA crosses above long MA (bullish signal)
    if prev_short_ma <= prev_long_ma and short_ma > long_ma:
        if context.position == 0:
            # Buy signal - enter long position
            context.order(context.symbol, 1)  # Buy 1 BTC

    # Death cross - short MA crosses below long MA (bearish signal)
    elif prev_short_ma >= prev_long_ma and short_ma < long_ma:
        if context.position > 0:
            # Sell signal - close long position
            context.order(context.symbol, -context.position)

    # Update previous values
    context.prev_short_ma = short_ma
    context.prev_long_ma = long_ma
