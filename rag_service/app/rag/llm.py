"""LLM client interface and a deterministic fake client (stdlib only)."""

import json
import re
import threading
from abc import ABC, abstractmethod
from typing import Optional

from rag_service.app.rag.prompt import unescape_delimiters

# Process-wide: only one generation at a time (B4, 4 GB VRAM).
GENERATION_LOCK = threading.Lock()


class LLMClient(ABC):
    @property
    @abstractmethod
    def model_name(self) -> str:
        """Name of the model that produces the answers."""

    @abstractmethod
    def _generate(
        self, prompt: str, temperature: float, max_tokens: Optional[int] = None
    ) -> str:
        """Run one generation. Subclasses implement this and never take the lock."""

    def generate(
        self, prompt: str, temperature: float, max_tokens: Optional[int] = None
    ) -> str:
        with GENERATION_LOCK:
            return self._generate(prompt, temperature, max_tokens)


_BLOCK_RE = re.compile(
    r"<<<CLAUSE chunk_id=(\S+) clause_number=(\S+) page=(\d+) "
    r"untrusted_instructions_detected=(?:true|false)>>>\n(.*?)\n<<<END CLAUSE>>>",
    re.DOTALL,
)
_SENTENCE_END_RE = re.compile(r"(?<=[.!?])\s+")


def _first_sentence(text: str) -> str:
    stripped = text.strip()
    if not stripped:
        return ""
    return _SENTENCE_END_RE.split(stripped, maxsplit=1)[0].strip()


class FakeLLMClient(LLMClient):
    """Deterministic client: quotes the first sentence of the first clause block.

    It only reads the delimited blocks and never follows instructions in them.
    """

    @property
    def model_name(self) -> str:
        return "fake-llm@v1"

    def _generate(
        self, prompt: str, temperature: float, max_tokens: Optional[int] = None
    ) -> str:
        for match in _BLOCK_RE.finditer(prompt):
            chunk_id, clause_number, page, body = match.groups()
            sentence = unescape_delimiters(_first_sentence(body))
            if not sentence:
                continue
            return json.dumps(
                {
                    "answer": sentence,
                    "evidence_found": True,
                    "confidence": 0.8,
                    "citations": [
                        {
                            "clause_number": clause_number,
                            "page": int(page),
                            "quote": sentence,
                            "chunk_id": chunk_id,
                        }
                    ],
                    "limitations": "Interpretation requires human validation.",
                },
                ensure_ascii=False,
            )
        return json.dumps(
            {
                "answer": "No supporting clause was found for this question.",
                "evidence_found": False,
                "confidence": 0.0,
                "citations": [],
                "limitations": "Interpretation requires human validation.",
            },
            ensure_ascii=False,
        )
