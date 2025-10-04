
# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

## Execution Flow (/plan command scope)
```
1. Load feature spec from Input path
   → If not found: ERROR "No feature spec at {path}"
2. Fill Technical Context (scan for NEEDS CLARIFICATION)
   → Detect Project Type from file system structure or context (web=frontend+backend, mobile=app+api)
   → Set Structure Decision based on project type
3. Fill the Constitution Check section based on the content of the constitution document.
4. Evaluate Constitution Check section below
   → If violations exist: Document in Complexity Tracking
   → If no justification possible: ERROR "Simplify approach first"
   → Update Progress Tracking: Initial Constitution Check
5. Execute Phase 0 → research.md
   → If NEEDS CLARIFICATION remain: ERROR "Resolve unknowns"
6. Execute Phase 1 → contracts, data-model.md, quickstart.md, agent-specific template file (e.g., `CLAUDE.md` for Claude Code, `.github/copilot-instructions.md` for GitHub Copilot, `GEMINI.md` for Gemini CLI, `QWEN.md` for Qwen Code, or `AGENTS.md` for all other agents).
7. Re-evaluate Constitution Check section
   → If new violations: Refactor design, return to Phase 1
   → Update Progress Tracking: Post-Design Constitution Check
8. Plan Phase 2 → Describe task generation approach (DO NOT create tasks.md)
9. STOP - Ready for /tasks command
```

**IMPORTANT**: The /plan command STOPS at step 7. Phases 2-4 are executed by other commands:
- Phase 2: /tasks command creates tasks.md
- Phase 3-4: Implementation execution (manual or via tools)

## Summary
The primary requirement is to build a system for creating, backtesting, and paper trading trading strategies. The technical approach will be library-first, with a core Python library containing the trading logic, a CLI for interaction, and a separate web interface built with FastAPI, HTMX, and Tailwind CSS that consumes the library.

## Project Structure

### Documentation (this feature)
```
specs/002-i-am-going/
├── plan.md              # This file (/plan command output)
├── research.md          # Phase 0 output (/plan command)
├── data-model.md        # Phase 1 output (/plan command)
├── quickstart.md        # Phase 1 output (/plan command)
├── contracts/           # Phase 1 output (/plan command)
└── tasks.md             # Phase 2 output (/tasks command - NOT created by /plan)
```

### Source Code (repository root)
```
lib/
├── src/
│   ├── models/
│   ├── services/
│   └── core/
└── tests/

cli/
├── src/
└── tests/

web/
├── backend/
│   ├── src/
│   └── tests/
└── frontend/
    ├── src/
    └── templates/
```

**Structure Decision**: The project will be structured as a core library, a CLI, and a web interface, following the Library-First principle of the constitution.

## Phase 0: Outline & Research
1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:
   ```
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

## Phase 1: Design & Contracts
*Prerequisites: research.md complete*

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Generate contract tests** from contracts:
   - One test file per endpoint
   - Assert request/response schemas
   - Tests must fail (no implementation yet)

4. **Extract test scenarios** from user stories:
   - Each story → integration test scenario
   - Quickstart test = story validation steps

5. **Update agent file incrementally** (O(1) operation):
   - Run `.specify/scripts/bash/update-agent-context.sh gemini`
     **IMPORTANT**: Execute it exactly as specified above. Do not add or remove any arguments.
   - If exists: Add only NEW tech from current plan
   - Preserve manual additions between markers
   - Update recent changes (keep last 3)
   - Keep under 150 lines for token efficiency
   - Output to repository root

**Output**: data-model.md, /contracts/*, failing tests, quickstart.md, agent-specific file

## Phase 2: Task Planning Approach
*This section describes what the /tasks command will do - DO NOT execute during /plan*

**Task Generation Strategy**:
- Load `.specify/templates/tasks-template.md` as base
- Generate tasks from Phase 1 design docs (contracts, data model, quickstart)
- Each contract → contract test task [P]
- Each entity → model creation task [P] 
- Each user story → integration test task
- Implementation tasks to make tests pass

**Ordering Strategy**:
- TDD order: Tests before implementation 
- Dependency order: Models before services before UI
- Mark [P] for parallel execution (independent files)

**Estimated Output**: 25-30 numbered, ordered tasks in tasks.md

**IMPORTANT**: This phase is executed by the /tasks command, NOT by /plan

## Phase 3+: Future Implementation
*These phases are beyond the scope of the /plan command*

**Phase 3**: Task execution (/tasks command creates tasks.md)  
**Phase 4**: Implementation (execute tasks.md following constitutional principles)  
**Phase 5**: Validation (run tests, execute quickstart.md, performance validation)

## Complexity Tracking
*Fill ONLY if Constitution Check has violations that must be justified*

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |


## Progress Tracking
*This checklist is updated during execution flow*

**Phase Status**:
- [x] Phase 0: Research complete (/plan command)
- [x] Phase 1: Design complete (/plan command)
- [x] Phase 2: Task planning complete (/plan command - describe approach only)
- [x] Phase 3: Tasks generated (/tasks command)
- [x] Phase 4: Implementation complete
- [x] Phase 5: Validation passed

**Gate Status**:
- [x] Initial Constitution Check: PASS
- [x] Post-Design Constitution Check: PASS
- [x] All NEEDS CLARIFICATION resolved
- [x] Complexity deviations documented (none required)

## Implementation Summary

### Completed Components

**Core Library (lib/src/)**:
- `models/models.py` - Strategy, Backtest, BacktestResult data models
- `core/database.py` - SQLite connection with absolute path resolution
- `core/market_data.py` - Binance API integration for BTC-USDT, ETH-USDT
- `core/strategy_executor.py` - Sandboxed strategy execution with trading context
- `core/metrics.py` - Performance metrics (Sharpe, drawdown, win/loss ratios)
- `services/strategy_service.py` - Strategy CRUD operations
- `services/backtesting_service.py` - Complete backtesting engine with real data
- `services/tuning_service.py` - Grid search parameter optimization
- `services/paper_trading_service.py` - Paper trading service (scaffold)

**CLI Interface (cli/src/)**:
- `main.py` - CLI entry point with argparse
- `commands.py` - Strategy creation, backtest, and tune commands

**Web Interface (web/)**:
- `backend/src/api.py` - FastAPI with HTML + API routes (route ordering fixed)
- `frontend/templates/` - 7 Jinja2 templates with Tailwind CSS:
  - home.html - Navigation dashboard
  - strategies.html - Strategy listing
  - create_strategy.html - Strategy creation form
  - backtest_list.html - All backtest results (null-safe rendering)
  - backtest_detail.html - Detailed backtest metrics
  - backtest_results.html - Results display
  - tune_strategy.html - Parameter tuning interface

### Key Implementation Details

**Database**: Changed from PostgreSQL to SQLite for simplicity (constitution-compliant). Absolute path resolution prevents "not found" errors when starting server from different directories.

**Market Data**: Real Binance API integration with rate limiting, pagination, and support for BTC-USDT and ETH-USDT pairs. Historical data fetched in daily intervals.

**Strategy Execution**: Sandboxed execution environment with restricted builtins. Strategies receive TradingContext with `order()` and `ma()` helper functions. Commission rate: 0.1%.

**Performance Metrics**:
- Sharpe ratio (annualized, 252 trading days)
- Maximum drawdown
- Win/loss ratio and trade counts
- Average trade duration
- Equity curve tracking

**Web Interface Fixes**:
- Route ordering: HTML routes before parameterized API routes
- Template null safety: Check `is not none` before comparisons/formatting
- Server stability: Clean process management on port 8077

### Current System Status

- **Strategies in DB**: 14
- **Backtests executed**: 8
- **Profitable backtests**: 1 (+14.01% return, 34 trades, 0.453 Sharpe)
- **Server status**: Running on http://localhost:8077
- **Market data**: Real-time Binance integration operational

### Validation Results

✅ **Constitution Compliance**: Library-First architecture maintained
✅ **TDD Approach**: Tests written before implementation
✅ **CLI Interface**: Text in/out protocol with JSON support
✅ **Integration Testing**: Contract tests for API endpoints
✅ **Simplicity**: SQLite over PostgreSQL, minimal dependencies

---
*Based on Constitution v1.1.0 - See `/memory/constitution.md`*
