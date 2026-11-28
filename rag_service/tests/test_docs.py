"""Documentation checks (T-030): required files, keywords, sections and the OpenAPI export."""

import importlib.util
import json
import re
from pathlib import Path

import pytest

SIX_PATHS = (
    "/contracts/{contract_id}/ingest",
    "/contracts/{contract_id}/clauses",
    "/contracts/{contract_id}/search",
    "/contracts/{contract_id}/ask",
    "/contracts/{contract_id}/analyze",
    "/contracts/{contract_id}/index",
)
# A number followed by a unit: forbidden in the table rows of the Latency and Memory sections.
_MEASURE_RE = re.compile(r"\d\s*(?:ms|MB|GB)\b", re.IGNORECASE)


@pytest.fixture
def docs_dir(repo_root) -> Path:
    return repo_root / "rag_service" / "docs"


@pytest.fixture
def export_module(docs_dir):
    spec = importlib.util.spec_from_file_location("export_openapi", docs_dir / "export_openapi.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _section(text: str, heading: str) -> str:
    """Body of the '## <heading>' section, up to the next '## ' heading."""
    lines = text.splitlines()
    start = next(
        (i for i, line in enumerate(lines) if line.strip() == f"## {heading}"), None
    )
    assert start is not None, f"missing section '## {heading}'"
    body = []
    for line in lines[start + 1 :]:
        if line.startswith("## "):
            break
        body.append(line)
    return "\n".join(body)


# ------------------------------------------------------------------ usage guide


def test_usage_guide_mentions_all_six_paths_and_commands(docs_dir):
    text = _read(docs_dir / "usage_guide.md")
    for path in SIX_PATHS:
        assert path in text, path
    for keyword in (
        "uvicorn rag_service.app.main:app",
        "--concurrency=1",
        "--pool=solo",
        "GENERATION_LOCK",
        "RAG_PROFILE",
        "EMBEDDING_CACHE_DIR",
        "schema.sql",
        "requirements-optional.txt",
        "pytest",
        "-m integration",
        "not integration",
        "/clauses",
    ):
        assert keyword in text, keyword


def test_usage_guide_documents_clauses_as_indexed_chunks(docs_dir):
    text = _read(docs_dir / "usage_guide.md")
    assert "indexed chunks" in text


# ------------------------------------------------------------------ evaluation report


def test_evaluation_report_keywords(docs_dir):
    text = _read(docs_dir / "evaluation_report.md")
    for keyword in (
        "NOT MEASURED",
        "Recall@K",
        "Precision@K",
        "MRR",
        "citation accuracy",
        "hybrid_ge_best_single",
        "answer_evidence_accuracy",
        "expected_evidence_found",
        "expected_answer_evidence_found",
        "regression check",
        "provisional",
        "evaluate_answers",
    ):
        assert keyword in text, keyword


def test_evaluation_report_sections(docs_dir):
    text = _read(docs_dir / "evaluation_report.md")
    headings = {line.strip() for line in text.splitlines() if line.startswith("## ")}
    for heading in ("## Reference hardware", "## Latency", "## Memory"):
        assert heading in headings, heading
    hardware = _section(text, "Reference hardware")
    assert "4 GB" in hardware and "16 GB" in hardware


@pytest.mark.parametrize("heading", ["Latency", "Memory"])
def test_latency_and_memory_tables_have_no_measured_values(docs_dir, heading):
    section = _section(_read(docs_dir / "evaluation_report.md"), heading)
    rows = [line for line in section.splitlines() if line.lstrip().startswith("|")]
    assert len(rows) >= 3, "the section must contain a table"
    for row in rows:
        assert not _MEASURE_RE.search(row), row
    assert any("NOT MEASURED" in row for row in rows)


def test_measure_regex_detects_values():
    assert _MEASURE_RE.search("| retrieval | 12 ms |")
    assert _MEASURE_RE.search("| GPU | 3.5GB |")
    assert _MEASURE_RE.search("| RAM | 512 MB |")
    assert not _MEASURE_RE.search("| p50 (ms) | NOT MEASURED - run rag_service/eval/measure_latency.py |")


def test_fake_results_are_labeled_as_pipeline_checks(docs_dir):
    text = _read(docs_dir / "evaluation_report.md")
    assert "not model results" in text
    assert "pipeline check" in text


# ------------------------------------------------------------------ known limitations


def test_known_limitations_keywords(docs_dir):
    text = _read(docs_dir / "known_limitations.md")
    for keyword in (
        "offline",
        "4 GB",
        "4-bit",
        "arithmetic",
        "prompt-injection",
        "Arabic",
        "OCR",
        "human validation",
        "integration tests",
    ):
        assert keyword in text, keyword


# ------------------------------------------------------------------ sprint note


def test_sprint5_note_sections(docs_dir):
    text = _read(docs_dir / "sprints" / "sprint5.md")
    headings = {line.strip() for line in text.splitlines() if line.startswith("## ")}
    for heading in ("## Delivered", "## Demo", "## Limitations"):
        assert heading in headings, heading
    demo = _section(text, "Demo")
    for command in (
        "uvicorn rag_service.app.main:app",
        "rag_service.eval.run_eval",
        "rag_service.eval.measure_latency",
        "pytest",
    ):
        assert command in demo, command


# ------------------------------------------------------------------ OpenAPI export


def test_export_to_tmp_path_lists_six_paths(export_module, tmp_path):
    target = tmp_path / "nested" / "openapi.json"
    schema = export_module.export(target)
    assert set(SIX_PATHS) == set(schema["paths"])
    written = json.loads(target.read_text(encoding="utf-8"))
    assert written == schema


def test_committed_openapi_matches_export(export_module, docs_dir, tmp_path):
    committed = json.loads(_read(docs_dir / "openapi.json"))
    assert set(committed["paths"]) == set(SIX_PATHS)
    fresh = export_module.export(tmp_path / "openapi.json")
    assert set(committed["paths"]) == set(fresh["paths"])


def test_export_default_path_is_next_to_script(export_module, docs_dir, monkeypatch, tmp_path):
    written = []

    def fake_write_text(self, data, *args, **kwargs):
        written.append(Path(self))
        return len(data)

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(Path, "write_text", fake_write_text)
    schema = export_module.export()
    assert len(written) == 1
    assert written[0].resolve() == (docs_dir / "openapi.json").resolve()
    assert written[0].is_absolute()
    assert set(schema["paths"]) == set(SIX_PATHS)
    assert not (tmp_path / "openapi.json").exists()
