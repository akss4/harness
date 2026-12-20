# **Harness**

### An AI Coding Agent Built from Scratch in Python.

Harness is an exploration of AI agent engineering, focused on building a coding agent from the ground up while understanding the systems behind it.

## Tech Stack

- Python 3.14+
- uv
- Hatchling

## Project Structure

    harness/
    ├── src/
    │   └── harness/
    │       ├── config/
    │       │   ├── __init__.py
    │       │   └── settings.py
    │       ├── entities/
    │       │   └── __init__.py
    │       ├── __init__.py
    │       └── __main__.py
    ├── tests/
    ├── pyproject.toml
    ├── uv.lock
    ├── .gitignore
    └── README.md

## Setup

### Prerequisites

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)

### Installation

    git clone https://github.com/akss4/harness.git
    cd harness
    uv sync

### Run

    uv run python -m harness

## Development Roadmap

### Stage 1 — Core Coding Agent

- Project structure and configuration
- LLM integration
- Message and conversation handling
- Agent execution loop
- Tool calling and execution
- File and shell interaction

### Future Extensions

- Multi-agent orchestration
- Persistent memory and context management
- Sandboxed execution and permissions
- MCP integration
- RAG and knowledge retrieval
- Web interface and API
- Observability and evaluation
- Remote execution

---

*Built incrementally, from first principles.*
