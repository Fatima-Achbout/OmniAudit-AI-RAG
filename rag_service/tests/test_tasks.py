import shutil
import subprocess
import sys

import pytest

from rag_service.app import components as comp
from rag_service.app.api.schemas import IngestRequest
from rag_service.app.components import (
    build_local_components,
    build_production_components,
    get_components,
    make_source,
    reset_components,
    set_components,
)
from rag_service.app.ingestion.loader import SampleSource
from rag_service.app.tasks.celery_app import celery_app, eager_mode, make_celery
from rag_service.app.tasks.ingest import ingest_contract_task, submit_ingestion


@pytest.fixture(autouse=True)
def _isolated_components():
    reset_components()
    yield
    reset_components()


def _request(name="contract_fr_001.txt", **kw):
    return IngestRequest(source_type="sample", source_ref=name, **kw)


def test_submit_ingestion_eager_then_retrieve(settings_factory):
    c = build_local_components(settings_factory())
    set_components(c)
    with eager_mode():
        task_id, status, summary = submit_ingestion("CTR-FR-001", _request(supplier_id="SUP-1"))
    assert task_id and status == "SUCCESS"
    assert summary["chunks_indexed"] > 0 and summary["contract_id"] == "CTR-FR-001"
    hits, found = c.retriever.search("CTR-FR-001", "délai de paiement des factures")
    assert found is True
    assert any("payable" in h.text.lower() or "paiement" in h.text.lower() for h in hits)


def test_ingestion_twice_keeps_chunk_counts(settings_factory):
    c = build_local_components(settings_factory())
    set_components(c)
    with eager_mode():
        _, _, first = submit_ingestion("CTR-FR-001", _request())
        _, _, second = submit_ingestion("CTR-FR-001", _request())
    n = first["chunks_indexed"]
    assert second["chunks_indexed"] == n
    assert len(c.vector_store.get_clauses("CTR-FR-001")) == n
    ft_count = sum(1 for k in c.fulltext_index._chunks.values() if k.contract_id == "CTR-FR-001")
    assert ft_count == n


@pytest.mark.parametrize("ref", ["../project.txt", "..\\x.txt", "/etc/passwd", "a/b.txt"])
def test_traversal_rejected_before_file_access(settings_factory, monkeypatch, ref):
    set_components(build_local_components(settings_factory()))

    def boom(*a, **k):
        raise AssertionError("file accessed")

    monkeypatch.setattr(SampleSource, "load", boom)
    request = IngestRequest.model_construct(
        source_type="sample", source_ref=ref, supplier_id=None, language=None
    )
    with eager_mode():
        with pytest.raises(ValueError):
            submit_ingestion("CTR-X", request)
    with pytest.raises(ValueError):
        make_source("sample", ref, settings_factory())


def test_components_settings_are_used(settings_factory, samples_dir, tmp_path):
    shutil.copy(samples_dir / "contract_fr_001.txt", tmp_path / "renamed_copy.txt")
    c = build_local_components(settings_factory(SAMPLES_DIR=tmp_path))
    set_components(c)
    with eager_mode():
        _, status, summary = submit_ingestion("CTR-TMP", _request("renamed_copy.txt"))
    assert status == "SUCCESS" and summary["chunks_indexed"] > 0
    assert c.vector_store.has_contract("CTR-TMP")


def test_eager_mode_restores_conf():
    before = (celery_app.conf.task_always_eager, celery_app.conf.task_eager_propagates)
    broker, backend = celery_app.conf.broker_url, celery_app.conf.result_backend
    with eager_mode() as app:
        assert app is celery_app
        assert celery_app.conf.task_always_eager is True
        assert celery_app.conf.task_eager_propagates is True
    assert (celery_app.conf.task_always_eager, celery_app.conf.task_eager_propagates) == before
    assert (celery_app.conf.broker_url, celery_app.conf.result_backend) == (broker, backend)


def test_eager_mode_restores_on_error():
    before = celery_app.conf.task_always_eager
    with pytest.raises(RuntimeError):
        with eager_mode():
            raise RuntimeError("x")
    assert celery_app.conf.task_always_eager == before


def test_make_celery_uses_settings(settings_factory):
    app = make_celery(
        settings_factory(
            CELERY_BROKER_URL="memory://", CELERY_RESULT_BACKEND="cache+memory://",
            CELERY_TASK_ALWAYS_EAGER="true",
        )
    )
    assert app.conf.task_always_eager is True
    assert app.conf.broker_url == "memory://"
    assert make_celery(settings_factory(CELERY_TASK_ALWAYS_EAGER="false")).conf.task_always_eager is False


def test_task_registered_on_module_app():
    assert ingest_contract_task.app is celery_app
    assert ingest_contract_task.name in celery_app.tasks


def test_make_source_minio_without_importing_minio(settings_factory, monkeypatch):
    monkeypatch.setitem(sys.modules, "minio", None)
    from rag_service.app.ingestion.minio_source import MinioSource

    source = make_source("minio", "folder/c.pdf", settings_factory())
    assert isinstance(source, MinioSource)


def test_make_source_unknown_type(settings_factory):
    with pytest.raises(ValueError):
        make_source("ftp", "x", settings_factory())


def test_modules_import_without_redis(repo_root):
    code = (
        "import sys; sys.modules['redis'] = None; "
        "import rag_service.app.tasks.celery_app, rag_service.app.tasks.ingest"
    )
    proc = subprocess.run(
        [sys.executable, "-c", code], cwd=str(repo_root), capture_output=True, text=True
    )
    assert proc.returncode == 0, proc.stderr


def test_build_production_components_is_lazy(settings_factory, monkeypatch):
    for mod in ("fastembed", "psycopg", "httpx"):
        monkeypatch.setitem(sys.modules, mod, None)
    c = build_production_components(settings_factory(RAG_PROFILE="production"))
    assert type(c.embedder).__name__ == "FastEmbedEmbedder"
    assert type(c.vector_store).__name__ == "PgVectorStore"
    assert type(c.fulltext_index).__name__ == "PgFullTextIndex"
    assert type(c.llm).__name__ == "OllamaClient"
    assert c.pipeline.retriever is c.retriever and c.analyzer.retriever is c.retriever


def test_get_set_reset_components(settings_factory):
    s = settings_factory()
    first = get_components(s)
    assert get_components() is first
    custom = build_local_components(s)
    set_components(custom)
    assert get_components() is custom
    reset_components()
    assert get_components(s) is not custom


def test_get_components_uses_profile(settings_factory, monkeypatch):
    seen = []
    monkeypatch.setattr(comp, "build_production_components", lambda s: seen.append(s) or "prod")
    assert get_components(settings_factory(RAG_PROFILE="production")) == "prod"
    assert len(seen) == 1



