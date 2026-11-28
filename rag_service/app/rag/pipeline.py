"""Grounded answer pipeline: retrieve, prompt, validate, verify citations (B5.5, B4, B9).

Invalid LLM output is repaired locally once, then re-asked a bounded number of
times, and finally raises ``RagError``. Unvalidated data is never returned.
"""

import argparse
import json
import logging
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

from pydantic import ValidationError

from rag_service.app import config
from rag_service.app.api.schemas import AskResponse, ModelInfo
from rag_service.app.config import Settings, get_settings
from rag_service.app.rag.citations import enforce_grounding
from rag_service.app.rag.llm import FakeLLMClient, LLMClient
from rag_service.app.rag.prompt import build_prompt

logger = logging.getLogger(__name__)

LIMITATIONS = "Interpretation requires human validation."
NOT_FOUND_ANSWER = "No supporting clause was found for this question."

_FENCE_RE = re.compile(r"^\s*```[A-Za-z0-9_-]*\s*\n?(.*?)\n?\s*```\s*$", re.DOTALL)


class RagError(Exception):
    """Raised when the LLM never produced a valid answer."""


def _strip_fences(text: str) -> str:
    match = _FENCE_RE.match(text)
    return match.group(1) if match else text


def _first_balanced_object(text: str) -> Optional[str]:
    """Return the first balanced {...} substring (string-literal aware), or None."""
    start = text.find("{")
    while start != -1:
        depth = 0
        in_string = False
        escaped = False
        for i in range(start, len(text)):
            ch = text[i]
            if in_string:
                if escaped:
                    escaped = False
                elif ch == "\\":
                    escaped = True
                elif ch == '"':
                    in_string = False
                continue
            if ch == '"':
                in_string = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    return text[start : i + 1]
        start = text.find("{", start + 1)
    return None


def _load_object(raw: str) -> Optional[Dict[str, Any]]:
    try:
        data = json.loads(raw)
    except (ValueError, TypeError):
        return None
    return data if isinstance(data, dict) else None


def _validate(
    raw: str, contract_id: str, question: str, model_info: ModelInfo
) -> Optional[AskResponse]:
    """Parse and validate one LLM reply, with one local repair. None if invalid."""
    candidates = [raw]
    stripped = _strip_fences(raw)
    balanced = _first_balanced_object(stripped)
    for extra in (stripped, balanced):
        if extra is not None and extra not in candidates:
            candidates.append(extra)
    for candidate in candidates:
        data = _load_object(candidate)
        if data is None:
            continue
        data = dict(data)
        data["contract_id"] = contract_id
        data["question"] = question
        data["model_info"] = model_info.model_dump()
        data["limitations"] = LIMITATIONS
        try:
            return AskResponse.model_validate(data)
        except ValidationError:
            continue
    return None


class RagPipeline:
    def __init__(self, retriever: Any, llm: LLMClient, settings: Settings) -> None:
        self.retriever = retriever
        self.llm = llm
        self.settings = settings

    def _model_info(self) -> ModelInfo:
        return ModelInfo(
            **config.model_info(
                self.settings, self.retriever.embedder.model_name, self.llm.model_name
            )
        )

    def _not_found(
        self, contract_id: str, question: str, model_info: ModelInfo
    ) -> AskResponse:
        return AskResponse(
            contract_id=contract_id,
            question=question,
            answer=NOT_FOUND_ANSWER,
            evidence_found=False,
            confidence=0.0,
            citations=[],
            limitations=LIMITATIONS,
            model_info=model_info,
        )

    def _log(self, response: AskResponse) -> None:
        logger.info(
            "answer model_fingerprint=%s contract_id=%s evidence_found=%s clauses=%s",
            config.model_fingerprint(self.settings, self.retriever.embedder.model_name),
            response.contract_id,
            response.evidence_found,
            [c.clause_number for c in response.citations],
        )

    def answer(
        self, contract_id: str, question: str, top_k: Optional[int] = None
    ) -> AskResponse:
        settings = self.settings
        model_info = self._model_info()
        chunks, evidence_found = self.retriever.search(
            contract_id, question, top_k=top_k, mode="hybrid"
        )
        if not evidence_found or not chunks:
            response = self._not_found(contract_id, question, model_info)
            self._log(response)
            return response

        used = list(chunks)[: max(0, settings.LLM_MAX_CONTEXT_CHUNKS)]
        prompt = build_prompt(question, used, settings.LLM_MAX_CONTEXT_CHUNKS)
        attempts = 1 + max(0, settings.LLM_MAX_RETRIES)
        parsed: Optional[AskResponse] = None
        for _ in range(attempts):
            raw = self.llm.generate(prompt, temperature=settings.LLM_TEMPERATURE)
            parsed = _validate(raw, contract_id, question, model_info)
            if parsed is not None:
                break
        if parsed is None:
            raise RagError(
                f"LLM returned no valid answer after {attempts} attempt(s)"
            )

        by_id = {c.chunk_id: c for c in used}
        verified, grounded = enforce_grounding(
            parsed.citations,
            {c.chunk_id: c.text for c in used},
            {c.chunk_id: (c.page, c.page_end) for c in used},
            {c.chunk_id: c.clause_number for c in used},
        )
        if not grounded or not parsed.evidence_found:
            response = self._not_found(contract_id, question, model_info)
            self._log(response)
            return response

        citations = []
        for citation in verified:
            score = by_id[citation.chunk_id].final_score
            citations.append(citation.model_copy(update={"final_score": score}))
        best = max(c.final_score for c in citations if c.final_score is not None)
        response = AskResponse(
            contract_id=contract_id,
            question=question,
            answer=parsed.answer,
            evidence_found=True,
            confidence=min(parsed.confidence, best),
            citations=citations,
            limitations=LIMITATIONS,
            model_info=model_info,
        )
        self._log(response)
        return response


def build_pipeline(settings: Settings, retriever: Any, llm: LLMClient) -> RagPipeline:
    return RagPipeline(retriever, llm, settings)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m rag_service.app.rag.pipeline",
        description="Index a sample contract and answer a question about it.",
    )
    parser.add_argument("sample_file_name")
    parser.add_argument("--question", required=True)
    parser.add_argument("--llm", choices=("fake", "ollama"), default="fake")
    parser.add_argument("--output", default=None)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2

    from rag_service.app.embeddings.fake import FakeEmbedder
    from rag_service.app.indexing import run_ingestion
    from rag_service.app.ingestion.loader import (
        SampleSource,
        load_manifest,
        resolve_sample_path,
    )
    from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
    from rag_service.app.retrieval.hybrid import HybridRetriever
    from rag_service.app.retrieval.vector_store import InMemoryVectorStore

    settings = get_settings()
    try:
        path = resolve_sample_path(settings.SAMPLES_DIR, args.sample_file_name)
        entries = [e for e in load_manifest(settings.SAMPLES_DIR) if e["file"] == path.name]
        entry = entries[0] if entries else {}
        contract_id = entry.get("contract_id") or path.stem.upper().replace("_", "-")
        embedder = FakeEmbedder()
        vector_store = InMemoryVectorStore()
        fulltext_index = InMemoryFullTextIndex(settings)
        run_ingestion(
            contract_id,
            entry.get("supplier_id"),
            SampleSource(settings.SAMPLES_DIR, path.name),
            embedder,
            vector_store,
            fulltext_index,
            settings,
            language=entry.get("language"),
        )
        if args.llm == "ollama":
            from rag_service.app.rag.ollama_client import OllamaClient

            llm: LLMClient = OllamaClient(settings.OLLAMA_BASE_URL, settings=settings)
        else:
            llm = FakeLLMClient()
        retriever = HybridRetriever(embedder, vector_store, fulltext_index, settings)
        response = build_pipeline(settings, retriever, llm).answer(
            contract_id, args.question
        )
    except (ValueError, OSError, ImportError, RuntimeError, RagError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:  # e.g. Ollama server unreachable (httpx errors)
        print(f"error: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2

    payload = json.dumps(response.model_dump(), ensure_ascii=False, indent=2)
    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload + "\n", encoding="utf-8")
    else:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
