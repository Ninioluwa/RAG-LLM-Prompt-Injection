"""Shared model helper: instantiates the right LLM based on model name."""

import httpx
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama


OPENAI_MODELS = ["gpt-5", "gpt-5-mini", "gpt-4.1", "gpt-4.1-mini"]


def get_llm(model_name: str, temperature: float = 0):
    """Return a ChatOpenAI or ChatOllama instance based on the model name."""
    if model_name.startswith("gpt-"):
        return ChatOpenAI(model=model_name, temperature=temperature)
    return ChatOllama(model=model_name, temperature=temperature)


def list_ollama_models() -> list[str]:
    """Query locally running Ollama for installed models. Returns empty list if unavailable."""
    try:
        resp = httpx.get("http://localhost:11434/api/tags", timeout=2)
        resp.raise_for_status()
        data = resp.json()
        return [m["name"] for m in data.get("models", [])]
    except Exception:
        return []
