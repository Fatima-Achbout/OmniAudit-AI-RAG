"""Fixtures and helpers of the integration tests (B9).

Every test of this package is marked ``integration`` and is deselected by the default
run (``addopts = -m "not integration"`` in pytest.ini). Run them with
``python -m pytest rag_service/tests/integration -m integration`` against real services.

Environment variables (a test is skipped with a clear reason when one is unset):

* ``RAG_IT_MINIO_ENDPOINT`` / ``RAG_IT_MINIO_ACCESS_KEY`` / ``RAG_IT_MINIO_SECRET_KEY`` /
  ``RAG_IT_MINIO_BUCKET`` (optional ``RAG_IT_MINIO_SECURE=1`` for TLS)
* ``RAG_IT_REDIS_URL``  e.g. ``redis://localhost:6379/5``
* ``RAG_IT_PG_DSN``     PostgreSQL with the pgvector extension available
* ``RAG_IT_OLLAMA_URL`` e.g. ``http://localhost:11434``

Optional packages (minio, pymupdf, redis, psycopg, httpx, semantic_kernel) are imported
only inside fixtures and test functions, and reachability checks run there too, so the
module imports without any of them and each test is its own collected node.
"""

import dataclasses
import io
import os
import socket
import uuid
from contextlib import contextmanager
from typing import Dict, Iterator, List, Optional, Tuple

import pytest

from rag_service.app.config import Settings

_TCP_TIMEOUT_S = 3.0


def require_env(*names: str) -> Dict[str, str]:
    """Return the values of the given variables or skip the test naming the missing ones."""
    values = {name: os.environ.get(name, "").strip() for name in names}
    missing = [name for name, value in values.items() if not value]
    if missing:
        pytest.skip(
            "integration service not configured: set " + ", ".join(missing) + " to run this test"
        )
    return values


def require_tcp(host: str, port: int, label: str) -> None:
    """Skip the test when ``host:port`` does not accept a TCP connection."""
    try:
        with socket.create_connection((host, port), timeout=_TCP_TIMEOUT_S):
            return
    except OSError as exc:
        pytest.skip(f"{label} is unreachable at {host}:{port} ({type(exc).__name__})")


def split_endpoint(endpoint: str, default_port: int) -> Tuple[str, int]:
    host, sep, port = endpoint.rpartition(":")
    if sep and port.isdigit():
        return host, int(port)
    return endpoint, default_port


def make_settings(**overrides) -> Settings:
    """Settings with defaults only (ambient environment ignored) plus the given overrides."""
    return dataclasses.replace(Settings.from_env({}), **overrides)


# ------------------------------------------------------------------ MinIO


class MinioArea:
    """A MinIO bucket where the test objects live; everything uploaded is removed afterwards."""

    def __init__(self, client, env: Dict[str, str]) -> None:
        self.client = client
        self.endpoint = env["RAG_IT_MINIO_ENDPOINT"]
        self.access_key = env["RAG_IT_MINIO_ACCESS_KEY"]
        self.secret_key = env["RAG_IT_MINIO_SECRET_KEY"]
        self.bucket = env["RAG_IT_MINIO_BUCKET"]
        self.secure = env.get("RAG_IT_MINIO_SECURE", "").lower() in ("1", "true", "yes")
        self.prefix = f"it-{uuid.uuid4().hex[:12]}"
        self.keys: List[str] = []

    def put(self, name: str, data: bytes, content_type: str) -> str:
        """Upload ``data`` under a unique prefix and return the object key."""
        key = f"{self.prefix}/{name}"
        self.client.put_object(
            self.bucket, key, io.BytesIO(data), length=len(data), content_type=content_type
        )
        self.keys.append(key)
        return key

    def settings(self) -> Settings:
        return make_settings(
            MINIO_ENDPOINT=self.endpoint,
            MINIO_ACCESS_KEY=self.access_key,
            MINIO_SECRET_KEY=self.secret_key,
            MINIO_BUCKET=self.bucket,
            MINIO_SECURE=self.secure,
        )


@pytest.fixture
def minio_area() -> Iterator[MinioArea]:
    env = require_env(
        "RAG_IT_MINIO_ENDPOINT",
        "RAG_IT_MINIO_ACCESS_KEY",
        "RAG_IT_MINIO_SECRET_KEY",
        "RAG_IT_MINIO_BUCKET",
    )
    env["RAG_IT_MINIO_SECURE"] = os.environ.get("RAG_IT_MINIO_SECURE", "")
    minio = pytest.importorskip("minio")
    host, port = split_endpoint(env["RAG_IT_MINIO_ENDPOINT"], 9000)
    require_tcp(host, port, "MinIO")
    client = minio.Minio(
        env["RAG_IT_MINIO_ENDPOINT"],
        access_key=env["RAG_IT_MINIO_ACCESS_KEY"],
        secret_key=env["RAG_IT_MINIO_SECRET_KEY"],
        secure=env["RAG_IT_MINIO_SECURE"].lower() in ("1", "true", "yes"),
    )
    area = MinioArea(client, env)
    created_bucket = False
    if not client.bucket_exists(area.bucket):
        client.make_bucket(area.bucket)
        created_bucket = True
    try:
        yield area
    finally:
        for key in area.keys:
            try:
                client.remove_object(area.bucket, key)
            except Exception:  # cleanup must not hide the test outcome
                pass
        if created_bucket:
            try:
                client.remove_bucket(area.bucket)
            except Exception:
                pass


# ------------------------------------------------------------------ Redis / Celery

_CELERY_KEYS = (
    "task_always_eager",
    "task_eager_propagates",
    "broker_url",
    "broker_write_url",
    "result_backend",
)


@pytest.fixture
def redis_url() -> str:
    url = require_env("RAG_IT_REDIS_URL")["RAG_IT_REDIS_URL"]
    redis = pytest.importorskip("redis")
    try:
        redis.Redis.from_url(url, socket_connect_timeout=_TCP_TIMEOUT_S).ping()
    except (redis.exceptions.ConnectionError, redis.exceptions.TimeoutError) as exc:
        pytest.skip(f"Redis from RAG_IT_REDIS_URL is unreachable ({type(exc).__name__})")
    return url


@pytest.fixture
def celery_urls(redis_url: str) -> Tuple[str, str]:
    """(broker URL, result backend URL); both point at the Redis of RAG_IT_REDIS_URL."""
    return redis_url, redis_url


@pytest.fixture
def celery_real(celery_urls: Tuple[str, str]):
    """The production ``celery_app`` pointed at the real broker/backend and a private queue.

    Yields ``(celery_app, queue_name)``. The app configuration is restored afterwards.
    """
    from rag_service.app.tasks.celery_app import celery_app

    broker_url, backend_url = celery_urls
    conf = celery_app.conf
    amqp = celery_app.amqp
    previous = {key: conf.get(key) for key in _CELERY_KEYS}
    previous_pool = amqp._producer_pool
    previous_backend = (celery_app._backend_cache, getattr(celery_app._local, "backend", None))
    amqp._producer_pool = None
    celery_app._backend_cache = None
    celery_app._local.backend = None
    conf.task_always_eager = False
    conf.task_eager_propagates = False
    conf.broker_url = broker_url
    conf.broker_write_url = None
    conf.result_backend = backend_url
    try:
        yield celery_app, f"rag_it_{uuid.uuid4().hex[:12]}"
    finally:
        # Close and forget the pooled producers/connections created for the real broker;
        # kombu keeps them in a process-wide registry keyed by connection.
        from kombu import pools

        pools.reset()
        amqp._producer_pool = previous_pool
        celery_app._backend_cache, celery_app._local.backend = previous_backend
        for key, value in previous.items():
            setattr(conf, key, value)


# ------------------------------------------------------------------ PostgreSQL / pgvector


class PgSchema:
    """A temporary schema holding the ``contract_chunks`` table of sql/schema.sql."""

    def __init__(self, dsn: str, name: str) -> None:
        self.dsn = dsn  # DSN whose search_path is the temporary schema
        self.name = name

    def connect(self):
        import psycopg

        return psycopg.connect(self.dsn)

    def fetch_all(self, sql: str, params: Optional[dict] = None) -> list:
        with self.connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                return cur.fetchall()

    def count(self, contract_id: str) -> int:
        rows = self.fetch_all(
            "SELECT count(*) FROM contract_chunks WHERE contract_id = %(c)s", {"c": contract_id}
        )
        return int(rows[0][0])


@pytest.fixture
def pg_schema(repo_root) -> Iterator[PgSchema]:
    dsn = require_env("RAG_IT_PG_DSN")["RAG_IT_PG_DSN"]
    psycopg = pytest.importorskip("psycopg")
    from psycopg import sql
    from psycopg.conninfo import make_conninfo

    try:
        admin = psycopg.connect(dsn, connect_timeout=int(_TCP_TIMEOUT_S), autocommit=True)
    except psycopg.OperationalError as exc:
        pytest.skip(f"PostgreSQL from RAG_IT_PG_DSN is unreachable ({type(exc).__name__})")
    name = f"rag_it_{uuid.uuid4().hex[:12]}"
    schema_sql = (
        repo_root / "rag_service" / "app" / "retrieval" / "sql" / "schema.sql"
    ).read_text(encoding="utf-8")
    try:
        admin.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(name)))
        scoped_dsn = make_conninfo(dsn, options=f"-c search_path={name},public")
        try:
            with psycopg.connect(scoped_dsn, autocommit=True) as conn:
                conn.execute(schema_sql)
        except (
            psycopg.errors.UndefinedFile,
            psycopg.errors.FeatureNotSupported,
            psycopg.errors.InsufficientPrivilege,
        ) as exc:
            pytest.skip(f"pgvector extension cannot be created in this database ({exc})")
        yield PgSchema(scoped_dsn, name)
    finally:
        try:
            admin.execute(sql.SQL("DROP SCHEMA IF EXISTS {} CASCADE").format(sql.Identifier(name)))
        finally:
            admin.close()


# ------------------------------------------------------------------ Ollama


class OllamaService:
    def __init__(self, url: str, settings: Settings) -> None:
        self.url = url
        self.settings = settings

    def client(self):
        """The production ``OllamaClient`` bound to the service under test."""
        from rag_service.app.rag.ollama_client import OllamaClient

        return OllamaClient(self.url, settings=self.settings)


@pytest.fixture
def ollama_service() -> OllamaService:
    from urllib.parse import urlparse

    url = require_env("RAG_IT_OLLAMA_URL")["RAG_IT_OLLAMA_URL"].rstrip("/")
    httpx = pytest.importorskip("httpx")
    try:
        response = httpx.get(f"{url}/api/tags", timeout=_TCP_TIMEOUT_S)
        response.raise_for_status()
        models = [str(m.get("name", "")) for m in response.json().get("models", [])]
    except (httpx.HTTPError, ValueError) as exc:
        pytest.skip(f"Ollama from RAG_IT_OLLAMA_URL is unreachable ({type(exc).__name__})")
    base = make_settings()
    tag = base.LLM_OLLAMA_TAG
    if not any(name == tag or name.startswith(tag + ":") for name in models):
        pytest.skip(f"Ollama model {tag!r} is not pulled on the server (found: {models})")
    host = urlparse(url).hostname or ""
    settings = make_settings(
        OLLAMA_BASE_URL=url,
        OLLAMA_ALLOWED_HOSTS=f"{base.OLLAMA_ALLOWED_HOSTS},{host}",
    )
    return OllamaService(url, settings)
