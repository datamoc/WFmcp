# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Wealthfolio MCP (Model Context Protocol) Server - a stdio-based MCP server that provides read-only access to a Wealthfolio SQLite database for portfolio analysis.

## Architecture

**Single-file MCP stdio server** (`mcp_server.py`):
- Uses MCP SDK with stdio transport for communication with Claude Desktop
- Exposes tools for reading and writing portfolio data:
  - **Financial Portfolio Tools:**
    - `get_portfolio_summary` - Returns total portfolio value and allocation by asset type
    - `get_holdings_detail` - Lists all financial products with quantities, current prices, market values, gains/losses, and diversification analysis (joins holdings_snapshots with quotes table for real-time valuations)
    - `get_all_holdings` - Returns structured JSON with **maximum information** for ALL assets and liabilities. Each financial holding includes: account details (id, name, group, type), asset details (symbol, name, type, class, sub-class, sectors, ISIN, currency), and holding details (quantity, average cost, book value, market price/value, gains/losses in € and %, quote dates). Also includes `real_estate` (properties + totals), `loans` (mortgages), and `summary` (total net worth). Loads real estate data from SQLite database (`app_settings` table). Ideal for comprehensive wealth analysis.
    - `run_sql_query` - Executes SELECT queries (limits: 5000 rows for quotes, 200 rows for other tables)
    - `create_activity` - Creates new activities/transactions (BUY, SELL, DIVIDEND, etc.)
    - `create_asset` - Creates new assets in the database
    - `execute_write_query` - Executes INSERT/UPDATE/DELETE queries with validation
    - `fetch_and_update_quotes` - Automatically downloads and updates quote data from Yahoo Finance
  - **Real Estate Module Tools:**
    - `get_real_estate_properties` - Lists all real estate properties with details (address, purchase price, current value)
    - `get_real_estate_loans` - Lists mortgage loans, optionally filtered by property
    - `get_real_estate_summary` - Provides complete real estate portfolio summary (total value, debt, net worth)
    - `get_total_net_worth` - Calculates total net worth combining financial assets and real estate
    - `get_loan_amortization` - Generates detailed amortization schedule with optional early payment simulation
    - `get_real_estate_valuations` - Retrieves historical property valuations
  - **Account Analysis Tools:**
    - `get_accounts_summary` - Detailed breakdown by account groups (Investment, Retirement, etc.)
- Database connection: Uses SQLite (path configured via `DB_PATH` environment variable)
- Security: Write operations include validation, confirmation requirements, and forbidden operations (DROP, TRUNCATE)
- Async implementation using Python's asyncio

**Actual database schema** (Wealthfolio app.db):
- `daily_account_valuation` - Daily portfolio values per account
  - Key columns: `account_id`, `valuation_date`, `total_value`, `investment_market_value`, `cash_balance`
  - Special `TOTAL` account_id aggregates all accounts
- `holdings_snapshots` - Position details stored as JSON
  - Key columns: `account_id`, `snapshot_date`, `positions` (JSON), `cash_balances` (JSON)
  - JSON structure: `{"SYMBOL": {"assetId": "...", "quantity": float, "averageCost": float, ...}}`
- `assets` - Asset master data
  - Key columns: `id`, `symbol`, `asset_type`, `asset_class`, `name`
- `quotes` - Historical price data
  - Key columns: `symbol`, `timestamp`, `close`, `open`, `high`, `low`
- `accounts` - Account information
  - Key columns: `id`, `name`, `account_type`, `currency`
- `activities` - Transaction history
  - Key columns: `account_id`, `asset_id`, `activity_type`, `activity_date`, `quantity`, `unit_price`
- `app_settings` - Application settings and addon data
  - Real estate data stored in: `setting_key = 'addon:real-estate-addon:real-estate-data'`
  - JSON structure contains: `properties`, `loans`, `valuations`, `loanEvents`

## Development Commands

**Install dependencies**:
```bash
uv sync
```

**Run tests**:
```bash
# Run database query tests (read-only)
uv run python tests/test_database.py

# Run real estate module tests (read-only)
uv run python tests/test_real_estate.py

# Run write operations tests (CAUTION: modifies database)
uv run python tests/test_write_operations.py

# Run quote fetching tests (requires internet, modifies database)
uv run python tests/test_quote_fetching.py
```

**Test the MCP server**:
Note: This is a stdio-based MCP server designed to be run by Claude Desktop. It communicates via standard input/output, not HTTP endpoints. For manual testing, use the test file in `tests/test_database.py` which validates the database queries work correctly.

## Configuration

**Quick Setup**:
Users should run the automated setup script:
```bash
uv run python setup.py
```

The script automatically:
- Detects the operating system (Windows/macOS/Linux)
- Finds the Wealthfolio database in standard locations
- Locates the Claude Desktop config file
- Configures both required paths

**Required environment variable**:
- `DB_PATH` - Absolute path to the Wealthfolio SQLite database
- Server will fail to start if database path is invalid or file doesn't exist

**Standard database locations by OS**:
- Windows: `C:\Users\<username>\AppData\Roaming\com.teymz.wealthfolio\app.db`
- macOS: `~/Library/Application Support/com.teymz.wealthfolio/app.db`
- Linux: `~/.local/share/com.teymz.wealthfolio/app.db`

**Claude Desktop Configuration**:
Two paths must be configured in the Claude Desktop config file:
1. **Project directory** (`--directory` arg): Where the WFmcp project is installed
2. **Database path** (`DB_PATH` env): Location of the Wealthfolio database

**Config file locations**:
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`
- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Linux: `~/.config/Claude/claude_desktop_config.json`

**Configuration structure**:
```json
{
  "mcpServers": {
    "wealthfolio": {
      "command": "uv",
      "args": ["--directory", "<project-path>", "run", "python", "mcp_server.py"],
      "env": {"DB_PATH": "<database-path>"}
    }
  }
}
```

**Manual Setup**:
See [SETUP.md](SETUP.md) for detailed platform-specific manual configuration instructions

## Dependencies

Managed via `pyproject.toml`:
- `mcp[cli]` - MCP protocol implementation (stdio server)
- `python-dotenv` - Environment configuration
- `yfinance` - Financial data fetching from Yahoo Finance
- `sqlite3` - Database access (built-in)

Python version: >=3.12

Note: The previous FastAPI/uvicorn dependencies were removed as this is now a stdio-based MCP server, not an HTTP server.
