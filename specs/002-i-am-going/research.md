# Research

## Strategy Definition Format

* **Decision**: A Python-based DSL (Domain Specific Language) for defining trading strategies.
* **Rationale**: A DSL provides a balance of flexibility and ease of use. It allows users to express complex logic without the steep learning curve of a general-purpose programming language. It also allows us to sandbox the execution of strategies, which is important for security.
* **Alternatives considered**: 
    *   **Visual Editor**: Easier for beginners, but can be limiting for complex strategies.
    *   **General-purpose language (Python)**: Most flexible, but has a steeper learning curve and security concerns.

## Trading Statistics Metrics

* **Decision**: The following metrics will be included:
    *   Total P/L
    *   Win/Loss Ratio
    *   Sharpe Ratio
    *   Max Drawdown
    *   Average trade duration
* **Rationale**: These are standard metrics that provide a good overview of a strategy's performance.
* **Alternatives considered**: We can add more metrics later as needed.

## Markets and Data Sources

* **Decision**: Initially, we will support BTC-USDT and ETH-USDT pairs from Binance.
* **Rationale**: These are the two most popular and liquid crypto markets. The Binance API is well-documented and reliable. Both pairs will be supported from v1.0 per spec requirements (FR-006).
* **Alternatives considered**: Other exchanges (e.g., Coinbase, Kraken), additional pairs.

## Interactive Interface

* **Decision**: The interface will be web-based, built with HTMX and Tailwind CSS.
* **Rationale**: This is consistent with the user's request. HTMX allows for dynamic interfaces without writing a lot of JavaScript.
* **Alternatives considered**: A single-page application (SPA) with a framework like React or Vue. This would be more complex to build and maintain.

## Storage

* **Decision**: We will use PostgreSQL for storage.
* **Rationale**: PostgreSQL is a powerful and reliable open-source relational database. It can handle the time-series data required for backtesting and has good support for Python.
* **Alternatives considered**: 
    *   **SQLite**: Simpler to set up, but may not be performant enough for large datasets.
    *   **Time-series database (e.g., InfluxDB)**: Optimized for time-series data, but may be overkill for our initial needs.

## Performance Goals

* **Decision**: Backtesting of a single strategy on one year of 1-minute data should complete in under 5 seconds.
* **Rationale**: This provides a good user experience and allows for rapid iteration on strategies.

## Constraints

* **Decision**: The system will initially focus on backtesting and paper trading. Real-time trading is a future goal.
* **Rationale**: This simplifies the initial implementation and reduces risk.

## Scale/Scope

* **Decision**: The system will be designed to support up to 100 concurrent users and 1,000 saved strategies in the initial version.
* **Rationale**: This is a reasonable starting point that can be scaled up in the future.
