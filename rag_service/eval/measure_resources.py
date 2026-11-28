"""RAM / VRAM measurements for the local RAG stack (B4, B9).

Nothing is estimated or invented: every value that cannot be measured is the string
'not_measured' accompanied by a 'reason'. Optional packages (psutil, pynvml) and httpx
are imported lazily. The only network access is to the local Ollama server, and only
for URLs accepted by ``config.is_allowed_ollama_url``.
"""

import argparse
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from rag_service.app import config
from rag_service.app.config import Settings, get_settings
from rag_service.eval import run_eval

NOT_MEASURED = "not_measured"
RESULTS_FILE = "resources.json"
_MB = 1024.0 * 1024.0
_HTTP_TIMEOUT_S = 5.0
_PROBE_PROMPT = 'Reply with the JSON object {"ok": true} and nothing else.'
_PROBE_MAX_TOKENS = 16


def _not_measured(reason: str, **extra: Any) -> Dict[str, Any]:
    result: Dict[str, Any] = {"status": NOT_MEASURED, "reason": reason}
    result.update(extra)
    return result


def process_rss_mb() -> Dict[str, Any]:
    """Resident set size of this process in MB (needs psutil)."""
    try:
        import psutil
    except ImportError:
        return _not_measured("psutil is not installed", value_mb=NOT_MEASURED)
    try:
        rss = psutil.Process(os.getpid()).memory_info().rss
    except Exception as exc:  # psutil.Error and platform specific failures
        return _not_measured(f"psutil could not read RSS: {exc}", value_mb=NOT_MEASURED)
    return {"status": "measured", "value_mb": rss / _MB}


def gpu_vram_mb() -> Dict[str, Any]:
    """Used and total VRAM of GPU 0 in MB (needs pynvml / nvidia-ml-py and a GPU)."""
    empty = {"used_mb": NOT_MEASURED, "total_mb": NOT_MEASURED}
    try:
        import pynvml
    except ImportError:
        return _not_measured("pynvml (nvidia-ml-py) is not installed", **empty)
    initialized = False
    try:
        pynvml.nvmlInit()
        initialized = True
        if pynvml.nvmlDeviceGetCount() < 1:
            return _not_measured("no NVIDIA GPU detected", **empty)
        info = pynvml.nvmlDeviceGetMemoryInfo(pynvml.nvmlDeviceGetHandleByIndex(0))
        return {
            "status": "measured",
            "used_mb": info.used / _MB,
            "total_mb": info.total / _MB,
        }
    except Exception as exc:  # pynvml.NVMLError when no driver or no GPU
        return _not_measured(f"no usable NVIDIA GPU: {exc}", **empty)
    finally:
        if initialized:
            try:
                pynvml.nvmlShutdown()
            except Exception:
                pass


def _get_json(settings: Settings, base_url: str, path: str) -> Tuple[Optional[Any], str]:
    """GET <base_url><path> on an allowed local URL. Returns (json, '') or (None, reason)."""
    if not config.is_allowed_ollama_url(settings, base_url):
        return None, "Ollama base URL is not a local or allow-listed host (refused)"
    try:
        import httpx
    except ImportError:
        return None, "httpx is not installed"
    try:
        response = httpx.get(base_url.rstrip("/") + path, timeout=_HTTP_TIMEOUT_S)
        response.raise_for_status()
        return response.json(), ""
    except Exception as exc:  # connection refused, timeout, HTTP error, bad JSON
        return None, f"Ollama not reachable at {path}: {type(exc).__name__}: {exc}"


def ollama_models(base_url: str, settings: Optional[Settings] = None) -> Tuple[Optional[List[str]], str]:
    """Names of the models installed in the local Ollama (GET /api/tags)."""
    settings = settings if settings is not None else get_settings()
    data, reason = _get_json(settings, base_url, "/api/tags")
    if data is None:
        return None, reason
    try:
        return [str(m.get("name", "")) for m in data.get("models", [])], ""
    except (AttributeError, TypeError):
        return None, "unexpected /api/tags response"


def _tag_matches(entry: Dict[str, Any], model_tag: str) -> bool:
    for key in ("name", "model"):
        name = str(entry.get(key, ""))
        if name == model_tag or name == f"{model_tag}:latest":
            return True
    return False


def ollama_model_memory(
    base_url: str, model_tag: str, settings: Optional[Settings] = None
) -> Dict[str, Any]:
    """Size and VRAM share of a loaded Ollama model in MB (GET /api/ps, local only)."""
    settings = settings if settings is not None else get_settings()
    empty = {"size_mb": NOT_MEASURED, "size_vram_mb": NOT_MEASURED}
    data, reason = _get_json(settings, base_url, "/api/ps")
    if data is None:
        return _not_measured(reason, **empty)
    try:
        entries = [m for m in data.get("models", []) if isinstance(m, dict)]
    except AttributeError:
        return _not_measured("unexpected /api/ps response", **empty)
    for entry in entries:
        if _tag_matches(entry, model_tag):
            try:
                size = float(entry["size"])
                size_vram = float(entry["size_vram"])
            except (KeyError, TypeError, ValueError):
                return _not_measured("/api/ps entry has no size / size_vram", **empty)
            return {
                "status": "measured",
                "model": model_tag,
                "size_mb": size / _MB,
                "size_vram_mb": size_vram / _MB,
            }
    return _not_measured(f"model {model_tag!r} is not loaded in Ollama", **empty)


def _snapshot(settings: Settings) -> Dict[str, Any]:
    return {
        "process_rss": process_rss_mb(),
        "gpu_vram": gpu_vram_mb(),
        "ollama_model": ollama_model_memory(
            settings.OLLAMA_BASE_URL, settings.LLM_OLLAMA_TAG, settings
        ),
    }


def measure_llm_path(settings: Settings, client: Any = None) -> Dict[str, Any]:
    """RSS, VRAM and Ollama memory before and after one local generation.

    The generation only runs when the local Ollama is reachable and has the model.
    ``client`` is an optional LLMClient (defaults to an OllamaClient).
    """
    result: Dict[str, Any] = {
        "llm_tag": settings.LLM_OLLAMA_TAG,
        "llm_label": settings.LLM_LABEL,
        "profile": settings.RAG_PROFILE,
    }
    models, reason = ollama_models(settings.OLLAMA_BASE_URL, settings)
    if models is None:
        result.update(
            status=NOT_MEASURED, reason=reason, before=_snapshot(settings), after=NOT_MEASURED
        )
        return result
    tag = settings.LLM_OLLAMA_TAG
    if not any(name == tag or name == f"{tag}:latest" for name in models):
        result.update(
            status=NOT_MEASURED,
            reason=f"model {tag!r} is not installed in Ollama",
            before=_snapshot(settings),
            after=NOT_MEASURED,
        )
        return result

    before = _snapshot(settings)
    try:
        if client is None:
            from rag_service.app.rag.ollama_client import OllamaClient

            client = OllamaClient(settings.OLLAMA_BASE_URL, tag, settings=settings)
        client.generate(_PROBE_PROMPT, 0.0, _PROBE_MAX_TOKENS)
    except Exception as exc:  # generation failure must not hide the before values
        result.update(
            status=NOT_MEASURED,
            reason=f"generation failed: {type(exc).__name__}: {exc}",
            before=before,
            after=NOT_MEASURED,
        )
        return result
    result.update(status="measured", reason="", before=before, after=_snapshot(settings))
    return result


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m rag_service.eval.measure_resources",
        description="Measure process RAM, GPU VRAM and Ollama model memory (local only).",
    )
    parser.add_argument("--output-dir", default=None)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2

    settings = get_settings()
    try:
        payload = {
            "process_rss": process_rss_mb(),
            "gpu_vram": gpu_vram_mb(),
            "llm_path": measure_llm_path(settings),
            "config": {
                "profile": settings.RAG_PROFILE,
                "llm_ollama_tag": settings.LLM_OLLAMA_TAG,
                "retrieval_config": settings.RETRIEVAL_CONFIG_VERSION,
            },
        }
        out_dir = Path(args.output_dir) if args.output_dir else run_eval.RESULTS_DIR
        run_eval._write_json(out_dir / RESULTS_FILE, payload)
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"wrote {out_dir / RESULTS_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
