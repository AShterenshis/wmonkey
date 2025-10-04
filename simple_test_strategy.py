"""
Simple Test Strategy - Always Trading

This strategy trades frequently for testing purposes.
Buys when price is below 7-day MA, sells when above.
"""

def handle_bar(context, bar):
    """Simple momentum strategy for testing"""

    # Need at least 7 bars of history
    if len(context.price_history) < 7:
        return

    # Calculate 7-day moving average
    ma7 = context.ma(7)
    current_price = bar['close']

    # Simple logic: buy if below MA, sell if above
    if current_price < ma7 and context.position == 0:
        # Price below MA - buy signal
        context.order(context.symbol, 0.1)  # Buy 0.1 BTC

    elif current_price > ma7 and context.position > 0:
        # Price above MA - sell signal
        context.order(context.symbol, -context.position)  # Sell all
