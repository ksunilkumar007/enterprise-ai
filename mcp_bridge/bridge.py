# mcp_bridge/server.py

from fastmcp import FastMCP
from tools.registry import ToolRegistry           # Shared catalog from /tools
from mcp_bridge.factory import wrap_tool_for_mcp  # Logic from /mcp_bridge

mcp_server = FastMCP("EnterprisePortal")

# --- THE BOOTSTRAPPING LOOP ---
def bootstrap_tools():
    """
    Dynamically discovers and registers all tools found in 
    the ToolRegistry.catalog to the FastMCP server.
    """
    for ns, tools in ToolRegistry.catalog.items():
        for t in tools:
            # 1. Transform the tool into an MCP-compliant wrapper
            wrapped = wrap_tool_for_mcp(t, ns)
            
            # 2. Register it to the server with a namespace prefix
            # e.g., 'weather_get_weather'
            mcp_server.tool(name=f"{ns}_{t.__name__}")(wrapped)

# Execute the loop immediately when the module is imported
bootstrap_tools()
