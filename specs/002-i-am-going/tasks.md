# Tasks: Trading Signal System

**Input**: Design documents from `/specs/002-i-am-going/`
**Prerequisites**: plan.md (required), research.md, data-model.md, contracts/

## Phase 3.1: Library Setup
- [x] T001 Create project structure for the core library in `lib/`.
- [x] T002 Initialize Python project in `lib/`.
- [x] T003 [P] Configure linting and formatting for the library.
- [x] T004 Set up SQLite database in `lib/src/core/database.py`.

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
- [x] T039 Integrate TradingView Lightweight Charts in the frontend.

## Phase 3.11: Polish
- [x] T040 [P] Add unit tests for services in `lib/tests/`.
- [x] T041 Add performance tests for backtesting.
- [x] T042 Update API and CLI documentation.

## Dependencies
- Library setup before library tests and implementation.
- Library tests before library implementation.
- CLI setup before CLI tests and implementation.
- CLI tests before CLI implementation.
- Web setup before web tests and implementation.
- Web tests before web implementation.
- Core library implementation before CLI and web integration.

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