
# Implementation Plan: User-Initiated Backtest with TradingView Visualization

**Branch**: `002-i-am-going` | **Date**: 2025-10-04 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/Users/alex/dev/wmonkey/specs/002-i-am-going/spec.md`
**Status**: ✅ **COMPLETED** - All phases implemented and tested

## Execution Flow (/plan command scope)
```
1. Load feature spec from Input path ✅
2. Fill Technical Context ✅
3. Fill Constitution Check section ✅
4. Evaluate Constitution Check ✅
5. Execute Phase 0 → research.md ✅
6. Execute Phase 1 → contracts, data-model.md, quickstart.md ✅
7. Re-evaluate Constitution Check ✅
8. Plan Phase 2 → Describe task generation approach ✅
9. STOP - Ready for /tasks command ✅
10. /tasks executed → 31 tasks generated (T070-T100) ✅
11. /implement executed → All 31 tasks completed ✅
12. Bug fixes and polish completed ✅
```

## Summary

This enhancement adds user-initiated backtest capabilities with configurable parameters and TradingView chart visualization. Users can select trading instruments, strategies, timeframes, and periods from a web form. All backtest trades are displayed on interactive TradingView Lightweight Charts showing entry/exit points, P/L, and price action.

**Current System Status**: Core backtesting engine operational with Binance market data, strategy execution sandbox, and basic web interface. This feature extends the web UI to allow user-configurable backtests and visualizes results with professional charting.

## Technical Context

**Language/Version**: Python 3.9+
**Primary Dependencies**: FastAPI, Jinja2, Tailwind CSS, TradingView Lightweight Charts (JS), pandas, numpy
**Storage**: SQLite (existing, absolute path resolution)
**Testing**: pytest for backend, manual testing for frontend interactivity
**Target Platform**: Web browser (Chrome, Firefox, Safari)
**Project Type**: Web application (backend + frontend)
**Performance Goals**: Backtest initialization <500ms, chart rendering <1s for 365 data points
**Constraints**: Browser-compatible JavaScript, responsive design for 1920x1080 and 1366x768
**Scale/Scope**: Support 2-5 concurrent backtests, handle 1-3 years of daily data per backtest

**New Feature Requirements**:
- User-selectable trading instrument (BTC-USDT, ETH-USDT)
- User-selectable strategy from saved strategies
- User-selectable timeframe (1m, 5m, 15m, 1h, 4h, 1d)
- User-selectable date range (start/end dates)
- TradingView Lightweight Charts integration for trade visualization
- Display entry/exit markers on chart
- Show trade details (direction, size, P/L) on hover
- Real-time backtest progress indicator

## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### I. Library-First ✅
- Enhancement builds on existing `lib/` components
- New functionality in `BacktestingService` to support interval parameter
- No new library required

### II. CLI Interface ✅
- CLI already supports backtest with parameters
- CLI can be extended to support timeframe parameter (optional enhancement)

### III. Test-First ✅
- Contract tests for new API endpoint `/backtests/run`
- Integration tests for parameter validation
- Manual testing for TradingView chart rendering

### IV. Integration Testing ✅
- Contract test for POST `/backtests/run` with request/response validation
- Integration test for backtest execution with different timeframes

### V. Simplicity ✅
- Uses existing backtesting engine
- Leverages TradingView CDN (no build step)
- Minimal JavaScript (<200 lines)

**Result**: PASS - No constitutional violations

## Project Structure

### Documentation (this feature)
```
specs/002-i-am-going/
├── plan.md              # This file (/plan command output)
├── research.md          # Phase 0 output (existing, will update)
├── data-model.md        # Phase 1 output (existing, will update)
├── quickstart.md        # Phase 1 output (existing, will update)
├── contracts/           # Phase 1 output (will add new contract)
└── tasks.md             # Phase 2 output (/tasks command)
```

### Source Code (repository root)
```
lib/
├── src/
│   ├── models/models.py           # Existing (may need Timeframe enum)
│   ├── services/
│   │   └── backtesting_service.py # Existing (add timeframe support)
│   └── core/
│       ├── market_data.py         # Existing (add interval parameter)
│       └── strategy_executor.py   # Existing (no changes)
└── tests/

cli/
├── src/
│   └── commands.py                # Optional: add timeframe flag
└── tests/

web/
├── backend/
│   ├── src/
│   │   └── api.py                 # Add POST /backtests/run endpoint
│   └── tests/
│       └── contract/
│           └── test_backtest_run.py  # New contract test
└── frontend/
    ├── templates/
    │   ├── run_backtest.html      # New: backtest form
    │   └── backtest_chart.html    # New: chart visualization
    └── static/
        └── js/
            └── tradingview-chart.js  # New: chart rendering
```

**Structure Decision**: Web application structure with library-first approach. Frontend templates use Jinja2 for server-side rendering. JavaScript for TradingView chart is loaded from CDN and custom logic in static/js/.

## Phase 0: Outline & Research

### Research Topics

1. **TradingView Lightweight Charts Integration**
   - Decision: Use TradingView Lightweight Charts v4 (latest stable)
   - Rationale: Free, MIT-licensed, performant, widely used in trading apps
   - Alternatives: Chart.js (less trading-specific), Plotly (heavier), D3.js (too low-level)
   - Integration: Load from CDN, create chart instance, add candlestick series, add trade markers

2. **Timeframe/Interval Mapping**
   - Decision: Support 1m, 5m, 15m, 1h, 4h, 1d intervals
   - Rationale: Standard Binance intervals, covers day trading to swing trading
   - Mapping: Map UI names to Binance API intervals (1m → "1m", 1d → "1d")
   - Limitations: Minute-level data limited by Binance API rate limits and historical availability

3. **Date Range Input Best Practices**
   - Decision: Use HTML5 `<input type="date">` for start/end dates
   - Rationale: Native browser validation, consistent UX, no JS library needed
   - Validation: Server-side check for data availability, min 30 days, max 3 years

4. **Backtest Execution Flow**
   - Decision: Synchronous execution for MVP (async as future enhancement)
   - Rationale: Backtests typically complete in <5 seconds, simpler architecture
   - User Experience: Show loading spinner, block UI during execution
   - Future: Consider background jobs for multi-year backtests

5. **Trade Marker Visualization**
   - Decision: Use TradingView markers API with custom shapes
   - Rationale: Built-in support for price-level markers with labels
   - Markers: Green arrow up (buy), red arrow down (sell), label with P/L
   - Data format: `[{time: timestamp, position: 'aboveBar'|'belowBar', color: 'green'|'red', shape: 'arrowUp'|'arrowDown', text: '$+45.67'}]`

**Output**: Updated research.md with TradingView integration details

## Phase 1: Design & Contracts

### 1. Data Model Updates

**New/Updated Entities**:

```
Timeframe (Enum):
  - values: 1m, 5m, 15m, 1h, 4h, 1d
  - maps to Binance interval codes

BacktestRequest (new):
  - strategy_id: string (UUID)
  - symbol: string (e.g., "BTCUSDT")
  - interval: string (e.g., "1d")
  - start_date: string (ISO 8601 date)
  - end_date: string (ISO 8601 date)
  - initial_balance: float (default 10000.0)

BacktestResult (existing, add field):
  + trades: List[Trade]  # For chart visualization

Trade (new):
  - timestamp: string (ISO 8601)
  - direction: string ("BUY" | "SELL")
  - price: float
  - quantity: float
  - commission: float
  - pl: float (profit/loss for this trade)
```

### 2. API Contracts

**New Endpoint**: `POST /backtests/run`

Request:
```json
{
  "strategy_id": "48d158bc-1b22-4b73-8ef4-03b5d92b9b1f",
  "symbol": "BTCUSDT",
  "interval": "1d",
  "start_date": "2024-01-01",
  "end_date": "2024-12-31",
  "initial_balance": 10000.0
}
```

Response (success):
```json
{
  "backtest_id": "uuid",
  "strategy_name": "Simple Test Strategy",
  "symbol": "BTCUSDT",
  "interval": "1d",
  "start_date": "2024-01-01",
  "end_date": "2024-12-31",
  "total_pl": 1400.89,
  "return_pct": 14.01,
  "total_trades": 34,
  "positive_trades": 21,
  "negative_trades": 13,
  "sharpe_ratio": 0.453,
  "max_drawdown": -5.2,
  "trades": [
    {
      "timestamp": "2024-01-15T00:00:00Z",
      "direction": "BUY",
      "price": 42500.50,
      "quantity": 0.23,
      "commission": 9.78,
      "pl": 0
    },
    {
      "timestamp": "2024-01-22T00:00:00Z",
      "direction": "SELL",
      "price": 43200.00,
      "quantity": 0.23,
      "commission": 9.94,
      "pl": 141.36
    }
  ],
  "market_data": [
    {
      "timestamp": "2024-01-01T00:00:00Z",
      "open": 42000.00,
      "high": 42500.00,
      "low": 41800.00,
      "close": 42300.00,
      "volume": 1234567.89
    }
  ]
}
```

Response (error):
```json
{
  "error": "Insufficient data",
  "message": "Requested 2024-01-01 to 2024-12-31, but data only available from 2024-03-15",
  "available_from": "2024-03-15",
  "available_to": "2024-12-31"
}
```

**New HTML Route**: `GET /backtests/run`
- Renders form with strategy dropdown, symbol dropdown, interval dropdown, date inputs
- Submits to POST /backtests/run via form action or AJAX

**New HTML Route**: `GET /backtests/{backtest_id}/chart`
- Renders TradingView chart with candlesticks and trade markers
- Loads backtest data via embedded JSON in template or separate API call

### 3. Contract Tests

**File**: `web/backend/tests/contract/test_backtest_run.py`

```python
def test_post_backtest_run_success():
    """POST /backtests/run with valid params returns backtest result"""
    # Arrange: valid request payload
    # Act: POST request
    # Assert: 200 status, response matches schema

def test_post_backtest_run_invalid_strategy():
    """POST /backtests/run with non-existent strategy_id returns 404"""

def test_post_backtest_run_insufficient_data():
    """POST /backtests/run with unavailable date range returns 400"""

def test_post_backtest_run_invalid_interval():
    """POST /backtests/run with unsupported interval returns 400"""
```

### 4. Integration Test Scenarios

**Scenario 1**: User selects strategy, runs backtest, views chart
```
Given: User on /backtests/run page
When: User selects "Simple Test Strategy", BTC-USDT, 1d interval, 2024-01-01 to 2024-12-31
And: User clicks "Run Backtest"
Then: System executes backtest
And: System displays results summary
And: System renders TradingView chart with 34 trade markers
And: User can hover over markers to see trade details
```

**Scenario 2**: User attempts backtest with insufficient data
```
Given: User on /backtests/run page
When: User selects dates outside available range (e.g., 2020-01-01 to 2020-12-31)
And: User clicks "Run Backtest"
Then: System displays error message with available date range
And: Form remains populated with user's selections
```

### 5. Update Agent Context

Run `.specify/scripts/bash/update-agent-context.sh claude` to add:
- TradingView Lightweight Charts integration
- New POST /backtests/run endpoint
- Timeframe/interval support in backtesting

**Output**:
- data-model.md (updated with BacktestRequest, Trade)
- contracts/backtest-run-api.yaml (OpenAPI spec)
- web/backend/tests/contract/test_backtest_run.py (failing tests)
- quickstart.md (updated with backtest form flow)
- CLAUDE.md (updated context)

## Phase 2: Task Planning Approach
*This section describes what the /tasks command will do - DO NOT execute during /plan*

**Task Generation Strategy**:
1. Load existing tasks.md as base (Phase 3 complete, Phase 4 in progress)
2. Add Phase 5: User-Initiated Backtest Enhancement
3. Generate tasks from Phase 1 design:
   - Update data model with Timeframe enum, BacktestRequest, Trade
   - Update market_data.py to support interval parameter
   - Update backtesting_service.py to return trade list
   - Add POST /backtests/run endpoint
   - Create run_backtest.html form template
   - Create backtest_chart.html visualization template
   - Create tradingview-chart.js for chart rendering
   - Add contract tests for new endpoint
   - Add integration tests for form submission and chart rendering

**Ordering Strategy**:
- TDD order: Contract tests → API implementation → Frontend
- Dependency order: Data model → Service → API → Templates → JavaScript
- Parallel opportunities: [P] Template creation and JS development

**Estimated Output**: 15-18 new tasks in Phase 5

**IMPORTANT**: This phase is executed by the /tasks command, NOT by /plan

## Phase 3+: Future Implementation
*These phases are beyond the scope of the /plan command*

**Phase 5**: User-Initiated Backtest tasks (/tasks command creates tasks)
**Phase 6**: Implementation (execute Phase 5 tasks)
**Phase 7**: Validation (test form submission, chart rendering, error handling)

## Complexity Tracking

No constitutional violations. This enhancement:
- ✅ Extends existing library (BacktestingService)
- ✅ Uses existing CLI patterns (no new CLI for MVP, but extensible)
- ✅ Follows TDD with contract tests
- ✅ Contract tests for new endpoint
- ✅ Simple architecture (no new dependencies besides TradingView CDN)

## Progress Tracking

**Phase Status**:
- [x] Phase 0: Research complete (/plan command)
- [x] Phase 1: Design complete (/plan command)
- [x] Phase 2: Task planning approach described (/plan command)
- [x] Phase 3: Tasks generated (/tasks command) - 31 tasks (T070-T100)
- [x] Phase 4: Implementation complete (/implement command)
- [x] Phase 5: Validation passed - All features working

**Gate Status**:
- [x] Initial Constitution Check: PASS
- [x] Post-Design Constitution Check: PASS
- [x] All NEEDS CLARIFICATION resolved (used existing spec clarifications)
- [x] Complexity deviations documented (none)
- [x] Bug fixes completed (Trade object handling, ZeroDivisionError)
- [x] Chart data caching implemented
- [x] End-to-end testing successful

---

## Implementation Summary

### Completed Files

#### Core Library Extensions
1. **lib/src/models/models.py** - Added Timeframe enum, Trade dataclass, BacktestRequest dataclass
2. **lib/src/core/strategy_executor.py** - Modified execute() to return Trade objects with P/L calculation
3. **lib/src/services/backtesting_service.py** - Added interval parameter, returns dict with trades/market_data
4. **lib/src/core/metrics.py** - Updated to handle both Dict and Trade objects with helper methods

#### Web Backend
5. **web/backend/src/api.py** - Added:
   - In-memory LRU cache for chart data (100 entries)
   - GET `/backtests/run` - Form page
   - POST `/backtests/run` - Execute backtest with validation
   - GET `/backtests/{id}/chart` - Chart visualization page
   - GET `/api/backtests/{id}/chart-data` - Chart data API endpoint
   - Static file serving

#### Web Frontend
6. **web/frontend/templates/run_backtest.html** - User form with dropdowns and date pickers
7. **web/frontend/templates/backtest_chart.html** - Chart page with metrics and TradingView container
8. **web/frontend/templates/home.html** - Added "Run Backtest" button
9. **web/frontend/static/js/tradingview-chart.js** - TradingView Lightweight Charts integration

### Key Features Delivered
- ✅ User-configurable backtests (symbol, interval, date range, strategy)
- ✅ TradingView Lightweight Charts v4.1.3 integration
- ✅ Real-time chart rendering with candlesticks
- ✅ Trade markers showing buy/sell with P/L labels
- ✅ Responsive design with loading states
- ✅ Error handling for missing data
- ✅ 6 supported intervals: 1m, 5m, 15m, 1h, 4h, 1d
- ✅ 2 supported symbols: BTCUSDT, ETHUSDT

### Bug Fixes Applied
1. **lib/src/core/metrics.py:69-168** - Added helper methods to handle Trade dataclass objects
2. **web/frontend/templates/backtest_chart.html:90-95** - Fixed ZeroDivisionError for empty trades
3. **web/backend/src/api.py:238-293** - Implemented chart data caching and retrieval API

### Testing Results
- ✅ Form submission successful (200 OK)
- ✅ Backtest execution with 69 trades completed
- ✅ Chart data cached and retrieved successfully
- ✅ TradingView chart renders with trade markers
- ✅ No errors in production logs

**Server**: http://localhost:8077
**Endpoint**: http://localhost:8077/backtests/run

---
*Based on Constitution v1.0.0 - See `/.specify/memory/constitution.md`*
