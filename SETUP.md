# Wealthfolio MCP Server - Setup Guide

This guide helps you configure the Wealthfolio MCP Server for Claude Desktop on any operating system.

## Quick Setup Steps

### 1. Install Prerequisites

- **Python 3.12+**: [Download Python](https://www.python.org/downloads/)
- **uv package manager**: [Install uv](https://github.com/astral-sh/uv)
- **Wealthfolio**: [Download Wealthfolio](https://wealthfolio.app/)
- **Claude Desktop**: [Download Claude Desktop](https://claude.ai/download)

### 2. Install the MCP Server

Choose where you want to install the project and run:

```bash
# Example: Install to your dev folder
cd ~/dev  # or C:\Users\YourUsername\dev on Windows
git clone <repository-url> WFmcp
cd WFmcp
uv sync
```

**Remember this path** - you'll need it in step 4!

### 3. Find Your Database Path

The Wealthfolio database location depends on your OS:

**Windows:**
```
C:\Users\<YourUsername>\AppData\Roaming\com.teymz.wealthfolio\app.db
```

**macOS:**
```
~/Library/Application Support/com.teymz.wealthfolio/app.db
```

**Linux:**
```
~/.local/share/com.teymz.wealthfolio/app.db
```

Replace `<YourUsername>` with your actual username.

### 4. Configure Claude Desktop

You need to edit Claude Desktop's configuration file:

**Configuration file location:**

| OS | Path |
|---|---|
| Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Linux | `~/.config/Claude/claude_desktop_config.json` |

**Edit the file and add this configuration:**

#### Windows Example:
```json
{
  "mcpServers": {
    "wealthfolio": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\Users\\YourUsername\\dev\\WFmcp",
        "run",
        "python",
        "mcp_server.py"
      ],
      "env": {
        "DB_PATH": "C:\\Users\\YourUsername\\AppData\\Roaming\\com.teymz.wealthfolio\\app.db"
      }
    }
  }
}
```

#### macOS/Linux Example:
```json
{
  "mcpServers": {
    "wealthfolio": {
      "command": "uv",
      "args": [
        "--directory",
        "/Users/yourusername/dev/WFmcp",
        "run",
        "python",
        "mcp_server.py"
      ],
      "env": {
        "DB_PATH": "/Users/yourusername/Library/Application Support/com.teymz.wealthfolio/app.db"
      }
    }
  }
}
```

**Important:**
- Replace `YourUsername` / `yourusername` with your actual username
- Replace the `--directory` path with where YOU installed the WFmcp project (from step 2)
- Replace the `DB_PATH` with your actual Wealthfolio database path (from step 3)
- On Windows, use double backslashes (`\\`) in paths
- On macOS/Linux, use forward slashes (`/`)

### 5. Restart Claude Desktop

**Completely quit and restart Claude Desktop** for the changes to take effect.

## Verification

Once restarted, ask Claude:
```
What MCP servers are available?
```

You should see "wealthfolio" in the list.

Then try:
```
What's my total portfolio value?
```

If it works, you're all set! 🎉

## Troubleshooting

### Server not showing up?
1. Check that the config file syntax is valid JSON (no missing commas, brackets)
2. Verify both paths are correct and exist
3. Restart Claude Desktop completely (quit from system tray/menu bar)

### Connection errors?
1. Make sure Wealthfolio is installed and has been run at least once
2. Check that the database file exists at the path you specified
3. Verify `uv` is installed and in your PATH: run `uv --version` in terminal

### Path issues on Windows?
- Use double backslashes: `C:\\Users\\...`
- Or use forward slashes: `C:/Users/...`
- Make sure there are no trailing spaces

## Platform-Specific Notes

### Windows
- You can open the config folder by pressing `Win+R` and typing: `%APPDATA%\Claude`
- Use Notepad or VS Code to edit the JSON file
- Path format: `C:\\Users\\YourName\\...` (double backslashes)

### macOS
- You can open the config folder in Finder: `Cmd+Shift+G` then paste: `~/Library/Application Support/Claude`
- Path format: `/Users/yourname/...`
- On Apple Silicon Macs, ensure you're using Python 3.12+ for arm64

### Linux
- Path format: `/home/username/...`
- Ensure Claude Desktop has read permissions to the database file

## Need Help?

- Check [README.md](README.md) for feature documentation
- Review [CLAUDE.md](CLAUDE.md) for technical details
- Open an issue on GitHub with your setup details
