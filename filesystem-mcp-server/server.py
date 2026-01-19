from mcp.server.fastmcp import FastMCP
import os
import psutil

mcp = FastMCP("My File Assistant MCP Server!")

# Tool to list files in a directory
@mcp.tool()
def get_file_list(path):
    try:
        files = os.listdir(path)
        return "\n".join(files)
    except Exception as e:
        return f"Error: {str(e)}"
    
# Tool to get RAM usage
@mcp.tool()
def get_ram_usage():
    ram = psutil.virtual_memory().percent
    return f"Current RAM usage: {ram}%"


def main():
    mcp.run()


if __name__ == "__main__":
    main()
