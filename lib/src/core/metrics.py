"""
Performance Metrics Calculator

Calculates trading strategy performance metrics.
"""

import numpy as np
from typing import List, Dict

class PerformanceMetrics:
    """Calculate comprehensive trading performance metrics"""

    @staticmethod
    def calculate_metrics(equity_curve: List[Dict], trades: List[Dict], initial_balance: float) -> Dict:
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
    def _is_profitable_trade(trade: Dict, all_trades: List[Dict]) -> bool:
        """Check if a trade was profitable"""
        if trade['type'] == 'SELL':
            # Find corresponding buy
            for t in reversed(all_trades[:all_trades.index(trade)]):
                if t['type'] == 'BUY':
                    return trade['price'] > t['price']
        return False

    @staticmethod
    def _is_closed_trade(trade: Dict, all_trades: List[Dict]) -> bool:
        """Check if a trade position was closed"""
        return trade['type'] == 'SELL'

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
    def _calculate_avg_trade_duration(trades: List[Dict]) -> float:
        """Calculate average trade duration in hours"""
        if len(trades) < 2:
            return 0.0

        durations = []
        buy_time = None

        for trade in trades:
            if trade['type'] == 'BUY':
                buy_time = trade['timestamp']
            elif trade['type'] == 'SELL' and buy_time:
                duration_ms = trade['timestamp'] - buy_time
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
