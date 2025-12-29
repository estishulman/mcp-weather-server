# #import sys
# #sys.stdout.reconfigure(
# #    encoding="utf-8",
# #   line_buffering=True
# #)
# #sys.stdin.reconfigure(
# #   encoding="utf-8"
# #)
#
# from mcp.server.fastmcp import FastMCP
# from tool import register_tools
#
# mcp = FastMCP("weather-mcp")
# register_tools(mcp)
#
# if __name__ == "__main__":
#     mcp.run()



from mcp.server.fastmcp import FastMCP
from tool import register_tools

mcp = FastMCP("weather-mcp")
register_tools(mcp)

if __name__ == "__main__":
    mcp.run()
