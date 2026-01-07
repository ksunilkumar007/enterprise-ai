import asyncio
from dataclasses import dataclass
from typing import List, Dict, Any
from pydantic_ai import RunContext

from agents.base import create_base_agent
from agents.finance_agent import run_finance_query
from agents.weather_agent import run_weather_query

@dataclass
class CoordinatorDeps:
    user_id: str

# --- 1. LLM COORDINATOR ---
coordinator_llm = create_base_agent(
    "You are a master coordinator. Route requests to weather_agent or finance_agent. "
    "Do not answer yourself; delegate to specialist tools."
)

@coordinator_llm.tool
async def call_weather_agent(ctx: RunContext[CoordinatorDeps], query: str) -> str:
    """Route to specialist weather agent."""
    return await run_weather_query(query, user_id=ctx.deps.user_id)

@coordinator_llm.tool
async def call_finance_agent(ctx: RunContext[CoordinatorDeps], query: str) -> str:
    """Route to specialist finance agent."""
    return await run_finance_query(query, user_id=ctx.deps.user_id, scopes=["finance"])

# agents/coordinator_agent.py
# agents/coordinator_agent.py

async def run_coordinator_query(query_str: str, user_id: str):
    """Natural Language entry point for the Coordinator."""
    deps = CoordinatorDeps(user_id=user_id)
    result = await coordinator_llm.run(query_str, deps=deps)
    
    # Check for the correct attribute: 'data' or 'output'
    final_text = getattr(result, "data", None)
    if final_text is None:
        final_text = getattr(result, "output", str(result))

    # Apply the "Double-Wrapping" fix here for the final response
    if isinstance(final_text, str) and final_text.startswith("AgentRunResult"):
        return final_text.split("output=")[-1].strip("'\"").rstrip(")")
        
    return final_text



# --- 2. DETERMINISTIC COORDINATOR ---
class CoordinatorAgent:
    """Deterministic orchestrator for explicit JSON plans."""
    async def execute_plan(self, plan: List[Dict[str, Any]], deps: CoordinatorDeps) -> Dict[str, Any]:
        async def run_step(step):
            agent_type = step["agent"]
            query = step["query"]
            if agent_type == "finance":
                return await run_finance_query(query, user_id=deps.user_id, scopes=["finance"])
            if agent_type == "weather":
                return await run_weather_query(query, user_id=deps.user_id)
            return f"Error: Unknown agent {agent_type}"

        tasks = [run_step(step) for step in plan]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return {step["agent"]: res for step, res in zip(plan, results)}
