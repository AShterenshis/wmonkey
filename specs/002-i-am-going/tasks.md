# Tasks: Trading Signal System

**Input**: Design documents from `/specs/002-i-am-going/`
**Prerequisites**: plan.md (required), research.md, data-model.md, contracts/

## Phase 3.1: Library Setup
- [x] T001 Create project structure for the core library in `lib/`.
- [x] T002 Initialize Python project in `lib/`.
- [x] T003 [P] Configure linting and formatting for the library.
- [x] T004 Set up PostgreSQL database connection in `lib/src/core/database.py`.

## Phase 3.2: Library Tests First (TDD)
- [x] T005 [P] Test for creating a strategy in `lib/tests/test_strategy_service.py`.
- [x] T006 [P] Test for backtesting a strategy in `lib/tests/test_backtesting_service.py`.
- [x] T007 [P] Test for paper trading a strategy in `lib/tests/test_paper_trading_service.py`.

## Phase 3.3: Library Core Implementation
- [x] T008 [P] Implement data models in `lib/src/models/`.
- [x] T009 Implement StrategyService in `lib/src/services/strategy_service.py`.
- [x] T010 Implement BacktestingService in `lib/src/services/backtesting_service.py`.
- [x] T011 Implement PaperTradingService in `lib/src/services/paper_trading_service.py`.
- [x] T012 Implement core trading logic in `lib/src/core/`.

## Phase 3.4: CLI Setup
- [x] T013 Create project structure for the CLI in `cli/`.
- [x] T014 Initialize Python project in `cli/`.
- [x] T015 [P] Configure linting and formatting for the CLI.

## Phase 3.5: CLI Tests First (TDD)
- [x] T016 [P] Test for `strategies create` command in `cli/tests/test_commands.py`.
- [x] T017 [P] Test for `backtest` command in `cli/tests/test_commands.py`.
- [x] T018 [P] Test for `papertrade` command in `cli/tests/test_commands.py`.

## Phase 3.6: CLI Implementation
- [x] T019 Implement `strategies create` command in `cli/src/commands.py`.
- [x] T020 Implement `backtest` command in `cli/src/commands.py`.
- [x] T021 Implement `papertrade` command in `cli/src/commands.py`.

## Phase 3.7: Web Setup
- [x] T022 Create project structure for the web interface in `web/`.
- [x] T023 Initialize FastAPI project in `web/backend/`.
- [x] T024 Set up HTMX and Tailwind CSS in `web/frontend/`.
- [x] T025 [P] Configure linting and formatting for the web backend.
- [x] T026 [P] Configure linting and formatting for the web frontend.

## Phase 3.8: Web Tests First (TDD)
- [x] T027 [P] Contract test for GET /strategies in `web/backend/tests/contract/test_strategies.py`.
- [x] T028 [P] Contract test for POST /strategies in `web/backend/tests/contract/test_strategies.py`.
- [x] T029 [P] Contract test for GET /strategies/{strategy_id} in `web/backend/tests/contract/test_strategies.py`.
- [x] T030 [P] Contract test for POST /backtests in `web/backend/tests/contract/test_backtests.py`.
- [x] T031 [P] Contract test for GET /backtests/{backtest_id} in `web/backend/tests/contract/test_backtests.py`.

## Phase 3.9: Web Implementation
- [x] T032 Implement API endpoints in `web/backend/src/api.py`.
- [x] T033 [P] Implement frontend for listing strategies in `web/frontend/templates/strategies.html`.
- [x] T034 [P] Implement frontend for creating a strategy in `web/frontend/templates/create_strategy.html`.
- [x] T035 [P] Implement frontend for viewing backtest results in `web/frontend/templates/backtest_results.html`.

## Phase 3.10: Integration
- [x] T036 Integrate CLI with the core library.
- [x] T037 Integrate web backend with the core library.
- [x] T038 Integrate Binance API for market data in `lib/src/core/market_data.py`.
- [x] T038a [P] Add ETH-USDT market support to market data integration.
- [x] T039 Integrate TradingView Lightweight Charts in the frontend.

## Phase 3.10.5: Parameter Tuning
- [x] T039a [P] Test for parameter grid search in `lib/tests/test_tuning_service.py`.
- [x] T039b Implement TuningService with grid search in `lib/src/services/tuning_service.py`.
- [x] T039c [P] Test for `tune` command in `cli/tests/test_commands.py`.
- [x] T039d Implement `tune` command in `cli/src/commands.py`.
- [x] T039e [P] Contract test for POST /tune in `web/backend/tests/contract/test_api.py`.
- [x] T039f Implement /tune endpoint in `web/backend/src/api.py`.
- [x] T039g [P] Implement frontend for parameter tuning in `web/frontend/templates/tune_strategy.html`.

## Phase 3.11: Polish
- [x] T040 [P] Add unit tests for services in `lib/tests/`.
- [x] T041 Add performance tests for backtesting.
- [x] T042 Update API and CLI documentation.

## Phase 4: Production Readiness & Bug Fixes

### Phase 4.1: Web Interface Enhancements
- [x] T043 Create home navigation page in `web/frontend/templates/home.html`.
- [x] T044 Create backtest list view in `web/frontend/templates/backtest_list.html`.
- [x] T045 Create detailed backtest view in `web/frontend/templates/backtest_detail.html`.
- [x] T046 Add HTML routes to FastAPI in `web/backend/src/api.py`.

### Phase 4.2: Database & Path Resolution
- [x] T047 Fix database path resolution to use absolute paths in `lib/src/core/database.py`.
- [x] T048 Update database schema to include `positive_trades` and `negative_trades` fields.
- [x] T049 Migrate existing backtest records to new schema.

### Phase 4.3: Market Data Integration
- [x] T050 Implement real Binance API integration in `lib/src/core/market_data.py`.
- [x] T051 Add pagination and rate limiting for historical data fetches.
- [x] T052 Add support for ETH-USDT market data.

### Phase 4.4: Strategy Execution Engine
- [x] T053 Create strategy execution sandbox in `lib/src/core/strategy_executor.py`.
- [x] T054 Implement TradingContext with order() and ma() functions.
- [x] T055 Add portfolio tracking and equity curve calculation.
- [x] T056 Implement commission calculation (0.1% per trade).

### Phase 4.5: Performance Metrics
- [x] T057 Create metrics calculation module in `lib/src/core/metrics.py`.
- [x] T058 Implement Sharpe ratio calculation (annualized).
- [x] T059 Implement maximum drawdown calculation.
- [x] T060 Implement win/loss ratio and trade statistics.

### Phase 4.6: Web Interface Bug Fixes
- [x] T061 Fix FastAPI route ordering (HTML routes before API routes).
- [x] T062 Rename conflicting route from `/backtests/{backtest_id}` to `/api/backtests/{backtest_id}`.
- [x] T063 Add null safety checks in `backtest_list.html` for total_pl field.
- [x] T064 Add null safety checks in `backtest_list.html` for sharpe_ratio field.
- [x] T065 Add null safety checks in `backtest_list.html` for trade count fields.

### Phase 4.7: Validation & Testing
- [x] T066 Execute full backtest with real market data (BTC-USDT 2024).
- [x] T067 Verify web interface displays backtest results correctly.
- [x] T068 Test null handling for incomplete backtest records.
- [x] T069 Verify server stability and error handling.

## Task Summary

**Total Tasks**: 69 (all completed ✅)
- Phase 3.1-3.11: 42 tasks (initial implementation)
- Phase 4: 27 tasks (production readiness and bug fixes)

**Key Milestones**:
1. ✅ Core library with TDD approach
2. ✅ CLI interface with JSON output
3. ✅ Web interface with FastAPI + Jinja2
4. ✅ Real market data integration (Binance API)
5. ✅ Complete backtesting engine with metrics
6. ✅ Parameter tuning with grid search
7. ✅ Production web interface with bug fixes

## Dependencies
- Library setup before library tests and implementation.
- Library tests before library implementation.
- CLI setup before CLI tests and implementation.
- CLI tests before CLI implementation.
- Web setup before web tests and implementation.
- Web tests before web implementation.
- Core library implementation before CLI and web integration.
- Parameter tuning service (T039b) before tuning CLI/API implementation.
- Market data integration (T050) before real backtesting (T066).
- Route ordering fixes (T061-T062) before null safety (T063-T065).

## Current System State

**Database**: `/Users/alex/dev/wmonkey/trading.db`
- 14 strategies created
- 8 backtests executed
- 1 profitable backtest: +14.01% (34 trades, 61.8% win rate, 0.453 Sharpe)

**Web Server**: Running on http://localhost:8077
- Home page: Navigation dashboard
- Strategies page: List all strategies
- Backtests page: List all backtests with null-safe rendering
- Detail pages: Full metrics for each backtest

**Market Data**: Real-time Binance integration
- Supported symbols: BTC-USDT, ETH-USDT
- Historical data: Daily intervals with pagination
- Rate limiting: Implemented for API stability

**Next Steps** (if needed):
- [ ] Add more strategy templates
- [ ] Implement real-time paper trading
- [ ] Add more market symbols
- [ ] Create strategy performance comparison views
- [ ] Add export functionality for backtest results

## Parallel Example
```
# Launch library tests together:
Task: "Test for creating a strategy in lib/tests/test_strategy_service.py"
Task: "Test for backtesting a strategy in lib/tests/test_backtesting_service.py"
Task: "Test for paper trading a strategy in lib/tests/test_paper_trading_service.py"

# Launch web contract tests together:
Task: "Contract test for GET /strategies in web/backend/tests/contract/test_strategies.py"
Task: "Contract test for POST /strategies in web/backend/tests/contract/test_strategies.py"
```