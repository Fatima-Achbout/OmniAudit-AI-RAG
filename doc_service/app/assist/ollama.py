"""Client of the local Ollama server: one prompt in, one JSON object out.

Only a server on the local machine or the compose network is accepted (no external AI service
at run time, as in ``rag_service``). The prompt and the answer are never logged.
"""

import json
from typing import Any
from urllib.parse import urlsplit

import httpx

LOCAL_HOSTS = ("localhost", "127.0.0.1", "::1", "ollama")
"""Hosts accepted for the Ollama URL: this machine, or the ``ollama`` service of the compose."""


class ModelError(Exception):
    """The model could not answer (server unreachable, model missing, timeout, no JSON). The
    message names the cause, never the prompt or the answer."""


def check_local_url(url: str) -> str:
    """The URL without trailing slash; ``ValueError`` unless http(s) to a local host."""
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or parts.hostname not in LOCAL_HOSTS:
        raise ValueError(f"the Ollama URL must be http(s) on {', '.join(LOCAL_HOSTS)}, got {url!r}")
    if parts.path not in ("", "/") or parts.query or parts.fragment:
        raise ValueError(f"the Ollama URL must have no path, got {url!r}")
    return url.rstrip("/")


class OllamaClient:
    def __init__(self, base_url: str, model: str, timeout_s: float) -> None:
        self.base_url = check_local_url(base_url)
        self.model = model
        self.timeout_s = timeout_s

    def generate_json(self, prompt: str, schema: dict[str, Any]) -> dict[str, Any]:
        """The model's answer to ``prompt``, constrained to the JSON ``schema``. Deterministic
        settings: temperature 0, fixed seed."""
        payload = {
            "model": self.model,
            "stream": False,
            "format": schema,
            "messages": [{"role": "user", "content": prompt}],
            "options": {"temperature": 0, "seed": 1, "num_ctx": 8192, "num_predict": 768},
        }
        try:
            response = httpx.post(f"{self.base_url}/api/chat", json=payload, timeout=self.timeout_s)
        except httpx.TimeoutException:
            raise ModelError(f"no answer from {self.model} within {self.timeout_s:g} s") from None
        except httpx.HTTPError as exc:
            raise ModelError(f"Ollama unreachable: {type(exc).__name__}") from None
        if response.status_code != 200:
            raise ModelError(f"Ollama answered HTTP {response.status_code} for {self.model}")
        try:
            content = response.json()["message"]["content"]
            answer = json.loads(content)
        except (ValueError, KeyError, TypeError):
            raise ModelError(f"{self.model} did not answer with JSON") from None
        if not isinstance(answer, dict):
            raise ModelError(f"{self.model} did not answer with a JSON object")
        return answer
