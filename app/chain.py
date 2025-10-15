"""LangChain runnable construction for the Ollama-backed chat agent."""

from __future__ import annotations

from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain_community.chat_models import ChatOllama

from .config import Settings, get_settings


def build_chat_chain(settings: Settings | None = None):
    """Create the chat runnable that LangServe will expose."""

    cfg = settings or get_settings()

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", cfg.agent_system_prompt),
            ("human", "{input}"),
        ]
    )

    llm = ChatOllama(
        model=cfg.ollama_model,
        base_url=cfg.ollama_base_url,
        temperature=cfg.temperature,
        max_output_tokens=cfg.max_output_tokens,
    )

    return prompt | llm | StrOutputParser()
