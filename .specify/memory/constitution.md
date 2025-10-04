# Trading Signal System Constitution

## Core Principles

### I. Library-First
Every feature starts as a standalone library. Libraries must be self-contained, independently testable, and documented. The trading signal system will have a core library consumed by CLI and web interfaces.

### II. CLI Interface
Every library exposes functionality via CLI. Text in/out protocol: stdin/args → stdout, errors → stderr. Support JSON + human-readable formats.

### III. Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement. Red-Green-Refactor cycle strictly enforced.

### IV. Integration Testing
Contract tests required for: New library contracts, Contract changes, Inter-service communication, Shared schemas.

### V. Simplicity
Start simple, YAGNI principles. Avoid premature optimization. Justify complexity.

## Governance

Constitution supersedes all other practices. All PRs and reviews must verify compliance. Complexity must be justified in writing.

## Implementation Status

### Core Library (lib/)
- ✅ Database abstraction with SQLite (absolute path resolution)
- ✅ Strategy management and execution sandbox
- ✅ Real market data integration (Binance API)
- ✅ Backtesting engine with performance metrics
- ✅ Parameter tuning service with grid search
- ✅ Comprehensive metrics calculation (Sharpe ratio, drawdown, win rate)
- ✅ Trade dataclass with P/L calculation
- ✅ Timeframe enum (1m, 5m, 15m, 1h, 4h, 1d)
- ✅ Multi-interval support in market data and backtesting
- ✅ Metrics calculator supports both dict and Trade objects

### CLI Interface (cli/)
- ✅ Strategy creation and management
- ✅ Backtest execution
- ✅ Parameter tuning
- ✅ JSON and human-readable output formats

### Web Interface (web/)
- ✅ FastAPI backend with HTML and API routes
- ✅ Jinja2 templates with Tailwind CSS styling
- ✅ Strategy listing and creation
- ✅ Backtest results display (list and detail views)
- ✅ Null-safe rendering for incomplete data
- ✅ Server running on port 8077
- ✅ User-initiated backtest form with parameter selection
- ✅ TradingView Lightweight Charts integration (v4.1.3)
- ✅ Real-time chart visualization with trade markers
- ✅ In-memory LRU cache for chart data (100 entries)
- ✅ API endpoint for chart data retrieval
- ✅ Static file serving for JavaScript modules

### Current Metrics
- **Strategies**: 14 created
- **Backtests**: 11+ executed (including user-initiated backtests)
- **Successful Backtests**: Multiple profitable strategies
- **Market Support**: BTC-USDT, ETH-USDT
- **Intervals Supported**: 1m, 5m, 15m, 1h, 4h, 1d
- **Chart Features**: Candlestick charts, trade markers with P/L, responsive design

**Version**: 1.0.0 | **Ratified**: 2025-10-04 | **Last Amended**: 2025-10-04
