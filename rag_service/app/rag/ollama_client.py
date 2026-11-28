"""Ollama client for the LOCAL Ollama server (httpx imported lazily)."""

from typing import Optional

from rag_service.app.config import Settings, get_settings, is_allowed_ollama_url
from rag_service.app.rag.llm import LLMClient


class OllamaClient(LLMClient):
    def __init__(
        self,
        base_url: str,
        model_tag: Optional[str] = None,
        timeout: Optional[float] = None,
        settings: Optional[Settings] = None,
    ):
        settings = settings if settings is not None else get_settings()
        if not is_allowed_ollama_url(settings, base_url):
            raise ValueError(
                "Ollama base URL must target a local or allow-listed host "
                "(no external AI services at runtime)"
            )
        self._base_url = base_url.rstrip("/")
        self._model_tag = model_tag if model_tag is not None else settings.LLM_OLLAMA_TAG
        self._timeout = float(timeout if timeout is not None else settings.LLM_TIMEOUT_S)

    @property
    def model_name(self) -> str:
        return self._model_tag

    def _generate(
        self, prompt: str, temperature: float, max_tokens: Optional[int] = None
    ) -> str:
        import httpx

        options = {"temperature": temperature}
        if max_tokens is not None:
            options["num_predict"] = max_tokens
        payload = {
            "model": self._model_tag,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": options,
        }
        response = httpx.post(
            f"{self._base_url}/api/generate", json=payload, timeout=self._timeout
        )
        response.raise_for_status()
        return response.json()["response"]
