# Roadmap

This document outlines the strategic direction and planned major features for the Wealthfolio MCP Server.

## Vision

Provide a comprehensive, AI-powered interface to analyze and interact with Wealthfolio portfolio data through Claude Desktop, enabling natural language queries for investment insights and portfolio management.

---

## Q1 2025 - Foundation & Core Features

### Goals
- ✅ Basic portfolio summary functionality
- ✅ SQL query execution capability
- ✅ Database schema integration with Wealthfolio app.db
- ✅ Write operations (create activities, assets, execute queries)
- 📋 Basic account operations and analysis
- 📋 Automated quote fetching and updates (Critical for fresh data)
- 🔄 Comprehensive error handling and logging
- 🔄 Test coverage for all queries
- 📋 History reconstruction tools (Critical for real-world usage)

### Deliverables
- Stable MCP server with stdio transport
- Core tools:
  - `get_portfolio_summary` - Overall portfolio value and allocation
  - `run_sql_query` - Flexible SQL query execution
  - `create_activity` - Create transactions (BUY, SELL, DIVIDEND, etc.)
  - `create_asset` - Add new securities
  - `execute_write_query` - Validated write operations
  - `get_account_summary` - Per-account analysis and performance
  - `fetch_and_update_quotes` - Automated quote downloading and updates
- Documentation (CLAUDE.md)
- **Opening position generator** to avoid manual entry of thousands of historical transactions

---

## Q2 2025 - Data Import & Enhanced Analytics

### Goals
- **Portfolio snapshot import** - Start tracking without complete history
- **Reconciliation tools** - Match actual positions vs. tracked positions
- Advanced portfolio performance metrics
- Time-series analysis capabilities
- Historical portfolio value tracking
- Asset-level detailed analysis

### Proposed Features
- **Opening Position Generator**: Create synthetic opening balances from current holdings
- **Portfolio Snapshot Import**: Bulk import from CSV/Excel (symbol, quantity, cost basis)
- **Position Reconciliation**: Compare broker statements vs. Wealthfolio data
- **Performance Tool**: Calculate returns (daily, monthly, YTD, all-time)
- **Historical Analysis**: Query portfolio evolution over custom date ranges
- **Asset Details**: Get detailed information about individual holdings
- **Transaction History**: Query and analyze recent activities
- **Gain/Loss Reports**: Realized and unrealized gains by asset

---

## Q3 2025 - Insights & Intelligence

### Goals
- Intelligent portfolio recommendations
- Risk analysis and diversification metrics
- Automated insights generation

### Proposed Features
- **Risk Metrics**: Calculate portfolio volatility, Sharpe ratio, beta
- **Diversification Analysis**: Sector, geography, asset class breakdown
- **Rebalancing Suggestions**: Identify allocation drift from targets
- **Tax Optimization**: Identify tax-loss harvesting opportunities
- **Correlation Analysis**: Asset correlation matrices

---

## Q4 2025 - Integration & Automation

### Goals
- Multi-portfolio support
- Goal tracking integration
- Automated reporting

### Proposed Features
- **Goal Progress Tracking**: Link portfolio to financial goals
- **Automated Reports**: Schedule periodic portfolio summaries
- **Comparison Tools**: Compare portfolio performance vs. benchmarks
- **What-if Analysis**: Simulate portfolio changes
- **Export Capabilities**: Generate reports in various formats

---

## 2026 - Advanced Features

### Future Considerations
- Real-time market data integration
- Machine learning predictions for portfolio optimization
- Social features (anonymized portfolio comparisons)
- Mobile notification support
- Integration with financial planning tools
- Custom alert system for portfolio events

---

## Technical Roadmap

### Performance & Scalability
- Query optimization and caching
- Async database operations
- Connection pooling

### Developer Experience
- Comprehensive test suite with pytest
- CI/CD pipeline integration
- Better error messages and debugging tools
- Development mode with hot reload

### Security & Reliability
- Query sandboxing improvements
- Rate limiting
- Audit logging
- Backup and recovery procedures

---

## Contributing

Feature requests and roadmap suggestions should be discussed via GitHub issues or pull requests. Priority will be given to features that:
1. Provide significant value to portfolio analysis
2. Leverage Claude's natural language capabilities
3. Maintain security and read-only database access
4. Align with Wealthfolio's data model

---

**Legend:**
- ✅ Completed
- 🔄 In Progress
- 📋 Planned
- 🤔 Under Consideration
