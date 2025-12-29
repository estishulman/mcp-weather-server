from mcp.server.fastmcp import FastMCP
from tool import register_tools

mcp = FastMCP("weather-mcp")
register_tools(mcp)

if __name__ == "__main__":
    mcp.run()
