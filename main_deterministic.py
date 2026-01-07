# main_deterministic.py
import argparse
import asyncio
from agents.coordinator_agent import CoordinatorAgent, CoordinatorDeps

async def run_deterministic_demo():
    parser = argparse.ArgumentParser(description="2026 Deterministic Planner CLI")
    parser.add_argument("--agent", choices=["weather", "finance"], required=True, help="Agent to call")
    parser.add_argument("--query", type=str, required=True, help="Query for the agent")
    parser.add_argument("--user", type=str, default="Abhishek", help="User ID for RBAC")
    args = parser.parse_args()

    print(f"💎 Executing Deterministic Step as User: {args.user}")
    
    coordinator = CoordinatorAgent()
    deps = CoordinatorDeps(user_id=args.user)

    # Construct the plan from CLI arguments
    plan = [{"agent": args.agent, "query": args.query}]

    results = await coordinator.execute_plan(plan, deps)

    print("\n✨ Plan Results:")
    for agent, response in results.items():
        # 2026 Best Practice: Extract output text from AgentRunResult
        output = getattr(response, 'output', str(response))
        print(f"[{agent.upper()}]: {output}")

if __name__ == "__main__":
    asyncio.run(run_deterministic_demo())
