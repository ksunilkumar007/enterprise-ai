# 💎 Enterprise-AI: Hybrid Multi-Agent Portal

An advanced AI ecosystem built with **PydanticAI (2026 Edition)** and **FastMCP**. This system features a dual-mode coordinator that can switch between high-speed deterministic execution and flexible LLM-based reasoning.

## 🏗 System Architecture

The project follows a **Modular Agentic Architecture (MAA)** designed for security, isolation, and scalability.

### 1. The Orchestration Layer
*   **Hybrid Coordinator**: Acts as the "Traffic Controller." 
    *   **LLM Mode**: Uses Llama 3.2 to parse natural language intent and delegate to specialists.
    *   **Deterministic Mode**: Directly executes pre-defined JSON plans using `asyncio.gather` for maximum speed and zero LLM cost.

### 2. Specialist Agent Layer (The "Team")
*   **Isolated Specialists**: Each agent (`Weather`, `Finance`) is a standalone entity created via a shared **Base Factory**. 
*   **Contextual Tooling**: Specialists only have access to the tools in their specific namespace (e.g., the Finance Agent cannot "see" weather tools), preventing tool leakage.

### 3. Security & Identity Layer (RBAC)
*   **Identity Injection**: Every request carries a `user_id` (e.g., `Abhishek`, `Sunil`). This identity is injected into the **Dependency Context** of the agent.
*   **Scope Enforcer**: Before any tool executes, a decorator intercepts the call and verifies the user's `scopes` against a centralized policy engine (`enforcer.py`).

### 4. Communication Layer (MCP)
*   **FastMCP Bridge**: Modularizes the internal tools into a [Model Context Protocol](https://modelcontextprotocol.io) server. This allows external enterprise tools (like Claude Desktop or Cursor) to call your internal functions with full security auditing.

## 🚀 Getting Started

### 1. Prerequisites
- **Python 3.13+**
- **Ollama** (running `llama3.2`)
- **uv** (Modern Python package manager)

### 2. Environment Setup
Create a `.env` file in the root directory:
```env
OLLAMA_BASE_URL="http://localhost:11434/v1"
OLLAMA_MODEL="llama3.2"

# Tool APIs
GEO_BASE_URL="geocoding-api.open-meteo.com"
WEATHER_BASE_URL="api.open-meteo.com"
FINANCE_BASE_URL="https://api.marketdata.app"
FINANCE_API_KEY="your_marketdata_token_here"
```

## 🛠 Usage & Testing

### Mode 1: Deterministic Plan (High Speed)
**Bypasses LLM reasoning** to execute specific tools in parallel. Use this for automated tasks where intent is already known.
```bash
# Default mode - follows the hardcoded plan in main_deterministic.py
uv run --env-file .env python main.py
```
### Mode 2: LLM Reasoning (Natural Language)
**Uses Llama 3.2** to understand intent and route queries.
```bash
COORDINATOR_MODE=llm uv run --env-file .env python main.py --user Abhishek --query "What is the weather in Bengaluru and the price of AAPL?"
```

### Mode 3: MCP Server (Bridge)
Exposes the portal as an MCP server for external clients.
```bash
uv run --env-file .env python main.py server
```

## 🔒 Security Audit Commands

### 1. RBAC Permission Test (Guest Block)
```bash
uv run --env-file .env python main.py --user guest --query "What is the price of AAPL?"
# Expected: "🔒 Security Block: User guest lacks finance scope"
```

