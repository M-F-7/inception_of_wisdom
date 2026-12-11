"""Client minimal pour Ollama (local uniquement : un LLM distant = 0)."""
from __future__ import annotations

import httpx

from agent import settings


def generate(prompt: str, system: str | None = None, json_mode: bool = True,
             temperature: float = 0.1, timeout: float = 300) -> str:
    payload: dict = {
        "model": settings.MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": temperature},
    }
    if system:
        payload["system"] = system
    if json_mode:
        payload["format"] = "json"
    r = httpx.post(f"{settings.OLLAMA_HOST}/api/generate", json=payload, timeout=timeout)
    r.raise_for_status()
    return r.json()["response"]
