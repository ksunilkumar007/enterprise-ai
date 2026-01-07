# mcp_bridge/factory.py
import time
import inspect
from typing import get_type_hints
from pydantic_ai import RunContext
from pydantic_ai.usage import Usage
from audit.logger import log_tool_invocation
from agents.schemas import ToolDeps

def wrap_tool_for_mcp(tool, ns: str):
    """Rebuilds tool signature and injects 2026 RunContext."""
    sig = inspect.signature(tool)
    type_hints = get_type_hints(tool)
    # Remove 'ctx' from the signature exposed to MCP clients
    params = [p for name, p in sig.parameters.items() if name != 'ctx']
    new_sig = sig.replace(parameters=params)

    async def mcp_wrapper(**kwargs):
        start = time.perf_counter()
        # Identity injection for external MCP requests
        ctx_deps = ToolDeps(user_id="EXTERNAL_MCP_USER", scopes=[ns])
        run_ctx = RunContext(deps=ctx_deps, model="mcp-bridge-v1", usage=Usage())
        
        try:
            res = await tool(run_ctx, **kwargs)
            duration = round((time.perf_counter() - start) * 1000, 2)
            await log_tool_invocation(ctx_deps.user_id, tool.__name__, ns, "SUCCESS", duration)
            return res
        except Exception as e:
            await log_tool_invocation(ctx_deps.user_id, tool.__name__, ns, "FAILED", 0)
            raise e

    mcp_wrapper.__signature__ = new_sig
    mcp_wrapper.__name__ = tool.__name__
    mcp_wrapper.__doc__ = tool.__doc__
    mcp_wrapper.__annotations__ = {k: v for k, v in type_hints.items() if k != 'ctx'}
    return mcp_wrapper
