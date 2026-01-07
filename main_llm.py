import argparse
import asyncio
from agents.coordinator_agent import run_coordinator_query

async def run_llm_demo():
    parser = argparse.ArgumentParser(description="2026 Enterprise-AI CLI")
    parser.add_argument("--query", type=str, help="The question for the AI")
    parser.add_argument("--user", type=str, default="Abhishek", help="User ID for RBAC testing")
    args = parser.parse_args()

    print(f"💎 Running as User: {args.user}")
    response = await run_coordinator_query(args.query, user_id=args.user)
    print("\n✨ Response:\n", response)

if __name__ == "__main__":
    asyncio.run(run_llm_demo())
