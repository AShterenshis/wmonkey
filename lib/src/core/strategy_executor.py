"""
Strategy Execution Engine

Executes trading strategies with a sandboxed context.
"""

import numpy as np
from typing import List, Dict, Any
from lib.src.models.models import Trade

class TradingContext:
    """Context object passed to strategy functions"""

    def __init__(self, symbol: str, initial_balance: float = 10000.0):
        self.symbol = symbol
        self.balance = initial_balance
        self.initial_balance = initial_balance
        self.position = 0  # Current position size
        self.trades = []
        self.price_history = []
        self.equity_curve = []

    def order(self, symbol: str, quantity: int):
        """Place an order"""
        if symbol != self.symbol:
            return

        # Store order for execution
        self.pending_order = quantity

    def ma(self, period: int) -> float:
        """Calculate moving average"""
        if len(self.price_history) < period:
            return 0.0
        return np.mean([bar['close'] for bar in self.price_history[-period:]])

    def rsi(self, period: int = 14) -> float:
        """Calculate RSI"""
        if len(self.price_history) < period + 1:
            return 50.0

        closes = [bar['close'] for bar in self.price_history[-(period+1):]]
        deltas = np.diff(closes)
        gains = np.where(deltas > 0, deltas, 0)
        losses = np.where(deltas < 0, -deltas, 0)

        avg_gain = np.mean(gains)
        avg_loss = np.mean(losses)

        if avg_loss == 0:
            return 100.0

        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        return rsi

    @property
    def portfolio(self) -> Dict[str, Any]:
        """Get current portfolio state"""
        current_price = self.price_history[-1]['close'] if self.price_history else 0
        return {
            'balance': self.balance,
            'position': self.position,
            'equity': self.balance + (self.position * current_price),
            'unrealized_pnl': self.position * current_price if current_price else 0
        }


class StrategyExecutor:
    """Executes trading strategies against historical data"""

    def __init__(self):
        self.context = None

    def execute(self, strategy_code: str, market_data: List[Dict], symbol: str, initial_balance: float = 10000.0) -> Dict:
        """
        Execute strategy against historical market data.

        Args:
            strategy_code: Python code defining the strategy
            market_data: List of OHLCV bars
            symbol: Trading symbol
            initial_balance: Starting capital

        Returns:
            Dict with execution results and metrics
        """
        # Create context
        self.context = TradingContext(symbol, initial_balance)

        # Compile strategy
        strategy_globals = {}
        exec(strategy_code, strategy_globals)
        handle_bar = strategy_globals.get('handle_bar')

        if not handle_bar:
            raise ValueError("Strategy must define handle_bar function")

        # Execute strategy bar by bar
        for i, bar in enumerate(market_data):
            self.context.price_history.append(bar)
            self.context.pending_order = None

            # Call strategy
            try:
                handle_bar(self.context, bar)
            except Exception as e:
                print(f"Error executing strategy at bar {i}: {e}")
                continue

            # Execute pending orders
            if self.context.pending_order is not None:
                self._execute_order(self.context.pending_order, bar['close'])

            # Record equity
            equity = self.context.balance + (self.context.position * bar['close'])
            self.context.equity_curve.append({
                'timestamp': bar['timestamp'],
                'equity': equity,
                'balance': self.context.balance,
                'position': self.context.position
            })

        # Convert trades to Trade objects with P/L calculation
        trade_objects = self._convert_to_trade_objects(self.context.trades)

        return {
            'context': self.context,
            'final_equity': self.context.equity_curve[-1]['equity'] if self.context.equity_curve else initial_balance,
            'trades': trade_objects,
            'equity_curve': self.context.equity_curve
        }

    def _convert_to_trade_objects(self, trades_list: List[Dict]) -> List[Trade]:
        """Convert internal trade dicts to Trade objects with P/L"""
        trade_objects = []
        entry_price = None
        entry_quantity = 0

        for trade in trades_list:
            # Convert timestamp to ISO 8601 format
            timestamp = trade['timestamp']
            if isinstance(timestamp, int):
                from datetime import datetime
                timestamp = datetime.fromtimestamp(timestamp / 1000).isoformat() + 'Z'

            direction = trade['type']
            price = trade['price']
            quantity = trade['quantity']
            commission = trade['commission']

            # Calculate P/L
            pl = 0.0
            if direction == 'BUY':
                entry_price = price
                entry_quantity = quantity
            elif direction == 'SELL' and entry_price:
                # Calculate profit/loss for closing position
                pl = (price - entry_price) * quantity - trade['commission']
                # If we also had commission on entry, subtract it
                if trade_objects:
                    pl -= trade_objects[-1].commission

            trade_obj = Trade(
                timestamp=timestamp,
                direction=direction,
                price=price,
                quantity=quantity,
                commission=commission,
                pl=pl
            )
            trade_objects.append(trade_obj)

        return trade_objects

    def _execute_order(self, quantity: int, price: float):
        """Execute an order"""
        # Calculate order value
        order_value = abs(quantity) * price
        commission = order_value * 0.001  # 0.1% commission

        # Check if we have enough balance
        if quantity > 0:  # Buy
            total_cost = order_value + commission
            if total_cost > self.context.balance:
                return  # Insufficient funds

            self.context.balance -= total_cost
            self.context.position += quantity

            self.context.trades.append({
                'timestamp': self.context.price_history[-1]['timestamp'],
                'type': 'BUY',
                'quantity': quantity,
                'price': price,
                'value': order_value,
                'commission': commission
            })

        elif quantity < 0:  # Sell
            sell_quantity = abs(quantity)
            if sell_quantity > self.context.position:
                sell_quantity = self.context.position  # Can't sell more than we have

            if sell_quantity == 0:
                return

            sell_value = sell_quantity * price
            self.context.balance += sell_value - commission
            self.context.position -= sell_quantity

            self.context.trades.append({
                'timestamp': self.context.price_history[-1]['timestamp'],
                'type': 'SELL',
                'quantity': sell_quantity,
                'price': price,
                'value': sell_value,
                'commission': commission
            })
