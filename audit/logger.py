import time
from loguru import logger
from dataclasses import dataclass

@dataclass
class AuditEntry:
    user_id: str
    tool: str
    status: str
    duration_ms: float

async def log_tool_invocation(user_id: str, tool_name: str, namespace: str, status: str, duration: float):
    """Primary logging function for the MCP Bridge."""
    logger.bind(
        user_id=user_id,
        tool=tool_name,
        ns=namespace,
        status=status
    ).info(f"Execution finished in {duration}ms")

async def log_event(user_id: str, tool: str, ns: str, status: str, duration: float):
    """Legacy/Generic logging function used by older modules."""
    await log_tool_invocation(user_id, tool, ns, status, duration)
