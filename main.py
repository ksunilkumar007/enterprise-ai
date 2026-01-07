# main.py
import os
import sys 
import asyncio

async def main():
    mode = os.getenv("COORDINATOR_MODE", "deterministic")

    if mode == "llm":
        from main_llm import run_llm_demo
        await run_llm_demo()
    else:
        from main_deterministic import run_deterministic_demo
        await run_deterministic_demo()

if __name__ == "__main__":
    # Check for server mode via CLI argument
    if len(sys.argv) > 1 and sys.argv[1] == "server":
        # Importing this triggers the bootstrapping loop in mcp_bridge/server.py
        from mcp_bridge.server import mcp_server 
        mcp_server.run()
    else:
        # Standard execution for deterministic or LLM demos
        asyncio.run(main())
