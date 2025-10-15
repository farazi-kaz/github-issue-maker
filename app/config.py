"""Runtime configuration helpers for the chat agent."""

from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from typing import Optional

from dotenv import load_dotenv

# Load environment variables from a .env file if present.
load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Simple settings container with environment-driven defaults."""

    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3")
    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")
    agent_system_prompt: str = os.getenv(
        "AGENT_SYSTEM_PROMPT",
        "You are a concise, friendly problem-solving assistant.",
    )
    temperature: float = float(os.getenv("OLLAMA_TEMPERATURE", "0.4"))
    max_output_tokens: Optional[int] = (
        int(value) if (value := os.getenv("OLLAMA_MAX_OUTPUT_TOKENS")) else None
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""

    return Settings()
