def handle_bar(context, bar):
    # A simple moving average crossover strategy
    if context.ma1 > context.ma2:
        context.order(context.symbol, 100)
    else:
        context.order(context.symbol, -100)
