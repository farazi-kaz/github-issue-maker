"""FastAPI application that exposes the chat chain via LangServe."""

from __future__ import annotations

from fastapi import FastAPI
from langserve import add_routes

from .chain import build_chat_chain
from .config import get_settings


def create_app() -> FastAPI:
    """Instantiate the FastAPI app and register LangServe routes."""

    settings = get_settings()
    app = FastAPI(
        title="LangServe Ollama Agent",
        version="0.1.0",
        description="Simple LangChain + LangServe chat agent powered by Ollama.",
    )

    chat_chain = build_chat_chain(settings)
    add_routes(app, chat_chain, path="/chat")

    @app.get("/")
    async def root():
        return {
            "message": "LangServe Ollama Agent is running.",
            "docs": "/docs",
            "playground": "/playground",
            "config": {
                "model": settings.ollama_model,
                "base_url": settings.ollama_base_url,
            },
        }

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.server:app", host="0.0.0.0", port=8000, reload=True)
