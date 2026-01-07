from agents.base import create_base_agent, execute_agent_query

def create_weather_agent():
    return create_base_agent(
        "You are a weather specialist agent. "
        "You MUST use weather tools to answer. Do not guess. "
        "If access is denied, return the error verbatim."
    )

async def run_weather_query(query_str: str, user_id: str):
    """Specialized entry point for weather requests."""
    agent = create_weather_agent()
    # Isolation: Only bind the weather scope
    return await execute_agent_query(agent, query_str, user_id, ["weather"])
