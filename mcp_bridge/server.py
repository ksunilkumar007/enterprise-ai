# mcp_bridge/server.py
from fastmcp import FastMCP
from tools.registry import ToolRegistry
from mcp_bridge.factory import wrap_tool_for_mcp

mcp_server = FastMCP("EnterprisePortal")

def bootstrap_tools():
    """Iterates through ToolRegistry and registers them to FastMCP."""
    for ns, tools in ToolRegistry.catalog.items():
        for t in tools:
            wrapped = wrap_tool_for_mcp(t, ns)
            # Register with namespace prefix: e.g., weather_get_weather
            mcp_server.tool(name=f"{ns}_{t.__name__}")(wrapped)

# Run bootstrap on import
bootstrap_tools()
