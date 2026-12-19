"""E3-S4-01 — Offline local Ollama client (Phi-3.5-mini q4) with 4 GB VRAM lock and FakeLLMClient."""

from __future__ import annotations

import json
import threading
import urllib.request
from typing import Protocol
from urllib.parse import urlparse

ALLOWED_OLLAMA_HOSTS = frozenset({"localhost", "127.0.0.1", "::1", "ollama"})
_GENERATION_LOCK = threading.Lock()


class LLMClient(Protocol):
    """Minimal text-generation interface implemented by OllamaClient and FakeLLMClient."""

    model_label: str

    def generate(self, system_prompt: str, user_prompt: str) -> str: ...


def _validate_offline_url(base_url: str) -> str:
    parsed = urlparse(base_url)
    host = (parsed.hostname or "").lower()
    if parsed.scheme not in ("http", "https") or host not in ALLOWED_OLLAMA_HOSTS:
        raise ValueError(
            f"Refused non-local LLM URL '{base_url}'. Allowed offline hosts: {sorted(ALLOWED_OLLAMA_HOSTS)}"
        )
    return base_url.rstrip("/")


class OllamaClient:
    """Offline local Ollama client with sequential generation lock and bounded prompt context."""

    def __init__(
        self,
        base_url: str = "http://127.0.0.1:11434",
        model: str = "phi3.5:3.8b",
        *,
        temperature: float = 0.1,
        max_prompt_chars: int = 8000,
        timeout: float = 120.0,
    ) -> None:
        self.base_url = _validate_offline_url(base_url)
        self.model = model
        self.model_label = f"ollama:{model}"
        self.temperature = temperature
        self.max_prompt_chars = max_prompt_chars
        self.timeout = timeout

    def _bound_prompt(self, text: str) -> str:
        if len(text) <= self.max_prompt_chars:
            return text
        return text[: self.max_prompt_chars]

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        payload = {
            "model": self.model,
            "stream": False,
            "options": {"temperature": self.temperature},
            "messages": [
                {"role": "system", "content": self._bound_prompt(system_prompt)},
                {"role": "user", "content": self._bound_prompt(user_prompt)},
            ],
        }
        req = urllib.request.Request(
            f"{self.base_url}/api/chat",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with _GENERATION_LOCK:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        return str(data.get("message", {}).get("content", "")).strip()


class FakeLLMClient:
    """Deterministic in-memory LLM stub for fast offline unit tests without Ollama."""

    def __init__(self, canned_response: str = "Grounded synthesis summary.", model_label: str = "fake-llm") -> None:
        self.canned_response = canned_response
        self.model_label = model_label
        self.calls: list[tuple[str, str]] = []

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        self.calls.append((system_prompt, user_prompt))
        return self.canned_response
