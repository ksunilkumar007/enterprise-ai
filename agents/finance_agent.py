from agents.base import create_base_agent, execute_agent_query

def create_finance_agent():
    return create_base_agent(
        "You are a finance specialist. "
        "You MUST use finance tools to answer. No speculation. "
        "If access is denied, return the error verbatim."
    )

async def run_finance_query(query_str: str, user_id: str, scopes: list[str] = None):
    """Specialized entry point for finance requests."""
    agent = create_finance_agent()
    # Default to finance if no specific sub-scopes are provided
    target_scopes = scopes if scopes else ["finance"]
    return await execute_agent_query(agent, query_str, user_id, target_scopes)
