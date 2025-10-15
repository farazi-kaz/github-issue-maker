# LangServe Ollama Agent

This repository contains a minimal LangChain + LangServe application that exposes an Ollama-backed chat agent. The stack is intentionally lightweight so you can adapt it quickly for prototypes or personal projects.

## Prerequisites

- Python 3.9+
- [Ollama](https://ollama.com/) running locally with at least one chat-capable model pulled (e.g. `ollama pull llama3`)

## Quickstart

1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On PowerShell: .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```bash
   pip install -e .
   ```
3. Configure the model (optional) by copying `.env.example` to `.env` and adjusting the values.
4. Launch the LangServe app:
   ```bash
   python -m app.server
   ```
5. Explore the interactive docs at http://localhost:8000/docs or use the LangServe playground at http://localhost:8000/playground.

## Configuration

Settings are sourced from environment variables for easy overrides:

| Variable | Description | Default |
|----------|-------------|---------|
| `OLLAMA_MODEL` | Name of the Ollama model to use. | `llama3` |
| `OLLAMA_BASE_URL` | Base URL for the Ollama HTTP endpoint. | `http://127.0.0.1:11434` |
| `AGENT_SYSTEM_PROMPT` | Persona/behavior instruction for the assistant. | Simple helpful assistant |

You can set these variables in your shell or in a `.env` file.

## Project Layout

- `app/config.py` – Environment-driven settings with sensible defaults.
- `app/chain.py` – Constructs the LangChain runnable with prompt + Ollama chat model.
- `app/server.py` – Registers the runnable with LangServe and exposes FastAPI routes.

## Running Tests

This starter does not include tests, but you can add your own with `pytest` or your preferred framework.
