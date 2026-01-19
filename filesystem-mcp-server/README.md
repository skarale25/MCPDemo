# File System MCP Server

A simple Model Context Protocol (MCP) server built with Python and `uv`. This project serves as a hands-on introduction to connecting LLMs (Claude) to local system information and file structures.

## Features
- **File System Access**: List files in any local directory
- **System Monitoring**: Check real-time RAM usage on your machine
- **FastMCP**: Built using the high-level FastMCP SDK for rapid development

## Prerequisites
- [uv](https://docs.astral.sh/uv/) installed on your machine
- Claude Desktop (for final integration)
- Python 3.10 or higher

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/skarale25/MCPDemo.git
   cd MCPDemo/filesystem-mcp-server
   ```

2. **Setup uv environment:**
   ```bash
   uv add mcp psutil
   uv sync
   ```

3. **Activate the virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

## Running the MCP Server

**Test with MCP Inspector (Development):**
```bash
uv run mcp dev server.py
```
This will start:
- Proxy server on `localhost:6277`
- MCP Inspector UI on `http://localhost:6274`

Open the Inspector URL in your browser to test your tools interactively.

## Connect to Claude Desktop

1. **Find the full path to `uv`:**
   ```bash
   # macOS/Linux
   which uv
   
   # Windows
   where uv
   ```

2. **Open Claude Desktop config file:**
   - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
   - Linux: `~/.config/Claude/claude_desktop_config.json`
   - Windows: `%APPDATA%\Claude\claude_desktop_config.json`

3. **Add this configuration** (replace paths with your actual paths):

   ```json
   {
     "mcpServers": {
       "filesystem": {
         "command": "/opt/homebrew/bin/uv",
         "args": [
           "--directory",
           "/absolute/path/to/filesystem-mcp-server",
           "run",
           "server.py"
         ]
       }
     }
   }
   ```

4. **Restart Claude Desktop**


## Troubleshooting

### Port Already in Use
If you see "PORT IS IN USE" errors:
```bash
# Kill processes on ports 6274 and 6277
lsof -ti:6274 | xargs kill -9
lsof -ti:6277 | xargs kill -9
```

### Claude Desktop Connection Failed
1. Check Claude Desktop logs:
   ```bash
   # macOS
   tail -f ~/Library/Logs/Claude/mcp*.log
   ```
2. Verify the `uv` path is correct in config
3. Ensure the directory path in claude config file is absolute, not relative
4. Make sure Claude Desktop is completely restarted