# Backlog

This document tracks specific features, improvements, and bug fixes for the Wealthfolio MCP Server.

---

## Critical Priority

### Features

- [x] **Write Operations - COMPLETED** ✅
  - `create_activity` tool - Create transactions (BUY, SELL, DIVIDEND, etc.)
  - `create_asset` tool - Add new securities to database
  - `execute_write_query` tool - Execute validated INSERT/UPDATE/DELETE
  - Comprehensive validation and safety checks
  - Tests for all write operations

- [ ] **[DATA-001] Add `generate_opening_positions` tool**
  - **Tags**: `data-import`, `write-ops`, `history-reconstruction`
  - **Dependencies**: `create_activity` tool (✅ completed)
  - Create synthetic "opening balance" transactions from current holdings
  - Avoid need to manually enter thousands of historical transactions
  - Use current positions as starting point
  - Generate activities with "opening balance" type or BUY
  - Set acquisition date to portfolio start date
  - Use current average cost or allow manual cost basis input
  - Support bulk generation for all holdings at once
  - **Note**: Foundation complete with `create_activity` tool

- [ ] **[DATA-002] Add `import_portfolio_snapshot` tool**
  - **Tags**: `data-import`, `write-ops`, `history-reconstruction`
  - **Dependencies**: `create_activity` tool (✅), `create_asset` tool (✅)
  - Import current portfolio state from CSV/Excel
  - Fields: symbol, quantity, average_cost, currency, account
  - Auto-create assets if they don't exist (using `create_asset`)
  - Generate opening position activities (using `create_activity`)
  - Validate data before import
  - Provide import preview/dry-run mode
  - **Note**: Building blocks available, need CSV parsing wrapper

- [ ] **[DATA-003] Add `reconcile_positions` tool**
  - **Tags**: `analytics`, `data-import`, `write-ops`
  - **Dependencies**: `create_activity` tool (✅), holdings snapshot data
  - Compare actual broker positions vs. Wealthfolio data
  - Identify discrepancies (missing positions, wrong quantities)
  - Suggest corrective transactions
  - Generate reconciliation report
  - Create adjustment activities to fix mismatches (using `create_activity`)

- [x] **[DATA-004] Add `fetch_and_update_quotes` tool** - COMPLETED ✅
  - **Tags**: `data-import`, `write-ops`, `automation`, `quotes`
  - **Dependencies**: Financial API service (Yahoo Finance, Alpha Vantage, etc.), `execute_write_query` tool (✅)
  - Automatically download latest quote data for portfolio assets
  - Update `quotes` table with new prices (open, close, high, low)
  - Support batch updates for multiple symbols
  - Handle missing/delisted symbols gracefully
  - Configurable data source (Yahoo Finance via yfinance library)
  - Date range support for historical backfill
  - **Benefits**: Saves time and tokens by automating quote updates instead of manual queries
  - **Implementation**: Added to mcp_server.py with full error handling and batch processing
  - **Testing**: Created tests/test_quote_fetching.py with comprehensive test suite

---

## High Priority

### Features

- [ ] **[ANAL-001] Add `get_portfolio_performance` tool**
  - **Tags**: `analytics`, `performance`, `read-ops`
  - **Dependencies**: `daily_account_valuation` table data
  - Calculate total return (absolute and percentage)
  - Time-weighted return calculation
  - Compare against benchmark indices
  - Support custom date ranges

- [ ] **[ANAL-002] Add `get_holdings_detail` tool**
  - **Tags**: `analytics`, `holdings`, `read-ops`
  - **Dependencies**: `holdings_snapshots` table, `quotes` table
  - List all current positions with quantities
  - Show cost basis and current value per holding
  - Calculate unrealized gain/loss per position
  - Include latest quote prices and dates

- [ ] **[ANAL-003] Add `get_asset_allocation` tool**
  - **Tags**: `analytics`, `allocation`, `read-ops`
  - **Dependencies**: `holdings_snapshots` table, `assets` table
  - Breakdown by asset_type, asset_class, asset_sub_class
  - Sector and geographic allocation
  - Currency exposure analysis
  - Visualizable data format (percentages)

- [ ] **[ANAL-004] Add `get_transaction_history` tool**
  - **Tags**: `analytics`, `transactions`, `read-ops`
  - **Dependencies**: `activities` table
  - Query activities with filters (date range, account, asset)
  - Group by activity_type (buy, sell, dividend, etc.)
  - Calculate transaction costs and fees
  - Support pagination for large result sets

### Testing & Quality

- [ ] **[TEST-001] Add pytest test suite**
  - **Tags**: `testing`, `quality`, `dev-tooling`
  - **Dependencies**: None
  - Unit tests for each tool
  - Integration tests with mock database
  - Test error handling paths
  - Test edge cases (empty portfolio, missing data)

- [ ] **[DEV-001] Add proper logging infrastructure**
  - **Tags**: `logging`, `dev-tooling`, `observability`
  - **Dependencies**: None
  - Structured logging with levels
  - Log database queries for debugging
  - Performance timing logs
  - Error tracking and reporting

- [ ] **[UX-001] Improve error messages**
  - **Tags**: `ux`, `quality`, `error-handling`
  - **Dependencies**: None
  - User-friendly error descriptions
  - Suggestions for common issues
  - Validation of inputs before queries

### Documentation

- [ ] **[DOCS-001] Add comprehensive API documentation**
  - **Tags**: `documentation`, `api-docs`
  - **Dependencies**: All tools should be finalized first
  - Document each tool's parameters and return format
  - Include example queries and responses
  - Add troubleshooting guide

- [ ] **[DOCS-002] Create usage examples**
  - **Tags**: `documentation`, `examples`, `ux`
  - **Dependencies**: Core tools implemented
  - Common use cases with Claude prompts
  - Sample conversations
  - Best practices for portfolio analysis

---

## Medium Priority

### Features

- [ ] **[CORE-001] Add `get_account_summary` tool**
  - **Tags**: `analytics`, `accounts`, `read-ops`, `core`
  - **Dependencies**: `accounts` table, `daily_account_valuation` table
  - Summary per account
  - Account-level performance
  - Compare accounts side-by-side

- [ ] **[ANAL-005] Add `get_recent_changes` tool**
  - **Tags**: `analytics`, `monitoring`, `read-ops`
  - **Dependencies**: `activities` table, `holdings_snapshots` table
  - Detect significant portfolio changes
  - Alert on large position movements
  - Track new positions and closures

- [ ] **[ANAL-006] Add `get_dividend_history` tool**
  - **Tags**: `analytics`, `income`, `read-ops`
  - **Dependencies**: `activities` table (DIVIDEND type)
  - List dividend payments
  - Calculate dividend yield
  - Project future dividend income

- [ ] **[ANAL-007] Add `get_cost_basis_report` tool**
  - **Tags**: `analytics`, `tax`, `read-ops`
  - **Dependencies**: `activities` table, lot tracking logic
  - Detailed cost basis by lot
  - Tax lot information
  - Average cost vs. FIFO methods

### Improvements

- [ ] **[PERF-001] Optimize SQL queries**
  - **Tags**: `performance`, `database`, `optimization`
  - **Dependencies**: Baseline query performance metrics
  - Add indexes recommendations
  - Reduce subquery complexity
  - Cache frequently accessed data

- [x] **[CONF-001] Add query result limits configuration** - COMPLETED ✅
  - **Tags**: `ux`, `configuration`, `performance`
  - **Dependencies**: None
  - ~~Make 20-row limit configurable~~ Implemented dynamic limits
  - ~~Add pagination support~~ Implemented warning when truncated
  - ~~Warn when results are truncated~~ Shows truncation count in output
  - **Implementation**: 5000 rows for quotes table, 200 rows for other tables
  - Automatically detects query type and applies appropriate limit

- [ ] **[FEAT-001] Support for multiple currencies**
  - **Tags**: `feature`, `internationalization`, `analytics`
  - **Dependencies**: FX rate data source
  - Convert all values to base currency
  - Show multi-currency breakdown
  - Handle FX rates properly

- [ ] **[UX-002] Add data freshness checks**
  - **Tags**: `ux`, `quality`, `monitoring`
  - **Dependencies**: `quotes` table timestamp analysis
  - Warn if quote data is stale
  - Show last update timestamp
  - Indicate when calculations may be outdated

### Developer Experience

- [ ] **[DEV-002] Add development mode**
  - **Tags**: `dev-tooling`, `testing`, `configuration`
  - **Dependencies**: None
  - Use sample/test database
  - Mock data for testing
  - Development logging verbosity

- [ ] **[DEV-003] Create setup script**
  - **Tags**: `dev-tooling`, `automation`, `ux`
  - **Dependencies**: None
  - Automated dependency installation
  - Database path detection
  - Configuration validation

- [ ] **[DEV-004] Add pre-commit hooks**
  - **Tags**: `dev-tooling`, `quality`, `automation`
  - **Dependencies**: None
  - Code formatting (black, isort)
  - Linting (ruff, pylint)
  - Type checking (mypy)

---

## Low Priority

### Features

- [ ] **[ANAL-008] Add `get_benchmark_comparison` tool**
  - **Tags**: `analytics`, `performance`, `benchmarking`
  - **Dependencies**: Benchmark data source, `get_portfolio_performance` tool
  - Compare portfolio return vs. S&P 500, etc.
  - Calculate alpha and beta
  - Risk-adjusted performance metrics

- [ ] **[ANAL-009] Add `analyze_diversification` tool**
  - **Tags**: `analytics`, `risk`, `portfolio-analysis`
  - **Dependencies**: `get_asset_allocation` tool, correlation data
  - Diversification score
  - Concentration risk metrics
  - Correlation analysis

- [ ] **[ANAL-010] Add `estimate_tax_impact` tool**
  - **Tags**: `analytics`, `tax`, `planning`
  - **Dependencies**: `get_cost_basis_report` tool, tax rate configuration
  - Estimate capital gains taxes
  - Identify tax-loss harvesting opportunities
  - Tax-efficient withdrawal strategies

- [ ] **[ANAL-011] Add `what_if_analysis` tool**
  - **Tags**: `analytics`, `simulation`, `planning`
  - **Dependencies**: All read tools, projection models
  - Simulate trades before execution
  - Project future portfolio value
  - Test rebalancing scenarios

### Nice-to-Have

- [ ] **[PERF-002] Add caching layer**
  - **Tags**: `performance`, `optimization`, `caching`
  - **Dependencies**: None
  - Cache quote data
  - Cache calculated metrics
  - Configurable TTL

- [ ] **[PERF-003] Support read-only views**
  - **Tags**: `database`, `performance`, `optimization`
  - **Dependencies**: Database write access for view creation
  - Create optimized database views
  - Simplify complex queries
  - Improve query performance

- [ ] **[CONF-002] Add configuration file support**
  - **Tags**: `configuration`, `ux`, `dev-tooling`
  - **Dependencies**: None
  - YAML/TOML config for settings
  - Multiple profile support
  - Override defaults

- [ ] **[MON-001] Metrics and monitoring**
  - **Tags**: `observability`, `monitoring`, `performance`
  - **Dependencies**: Logging infrastructure
  - Track query performance
  - Count tool usage
  - Monitor error rates

---

## Technical Debt

- [ ] **[TECH-001] Remove unused dependencies from pyproject.toml**
  - **Tags**: `tech-debt`, `cleanup`, `dependencies`
  - **Dependencies**: None
  - Cleanup after FastAPI removal

- [ ] **[TECH-002] Add type hints throughout codebase**
  - **Tags**: `tech-debt`, `quality`, `typing`
  - **Dependencies**: None
  - Type all functions
  - Use typing module properly
  - Enable strict mypy checks

- [ ] **[TECH-003] Refactor database connection handling**
  - **Tags**: `tech-debt`, `architecture`, `database`
  - **Dependencies**: None
  - Create connection manager
  - Proper connection closing
  - Connection pooling

- [ ] **[TECH-004] Separate business logic from MCP handlers**
  - **Tags**: `tech-debt`, `architecture`, `refactoring`
  - **Dependencies**: None
  - Create service layer
  - Improve testability
  - Better code organization

---

## Known Issues

- [ ] **[BUG-001] Unicode characters in console output cause errors on Windows**
  - **Tags**: `bug`, `windows`, `encoding`
  - **Dependencies**: None
  - Affects test output
  - Need to handle CP1252 encoding

- [ ] **[BUG-002] Asset allocation query performance**
  - **Tags**: `bug`, `performance`, `database`
  - **Dependencies**: Performance profiling
  - Slow with many holdings
  - Optimize JSON parsing
  - Consider materialized views

- [ ] **[BUG-003] No validation of DB_PATH on startup**
  - **Tags**: `bug`, `validation`, `error-handling`
  - **Dependencies**: None
  - Should check database schema version
  - Validate required tables exist
  - Provide helpful error if incompatible

---

## Ideas for Consideration

- **[IDEA-001] History Reconstruction Wizard**: Interactive tool to backfill history
  - **Tags**: `data-import`, `history-reconstruction`, `automation`
  - **Dependencies**: `create_activity` tool (✅), PDF/CSV parsing libraries
  - Use broker statements (PDF/CSV) to extract transactions
  - Match transactions to existing activities
  - Fill gaps in transaction history
  - Handle corporate actions (splits, mergers, spinoffs)

- **[IDEA-002] Smart Position Detection**: Detect when to create opening positions
  - **Tags**: `analytics`, `automation`, `history-reconstruction`
  - **Dependencies**: `activities` table, `holdings_snapshots` table
  - Analyze account history
  - Identify when tracking started
  - Auto-suggest opening balance generation

- **[IDEA-003] Broker Integration**: Direct import from broker APIs
  - **Tags**: `integration`, `data-import`, `automation`
  - **Dependencies**: Broker API access/credentials, `create_activity` tool
  - Sync current positions automatically
  - Import transaction history
  - Keep positions up-to-date

- **[IDEA-004] Integration with financial APIs for real-time data**
  - **Tags**: `integration`, `real-time`, `data`
  - **Dependencies**: Financial API service (e.g., Alpha Vantage, Yahoo Finance)

- **[IDEA-005] Support for custom SQL query templates**
  - **Tags**: `ux`, `configuration`, `query-builder`
  - **Dependencies**: Template engine

- **[IDEA-006] Export to CSV/Excel functionality**
  - **Tags**: `export`, `reporting`, `ux`
  - **Dependencies**: CSV/Excel libraries

- **[IDEA-007] Notification system for portfolio events**
  - **Tags**: `monitoring`, `alerts`, `automation`
  - **Dependencies**: Notification service, event detection logic

- **[IDEA-008] Integration with Claude Code for development tasks**
  - **Tags**: `integration`, `dev-tooling`
  - **Dependencies**: Claude Code API

- **[IDEA-009] Web dashboard for configuration**
  - **Tags**: `ui`, `configuration`, `ux`
  - **Dependencies**: Web framework (Flask/FastAPI)

- **[IDEA-010] Support for multiple Wealthfolio databases**
  - **Tags**: `feature`, `multi-tenancy`, `configuration`
  - **Dependencies**: Database connection manager refactor

- **[IDEA-011] Portfolio comparison between time periods**
  - **Tags**: `analytics`, `reporting`, `comparison`
  - **Dependencies**: Historical snapshot data

---

## Prioritization Criteria

Items are prioritized based on:
1. **User Value**: How much benefit does this provide?
2. **Effort**: How complex is the implementation?
3. **Dependencies**: What needs to be done first?
4. **Risk**: How likely is this to cause issues?
5. **Alignment**: Does this fit the product vision?

---

**Note**: This backlog is a living document. Items may move between priority levels as requirements evolve. Feel free to add suggestions via issues or pull requests.
