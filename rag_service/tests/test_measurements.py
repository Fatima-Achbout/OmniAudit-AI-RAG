import json
import types

import pytest

from rag_service.app.config import Settings
from rag_service.eval import measure_latency, measure_resources, run_eval

MB = 1024 * 1024


class FakeConnectError(Exception):
    pass


class FakeResponse:
    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


def install_httpx(monkeypatch, routes=None, error=None):
    """Replace httpx with a fake whose GET serves ``routes`` (path -> payload)."""
    calls = []

    def get(url, timeout=None):
        calls.append(url)
        if error is not None:
            raise error
        for path, payload in (routes or {}).items():
            if url.endswith(path):
                return FakeResponse(payload)
        raise FakeConnectError(f"no route for {url}")

    module = types.SimpleNamespace(get=get, ConnectError=FakeConnectError)
    monkeypatch.setitem(__import__("sys").modules, "httpx", module)
    return calls


@pytest.fixture(scope="module")
def local_setup():
    settings = Settings.from_env({})
    gold = run_eval.load_gold()[:6]
    retriever = run_eval.build_local_retriever(settings)
    pipeline = run_eval.build_local_pipeline(settings, retriever)
    return settings, gold, retriever, pipeline


# ---------------------------------------------------------------- latency


@pytest.mark.parametrize("mode", ["vector", "keyword", "hybrid"])
def test_retrieval_latency_percentiles(local_setup, mode):
    _, gold, retriever, _ = local_setup
    result = measure_latency.measure_retrieval_latency(retriever, gold, mode, repeats=2)
    assert result["samples"] == 2 * len(gold)
    assert 0 <= result["p50_ms"] <= result["p95_ms"] <= result["max_ms"]
    assert 0 <= result["mean_ms"] <= result["max_ms"]
    assert result["mode"] == mode
    assert "model_fingerprint" in result["config"]
    assert result["config"]["profile"] == "local"


def test_end_to_end_latency(local_setup):
    _, gold, _, pipeline = local_setup
    result = measure_latency.measure_end_to_end_latency(pipeline, gold)
    assert result["samples"] == len(gold)
    assert 0 <= result["p50_ms"] <= result["p95_ms"] <= result["max_ms"]
    assert result["config"]["model_fingerprint"].startswith("embedding=")


def test_latency_empty_gold_is_not_measured(local_setup):
    _, _, retriever, _ = local_setup
    result = measure_latency.measure_retrieval_latency(retriever, [], "hybrid")
    assert result["status"] == "not_measured"
    assert result["reason"]
    assert result["samples"] == 0


def test_summarize_single_sample():
    summary = measure_latency._summarize([4.0])
    assert summary["p50_ms"] == summary["p95_ms"] == summary["max_ms"] == 4.0
    assert summary["samples"] == 1


def test_main_local_labels_fake_components(tmp_path):
    assert measure_latency.main(["--profile", "local", "--output-dir", str(tmp_path)]) == 0
    data = json.loads((tmp_path / "latency.json").read_text(encoding="utf-8"))
    assert data["label"] == "fake components (pipeline overhead only)"
    assert set(data["retrieval"]) == {"vector", "keyword", "hybrid"}
    assert data["end_to_end"]["samples"] > 0


def test_main_production_without_ollama_is_not_measured(tmp_path, monkeypatch):
    install_httpx(monkeypatch, error=FakeConnectError("refused"))
    assert measure_latency.main(["--profile", "production", "--output-dir", str(tmp_path)]) == 0
    data = json.loads((tmp_path / "latency.json").read_text(encoding="utf-8"))
    assert data["status"] == "not_measured"
    assert "Ollama" in data["reason"]
    assert "retrieval" not in data


def test_production_missing_llm_is_not_measured(monkeypatch):
    install_httpx(monkeypatch, routes={"/api/tags": {"models": [{"name": "other:1b"}]}})
    reason = measure_latency._production_unavailable_reason(Settings.from_env({}))
    assert "not installed" in reason


# -------------------------------------------------------------- resources


def test_rss_and_vram_not_measured_without_packages(monkeypatch):
    import sys

    monkeypatch.setitem(sys.modules, "psutil", None)
    monkeypatch.setitem(sys.modules, "pynvml", None)
    rss = measure_resources.process_rss_mb()
    vram = measure_resources.gpu_vram_mb()
    assert rss["status"] == "not_measured"
    assert rss["value_mb"] == "not_measured"
    assert "psutil" in rss["reason"]
    assert vram["status"] == "not_measured"
    assert vram["used_mb"] == vram["total_mb"] == "not_measured"
    assert "pynvml" in vram["reason"]


def test_rss_measured_with_psutil():
    pytest.importorskip("psutil")
    rss = measure_resources.process_rss_mb()
    assert rss["status"] == "measured"
    assert rss["value_mb"] > 0


def test_gpu_vram_with_fake_pynvml(monkeypatch):
    import sys

    nvml = types.SimpleNamespace(
        nvmlInit=lambda: None,
        nvmlShutdown=lambda: None,
        nvmlDeviceGetCount=lambda: 1,
        nvmlDeviceGetHandleByIndex=lambda i: i,
        nvmlDeviceGetMemoryInfo=lambda h: types.SimpleNamespace(used=512 * MB, total=4096 * MB),
    )
    monkeypatch.setitem(sys.modules, "pynvml", nvml)
    vram = measure_resources.gpu_vram_mb()
    assert vram == {"status": "measured", "used_mb": 512.0, "total_mb": 4096.0}


def test_gpu_vram_without_device(monkeypatch):
    import sys

    def fail():
        raise RuntimeError("NVML Shared Library Not Found")

    monkeypatch.setitem(sys.modules, "pynvml", types.SimpleNamespace(nvmlInit=fail))
    vram = measure_resources.gpu_vram_mb()
    assert vram["status"] == "not_measured"
    assert vram["reason"]


def test_ollama_memory_unreachable(monkeypatch):
    install_httpx(monkeypatch, error=FakeConnectError("refused"))
    result = measure_resources.ollama_model_memory("http://localhost:11434", "phi3.5")
    assert result["status"] == "not_measured"
    assert result["size_mb"] == result["size_vram_mb"] == "not_measured"
    assert "not reachable" in result["reason"]


def test_ollama_memory_converts_bytes_to_mb(monkeypatch):
    payload = {
        "models": [
            {"name": "other:1b", "size": 1 * MB, "size_vram": 1 * MB},
            {"name": "phi3.5:latest", "size": 2560 * MB, "size_vram": 2048 * MB},
        ]
    }
    calls = install_httpx(monkeypatch, routes={"/api/ps": payload})
    result = measure_resources.ollama_model_memory("http://localhost:11434/", "phi3.5")
    assert result["status"] == "measured"
    assert result["size_mb"] == 2560.0
    assert result["size_vram_mb"] == 2048.0
    assert calls == ["http://localhost:11434/api/ps"]


def test_ollama_memory_model_not_loaded(monkeypatch):
    install_httpx(monkeypatch, routes={"/api/ps": {"models": []}})
    result = measure_resources.ollama_model_memory("http://localhost:11434", "phi3.5")
    assert result["status"] == "not_measured"
    assert "not loaded" in result["reason"]


def test_ollama_memory_public_url_refused_and_service_host_accepted(monkeypatch):
    calls = install_httpx(
        monkeypatch,
        routes={"/api/ps": {"models": [{"name": "phi3.5", "size": MB, "size_vram": MB}]}},
    )
    refused = measure_resources.ollama_model_memory("https://api.example.com", "phi3.5")
    assert refused["status"] == "not_measured"
    assert "refused" in refused["reason"]
    assert calls == []  # no request was made to the public host

    accepted = measure_resources.ollama_model_memory("http://ollama:11434", "phi3.5")
    assert accepted["status"] == "measured"
    assert calls == ["http://ollama:11434/api/ps"]


def test_measure_llm_path_unreachable_does_not_generate(monkeypatch):
    install_httpx(monkeypatch, error=FakeConnectError("refused"))
    result = measure_resources.measure_llm_path(Settings.from_env({}))
    assert result["status"] == "not_measured"
    assert result["after"] == "not_measured"
    assert result["reason"]
    assert result["before"]["ollama_model"]["status"] == "not_measured"


def test_measure_llm_path_before_and_after_generation(monkeypatch):
    ps = {"models": [{"name": "phi3.5:latest", "size": 3 * MB, "size_vram": 2 * MB}]}
    install_httpx(
        monkeypatch,
        routes={"/api/tags": {"models": [{"name": "phi3.5:latest"}]}, "/api/ps": ps},
    )

    class RecordingClient:
        prompts = []

        def generate(self, prompt, temperature, max_tokens=None):
            self.prompts.append(prompt)
            return "{}"

    client = RecordingClient()
    result = measure_resources.measure_llm_path(Settings.from_env({}), client=client)
    assert result["status"] == "measured"
    assert len(client.prompts) == 1
    assert result["before"]["ollama_model"]["size_vram_mb"] == 2.0
    assert result["after"]["ollama_model"]["size_mb"] == 3.0


def test_measure_llm_path_generation_failure(monkeypatch):
    install_httpx(monkeypatch, routes={"/api/tags": {"models": [{"name": "phi3.5"}]}})

    class FailingClient:
        def generate(self, prompt, temperature, max_tokens=None):
            raise RuntimeError("boom")

    result = measure_resources.measure_llm_path(Settings.from_env({}), client=FailingClient())
    assert result["status"] == "not_measured"
    assert "boom" in result["reason"]


def test_resources_main_writes_json(tmp_path, monkeypatch):
    install_httpx(monkeypatch, error=FakeConnectError("refused"))
    assert measure_resources.main(["--output-dir", str(tmp_path)]) == 0
    data = json.loads((tmp_path / "resources.json").read_text(encoding="utf-8"))
    assert {"process_rss", "gpu_vram", "llm_path", "config"} <= set(data)
    assert data["llm_path"]["status"] == "not_measured"
