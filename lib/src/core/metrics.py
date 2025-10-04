"""
Performance Metrics Calculator

Calculates trading strategy performance metrics.
"""

import numpy as np
from typing import List, Dict, Union
from lib.src.models.models import Trade

class PerformanceMetrics:
    """Calculate comprehensive trading performance metrics"""

    @staticmethod
    def calculate_metrics(equity_curve: List[Dict], trades: List[Union[Dict, Trade]], initial_balance: float) -> Dict:
        """
        Calculate all performance metrics.

        Args:
            equity_curve: List of equity snapshots over time
            trades: List of executed trades
            initial_balance: Starting capital

        Returns:
            Dict with all calculated metrics
        """
        if not equity_curve:
            return PerformanceMetrics._empty_metrics()

        final_equity = equity_curve[-1]['equity']
        total_pl = final_equity - initial_balance

        # Calculate returns series
        equity_values = [snapshot['equity'] for snapshot in equity_curve]
        returns = np.diff(equity_values) / equity_values[:-1]

        # Separate winning and losing trades
        winning_trades = [t for t in trades if PerformanceMetrics._is_profitable_trade(t, trades)]
        losing_trades = [t for t in trades if not PerformanceMetrics._is_profitable_trade(t, trades) and PerformanceMetrics._is_closed_trade(t, trades)]

        positive_trades = len(winning_trades)
        negative_trades = len(losing_trades)

        # Win/Loss Ratio
        win_loss_ratio = positive_trades / negative_trades if negative_trades > 0 else (positive_trades if positive_trades > 0 else 0)

        # Sharpe Ratio (annualized, assuming daily data)
        sharpe_ratio = PerformanceMetrics._calculate_sharpe_ratio(returns)

        # Max Drawdown
        max_drawdown = PerformanceMetrics._calculate_max_drawdown(equity_values)

        # Average Trade Duration
        avg_trade_duration = PerformanceMetrics._calculate_avg_trade_duration(trades)

        return {
            'total_pl': total_pl,
            'positive_trades': positive_trades,
            'negative_trades': negative_trades,
            'win_loss_ratio': win_loss_ratio,
            'sharpe_ratio': sharpe_ratio,
            'max_drawdown': max_drawdown,
            'average_trade_duration': avg_trade_duration,
            'total_trades': len(trades),
            'final_equity': final_equity,
            'return_pct': (total_pl / initial_balance) * 100
        }

    @staticmethod
    def _get_trade_direction(trade: Union[Dict, Trade]) -> str:
        """Get trade direction from either Dict or Trade object"""
        if isinstance(trade, Trade):
            return trade.direction
        return trade.get('type', trade.get('direction', ''))

    @staticmethod
    def _get_trade_price(trade: Union[Dict, Trade]) -> float:
        """Get trade price from either Dict or Trade object"""
        if isinstance(trade, Trade):
            return trade.price
        return trade['price']

    @staticmethod
    def _is_profitable_trade(trade: Union[Dict, Trade], all_trades: List[Union[Dict, Trade]]) -> bool:
        """Check if a trade was profitable"""
        direction = PerformanceMetrics._get_trade_direction(trade)
        if direction == 'SELL':
            # Find corresponding buy
            trade_idx = all_trades.index(trade)
            for t in reversed(all_trades[:trade_idx]):
                if PerformanceMetrics._get_trade_direction(t) == 'BUY':
                    return PerformanceMetrics._get_trade_price(trade) > PerformanceMetrics._get_trade_price(t)
        return False

    @staticmethod
    def _is_closed_trade(trade: Union[Dict, Trade], all_trades: List[Union[Dict, Trade]]) -> bool:
        """Check if a trade position was closed"""
        return PerformanceMetrics._get_trade_direction(trade) == 'SELL'

    @staticmethod
    def _calculate_sharpe_ratio(returns: np.ndarray, risk_free_rate: float = 0.02) -> float:
        """Calculate annualized Sharpe ratio"""
        if len(returns) == 0:
            return 0.0

        excess_returns = returns - (risk_free_rate / 252)  # Daily risk-free rate
        if np.std(returns) == 0:
            return 0.0

        sharpe = np.mean(excess_returns) / np.std(returns)
        return sharpe * np.sqrt(252)  # Annualize

    @staticmethod
    def _calculate_max_drawdown(equity_values: List[float]) -> float:
        """Calculate maximum drawdown"""
        if not equity_values:
            return 0.0

        peak = equity_values[0]
        max_dd = 0.0

        for value in equity_values:
            if value > peak:
                peak = value
            dd = (peak - value) / peak
            if dd > max_dd:
                max_dd = dd

        return max_dd

    @staticmethod
    def _get_trade_timestamp(trade: Union[Dict, Trade]) -> Union[int, str]:
        """Get trade timestamp from either Dict or Trade object"""
        if isinstance(trade, Trade):
            return trade.timestamp
        return trade['timestamp']

    @staticmethod
    def _calculate_avg_trade_duration(trades: List[Union[Dict, Trade]]) -> float:
        """Calculate average trade duration in hours"""
        if len(trades) < 2:
            return 0.0

        durations = []
        buy_time = None

        for trade in trades:
            direction = PerformanceMetrics._get_trade_direction(trade)
            timestamp = PerformanceMetrics._get_trade_timestamp(trade)

            if direction == 'BUY':
                buy_time = timestamp
            elif direction == 'SELL' and buy_time:
                # Handle both int (milliseconds) and string (ISO 8601) timestamps
                if isinstance(timestamp, str):
                    from datetime import datetime
                    timestamp_ms = int(datetime.fromisoformat(timestamp.replace('Z', '+00:00')).timestamp() * 1000)
                    buy_time_ms = int(datetime.fromisoformat(buy_time.replace('Z', '+00:00')).timestamp() * 1000) if isinstance(buy_time, str) else buy_time
                else:
                    timestamp_ms = timestamp
                    buy_time_ms = buy_time

                duration_ms = timestamp_ms - buy_time_ms
                duration_hours = duration_ms / (1000 * 60 * 60)
                durations.append(duration_hours)
                buy_time = None

        return np.mean(durations) if durations else 0.0

    @staticmethod
    def _empty_metrics() -> Dict:
        """Return empty metrics structure"""
        return {
            'total_pl': 0.0,
            'positive_trades': 0,
            'negative_trades': 0,
            'win_loss_ratio': 0.0,
            'sharpe_ratio': 0.0,
            'max_drawdown': 0.0,
            'average_trade_duration': 0.0,
            'total_trades': 0,
            'final_equity': 0.0,
            'return_pct': 0.0
        }
