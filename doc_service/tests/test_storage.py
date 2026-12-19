"""Result storage: settings, MinIO store (on an in-memory stand-in of the client) and the
deletion tool. Tests marked ``integration`` use a real MinIO server (see docs/storage.md)."""

import hashlib
import json
import logging
import threading
import uuid

import pytest
import urllib3
from fastapi.testclient import TestClient
from minio.error import S3Error

from doc_service.app import service as extraction
from doc_service.app.config import Settings
from doc_service.app.main import create_app
from doc_service.app.minio_store import MinioStore, minio_client, original_key, record_key
from doc_service.app.privacy.detector import PiiDetectionError
from doc_service.app.store import MemoryStore, StorageError, StoredDocument
from doc_service.tools import delete_document

BUCKET = "doc-service"
KEYS = {"minio_access_key": "test-access", "minio_secret_key": "test-secret-value"}


def s3_error(code: str) -> S3Error:
    return S3Error(None, code, "message", "resource", "request", "host")


class FakeResponse:
    def __init__(self, data: bytes, fail: Exception | None = None):
        self._data = data
        self._fail = fail
        self.closed = False
        self.released = False

    def read(self) -> bytes:
        if self._fail is not None:
            raise self._fail
        return self._data

    def close(self) -> None:
        self.closed = True

    def release_conn(self) -> None:
        self.released = True


class FakeMinio:
    """The part of ``minio.Minio`` the store uses, with S3 semantics: missing bucket and key
    raise ``S3Error``, removing a missing key succeeds. ``fail[operation]`` makes the next calls
    of that operation raise."""

    def __init__(self) -> None:
        self.buckets: dict[str, dict[str, tuple[bytes, str]]] = {}
        self.fail: dict[str, Exception] = {}
        self.calls: list[str] = []
        self.responses: list[FakeResponse] = []
        self.writes: list[str] = []
        self.removed: list[str] = []

    def _check(self, operation: str) -> None:
        self.calls.append(operation)
        if operation in self.fail:
            raise self.fail[operation]

    def _bucket(self, bucket: str) -> dict[str, tuple[bytes, str]]:
        if bucket not in self.buckets:
            raise s3_error("NoSuchBucket")
        return self.buckets[bucket]

    def bucket_exists(self, bucket: str) -> bool:
        self._check("bucket_exists")
        return bucket in self.buckets

    def make_bucket(self, bucket: str) -> None:
        self._check("make_bucket")
        if bucket in self.buckets:
            raise s3_error("BucketAlreadyOwnedByYou")
        self.buckets[bucket] = {}

    def put_object(self, bucket, key, data, length, content_type="application/octet-stream"):
        self._check("put_object")
        content = data.read(length)
        assert len(content) == length
        self._bucket(bucket)[key] = (content, content_type)
        self.writes.append(key)

    def get_object(self, bucket, key):
        self._check("get_object")
        objects = self._bucket(bucket)
        if key not in objects:
            raise s3_error("NoSuchKey")
        response = FakeResponse(objects[key][0], self.fail.get("read"))
        self.responses.append(response)
        return response

    def stat_object(self, bucket, key):
        self._check("stat_object")
        if key not in self._bucket(bucket):
            raise s3_error("NoSuchKey")
        return object()

    def remove_object(self, bucket, key):
        self._check("remove_object")
        self._bucket(bucket).pop(key, None)
        self.removed.append(key)

    def objects(self) -> dict[str, tuple[bytes, str]]:
        return self.buckets.get(BUCKET, {})


@pytest.fixture
def fake() -> FakeMinio:
    return FakeMinio()


@pytest.fixture
def invoice(samples_dir) -> bytes:
    return (samples_dir / "invoice_001.pdf").read_bytes()


@pytest.fixture
def order(samples_dir) -> bytes:
    return (samples_dir / "purchase_order_001.pdf").read_bytes()


@pytest.fixture
def grn(samples_dir) -> bytes:
    """Holds a person's name (``Réceptionné par : M. Karim Alaoui``)."""
    return (samples_dir.parent / "eval" / "eval_goods_received_note_01.pdf").read_bytes()


def service(fake: FakeMinio, **kwargs) -> TestClient:
    """A service on the fake bucket; a second one on the same fake is a restart."""
    return TestClient(create_app(Settings(), store=MinioStore(fake, BUCKET), **kwargs))


def extract(client: TestClient, data: bytes, document_id: str):
    return client.post(
        "/documents/extract",
        files={"file": ("document.pdf", data, "application/pdf")},
        data={"document_id": document_id},
    )


def stored_record(fake: FakeMinio, document_id: str) -> dict:
    return json.loads(fake.objects()[record_key(document_id)][0])


# ------------------------------------------------------------------ settings


def test_memory_is_the_default_storage():
    assert Settings().storage == "memory"
    assert isinstance(TestClient(create_app(Settings())).app.state.store, MemoryStore)


def test_a_given_store_is_used_even_when_empty():
    store = MemoryStore(5)

    assert TestClient(create_app(Settings(), store=store)).app.state.store is store


def test_minio_settings_from_the_environment(monkeypatch):
    monkeypatch.setenv("DOC_SERVICE_STORAGE", "MinIO")
    monkeypatch.setenv("DOC_SERVICE_MINIO_ENDPOINT", "minio:9000")
    monkeypatch.setenv("DOC_SERVICE_MINIO_BUCKET", "audit-docs")
    monkeypatch.setenv("DOC_SERVICE_MINIO_SECURE", "true")
    monkeypatch.setenv("DOC_SERVICE_MINIO_ACCESS_KEY", "test-access")
    monkeypatch.setenv("DOC_SERVICE_MINIO_SECRET_KEY", "test-secret-value")

    settings = Settings.from_env()

    assert settings == Settings(
        storage="minio",
        minio_endpoint="minio:9000",
        minio_bucket="audit-docs",
        minio_secure=True,
        **KEYS,
    )
    assert "test-secret-value" not in repr(settings)
    assert "test-access" not in repr(settings)


@pytest.mark.parametrize(
    ("settings", "message"),
    [
        ({"storage": "disk"}, "DOC_SERVICE_STORAGE"),
        ({"storage": "minio"}, "DOC_SERVICE_MINIO_ACCESS_KEY"),
        ({"storage": "minio", "minio_access_key": "a"}, "DOC_SERVICE_MINIO_SECRET_KEY"),
        ({"storage": "minio", "minio_secret_key": "b"}, "DOC_SERVICE_MINIO_ACCESS_KEY"),
        ({"storage": "minio", "pii_masking": False, **KEYS}, "DOC_SERVICE_PII_MASKING"),
        ({"storage": "minio", "minio_endpoint": "http://h:9000", **KEYS}, "ENDPOINT"),
        ({"storage": "minio", "minio_endpoint": "", **KEYS}, "ENDPOINT"),
        ({"storage": "minio", "minio_bucket": "Doc_Service", **KEYS}, "BUCKET"),
        ({"storage": "minio", "minio_bucket": "ab", **KEYS}, "BUCKET"),
        ({"storage": "minio", "minio_bucket": "doc..service", **KEYS}, "BUCKET"),
        ({"storage": "minio", "minio_bucket": "doc-service-", **KEYS}, "BUCKET"),
    ],
)
def test_invalid_storage_settings_are_refused_at_start(settings, message):
    with pytest.raises(ValueError, match=message):
        Settings(**settings)


def test_memory_storage_ignores_the_minio_settings():
    assert Settings(pii_masking=False, minio_bucket="Not A Bucket").storage == "memory"


def test_minio_storage_is_built_without_contacting_the_server(caplog):
    settings = Settings(storage="minio", **KEYS)

    with caplog.at_level(logging.WARNING, logger="doc_service"):
        store = create_app(settings).state.store

    assert isinstance(store, MinioStore)
    assert "TLS" not in caplog.text


@pytest.mark.parametrize(
    ("endpoint", "secure", "warned"),
    [
        ("minio:9000", False, True),
        ("10.0.0.5:9000", False, True),
        ("minio:9000", True, False),
        ("127.0.0.1:9000", False, False),
        ("[::1]:9000", False, False),
    ],
)
def test_plain_http_beyond_the_local_machine_is_warned(caplog, endpoint, secure, warned):
    settings = Settings(storage="minio", minio_endpoint=endpoint, minio_secure=secure, **KEYS)

    with caplog.at_level(logging.WARNING, logger="doc_service"):
        create_app(settings)

    assert ("without TLS" in caplog.text) is warned
    assert "test-secret-value" not in caplog.text


def test_client_fails_fast_and_checks_certificates():
    client = minio_client(Settings(storage="minio", minio_secure=True, **KEYS))
    pool = client._http.connection_pool_kw

    assert (pool["timeout"].connect_timeout, pool["timeout"].read_timeout) == (5, 30)
    assert pool["retries"].total == 2
    assert pool["cert_reqs"] == "CERT_REQUIRED"


# ------------------------------------------------------------------ MinIO store through the API


def test_results_survive_a_restart(fake, invoice):
    first = service(fake)
    extracted = extract(first, invoice, "DOC-1")
    pages = first.get("/documents/DOC-1/pages").json()

    restarted = service(fake)

    assert restarted.get("/documents/DOC-1").json() == extracted.json()
    assert restarted.get("/documents/DOC-1/pages").json() == pages


def test_the_original_pdf_and_the_record_are_stored(fake, invoice):
    extract(service(fake), invoice, "DOC-1")

    objects = fake.objects()
    assert set(objects) == {"documents/DOC-1/original.pdf", "documents/DOC-1/record.json"}
    assert objects[original_key("DOC-1")] == (invoice, "application/pdf")
    assert objects[record_key("DOC-1")][1] == "application/json"
    record = stored_record(fake, "DOC-1")
    assert set(record) == {"format", "sha256", "result", "pages"}
    assert record["format"] == 1
    assert record["sha256"] == hashlib.sha256(invoice).hexdigest()
    assert MinioStore(fake, BUCKET).original("DOC-1") == invoice
    assert MinioStore(fake, BUCKET).original("DOC-2") is None


def test_the_record_is_written_after_the_original(fake, invoice):
    extract(service(fake), invoice, "DOC-1")

    assert fake.writes == [original_key("DOC-1"), record_key("DOC-1")]


def test_only_masked_text_is_stored(fake, grn):
    client = service(fake)
    extract(client, grn, "DOC-GRN")

    record = stored_record(fake, "DOC-GRN")
    stored = json.dumps(record, ensure_ascii=False)
    assert "Karim Alaoui" not in stored
    assert record["pages"]["masked"] is True
    assert "Réceptionné par : <PERSON_1>" in record["pages"]["pages"][0]["text"]
    # The correspondence table stays in the process: re-identification works, nothing else
    # is written.
    assert set(fake.objects()) == {original_key("DOC-GRN"), record_key("DOC-GRN")}
    text = record["pages"]["pages"][0]["text"]
    assert "Karim Alaoui" in client.app.state.pii_vault.reidentify("DOC-GRN", text)


def test_correspondence_table_is_lost_on_restart(fake, grn):
    extract(service(fake), grn, "DOC-GRN")

    restarted = service(fake)

    assert restarted.get("/documents/DOC-GRN/pages").json()["masked"] is True
    assert restarted.app.state.pii_vault.reidentify("DOC-GRN", "<PERSON_1>") is None


class BrokenDetector:
    def detect(self, text):
        raise PiiDetectionError("PII detector unavailable: OSError")


def test_withheld_text_stays_withheld_after_a_restart(fake, grn):
    extract(service(fake, pii_detector=BrokenDetector()), grn, "DOC-GRN")

    assert stored_record(fake, "DOC-GRN")["pages"] is None
    response = service(fake).get("/documents/DOC-GRN/pages")
    assert response.status_code == 503
    assert response.json()["error_code"] == "pii_masking_unavailable"


def test_same_file_after_a_restart_is_not_processed_again(fake, invoice, order, monkeypatch):
    first = extract(service(fake), invoice, "DOC-1").json()

    def crash(*args, **kwargs):
        raise AssertionError("processed again")

    monkeypatch.setattr(extraction, "run_pipeline", crash)
    restarted = service(fake)

    assert extract(restarted, invoice, "DOC-1").json() == first
    conflict = extract(restarted, order, "DOC-1")
    assert conflict.status_code == 409
    assert conflict.json()["error_code"] == "document_id_conflict"
    assert fake.objects()[original_key("DOC-1")][0] == invoice


def test_unknown_document_before_any_write(fake):
    client = service(fake)

    for path in ("/documents/DOC-1", "/documents/DOC-1/pages"):
        assert client.get(path).json()["error_code"] == "document_not_found"
    assert fake.buckets == {}


def test_bucket_is_created_once(fake, invoice, order):
    client = service(fake)
    extract(client, invoice, "DOC-1")
    extract(client, order, "DOC-2")

    assert fake.calls.count("make_bucket") == 1
    assert fake.calls.count("bucket_exists") == 1
    assert set(fake.buckets) == {BUCKET}


def test_existing_bucket_is_used(fake, invoice):
    fake.buckets[BUCKET] = {"other/object": (b"x", "text/plain")}

    extract(service(fake), invoice, "DOC-1")

    assert "make_bucket" not in fake.calls
    assert "other/object" in fake.objects()


def test_bucket_created_meanwhile_is_used(fake, invoice):
    store = MinioStore(fake, BUCKET)
    real = fake.bucket_exists

    def created_by_another_writer(bucket):
        result = real(bucket)
        fake.buckets.setdefault(bucket, {})
        return result

    fake.bucket_exists = created_by_another_writer
    extract(TestClient(create_app(Settings(), store=store)), invoice, "DOC-1")

    assert record_key("DOC-1") in fake.objects()


def test_no_size_bound_in_minio(fake, invoice, order):
    client = TestClient(create_app(Settings(store_size=1), store=MinioStore(fake, BUCKET)))
    extract(client, invoice, "DOC-1")
    extract(client, order, "DOC-2")

    assert client.get("/documents/DOC-1").status_code == 200
    assert client.get("/documents/DOC-2").status_code == 200


def test_concurrent_requests_for_one_id_keep_the_first_result(fake, invoice, order, monkeypatch):
    client = service(fake)
    real = extraction.run_pipeline

    def slow_pipeline(data, document_id, **kwargs):
        processed = real(data, document_id, **kwargs)
        other = real(order, document_id)
        stored = StoredDocument(
            sha256=hashlib.sha256(order).hexdigest(), result=other.result, pages=None
        )
        client.app.state.store.put(document_id, stored, order)
        return processed

    monkeypatch.setattr(extraction, "run_pipeline", slow_pipeline)

    assert extract(client, invoice, "DOC-1").json()["error_code"] == "document_id_conflict"
    assert client.get("/documents/DOC-1").json()["document_type"] == "purchase_order"
    assert fake.objects()[original_key("DOC-1")][0] == order


def stored_document(data: bytes, document_id: str) -> StoredDocument:
    processed = extraction.run_pipeline(data, document_id)
    return StoredDocument(
        sha256=hashlib.sha256(data).hexdigest(), result=processed.result, pages=None
    )


def test_writes_for_one_id_are_serialised(fake, invoice, order):
    """A second writer waits until the first has written its record, then finds it."""
    store = MinioStore(fake, BUCKET)
    first, second = stored_document(invoice, "DOC-1"), stored_document(order, "DOC-1")
    writing, release = threading.Event(), threading.Event()
    real_put = fake.put_object

    def slow_put(*args, **kwargs):
        writing.set()
        assert release.wait(timeout=10)
        return real_put(*args, **kwargs)

    results: dict[str, StoredDocument] = {}
    fake.put_object = slow_put
    one = threading.Thread(target=lambda: results.update(a=store.put("DOC-1", first, invoice)))
    one.start()
    assert writing.wait(timeout=10)
    fake.put_object = real_put
    two = threading.Thread(target=lambda: results.update(b=store.put("DOC-1", second, order)))
    two.start()
    two.join(timeout=0.5)
    release.set()
    one.join(timeout=10)
    two.join(timeout=10)

    assert results["a"] is first
    assert results["b"].sha256 == first.sha256
    assert fake.objects()[original_key("DOC-1")][0] == invoice
    assert fake.writes == [original_key("DOC-1"), record_key("DOC-1")]


# ------------------------------------------------------------------ storage failures


def assert_unavailable(response, document_id="DOC-1"):
    assert response.status_code == 503, response.text
    assert response.json() == {
        "error_code": "storage_unavailable",
        "message": "The result storage is unavailable; try again later.",
        "detail": {"document_id": document_id},
    }


UNREACHABLE = urllib3.exceptions.MaxRetryError(None, "http://minio:9000/doc-service")


@pytest.mark.parametrize(
    "failure", [UNREACHABLE, s3_error("AccessDenied"), ConnectionResetError("reset")]
)
def test_unreachable_storage_is_reported_and_logged_without_secrets(fake, invoice, caplog, failure):
    fake.fail["get_object"] = failure
    client = service(fake)

    with caplog.at_level(logging.WARNING, logger="doc_service"):
        for response in (
            extract(client, invoice, "DOC-1"),
            client.get("/documents/DOC-1"),
            client.get("/documents/DOC-1/pages"),
        ):
            assert_unavailable(response)

    assert f"MinIO read failed for DOC-1: {type(failure).__name__}" in caplog.text
    assert "test-secret" not in caplog.text


def test_failure_while_reading_the_body(fake, invoice):
    client = service(fake)
    extract(client, invoice, "DOC-1")
    fake.fail["read"] = urllib3.exceptions.ProtocolError("connection broken")

    assert_unavailable(client.get("/documents/DOC-1"))
    assert all(r.closed and r.released for r in fake.responses)


def test_responses_are_released(fake, invoice):
    client = service(fake)
    extract(client, invoice, "DOC-1")
    client.get("/documents/DOC-1")

    assert fake.responses
    assert all(r.closed and r.released for r in fake.responses)


@pytest.mark.parametrize("operation", ["bucket_exists", "make_bucket"])
@pytest.mark.parametrize("failure", [s3_error("AccessDenied"), UNREACHABLE])
def test_bucket_failure(fake, invoice, operation, failure):
    fake.fail[operation] = failure
    client = service(fake)

    assert_unavailable(extract(client, invoice, "DOC-1"))

    del fake.fail[operation]
    assert extract(client, invoice, "DOC-1").status_code == 200


def test_failed_write_leaves_no_document(fake, invoice, monkeypatch):
    client = service(fake)
    real = fake.put_object

    def fail_on_record(bucket, key, data, length, content_type="application/octet-stream"):
        if key.endswith("record.json"):
            raise UNREACHABLE
        return real(bucket, key, data, length, content_type)

    fake.put_object = fail_on_record
    assert_unavailable(extract(client, invoice, "DOC-1"))
    assert client.get("/documents/DOC-1").status_code == 404
    assert client.app.state.pii_vault.reidentify("DOC-1", "x") is None

    fake.put_object = real
    assert extract(client, invoice, "DOC-1").status_code == 200
    assert client.get("/documents/DOC-1").status_code == 200


@pytest.mark.parametrize(
    "content",
    [
        b"{not json",
        b"[]",
        b'{"format": 2}',
        json.dumps(
            {
                "format": 1,
                "sha256": "not-a-hash",
                "result": {"document_id": "DOC-1"},
                "pages": {"text": "Réceptionné par : Karim Alaoui"},
            }
        ).encode(),
    ],
)
def test_unreadable_record_is_reported_without_its_content(fake, caplog, content):
    fake.buckets[BUCKET] = {record_key("DOC-1"): (content, "application/json")}
    client = service(fake)

    with caplog.at_level(logging.WARNING, logger="doc_service"):
        assert_unavailable(client.get("/documents/DOC-1"))

    assert "stored record of DOC-1 is unreadable" in caplog.text
    assert "Alaoui" not in caplog.text


def test_record_of_another_document_is_refused(fake, invoice):
    extract(service(fake), invoice, "DOC-1")
    objects = fake.objects()
    objects[record_key("DOC-2")] = objects[record_key("DOC-1")]

    assert_unavailable(service(fake).get("/documents/DOC-2"), "DOC-2")


# ------------------------------------------------------------------ deletion


def test_delete_removes_the_record_then_the_original(fake, invoice):
    client = service(fake)
    extract(client, invoice, "DOC-1")
    store = MinioStore(fake, BUCKET)
    fake.calls.clear()

    assert store.delete("DOC-1") is True

    assert fake.objects() == {}
    assert fake.calls == ["stat_object", "remove_object", "remove_object"]
    assert fake.removed == [record_key("DOC-1"), original_key("DOC-1")]
    assert client.get("/documents/DOC-1").status_code == 404
    assert store.delete("DOC-1") is False
    assert MinioStore(FakeMinio(), BUCKET).delete("DOC-1") is False


def test_delete_keeps_other_documents(fake, invoice, order):
    client = service(fake)
    extract(client, invoice, "DOC-1")
    extract(client, order, "DOC-2")

    MinioStore(fake, BUCKET).delete("DOC-1")

    assert set(fake.objects()) == {original_key("DOC-2"), record_key("DOC-2")}


@pytest.mark.parametrize("operation", ["stat_object", "remove_object"])
def test_delete_failure(fake, invoice, operation):
    extract(service(fake), invoice, "DOC-1")
    fake.fail[operation] = UNREACHABLE

    with pytest.raises(StorageError, match="DOC-1"):
        MinioStore(fake, BUCKET).delete("DOC-1")


def test_delete_failure_with_an_s3_error(fake, invoice):
    extract(service(fake), invoice, "DOC-1")
    fake.fail["remove_object"] = s3_error("AccessDenied")

    with pytest.raises(StorageError, match="MinIO delete failed for DOC-1: S3Error AccessDenied"):
        MinioStore(fake, BUCKET).delete("DOC-1")


def test_memory_store_delete(invoice):
    client = TestClient(create_app(Settings()))
    extract(client, invoice, "DOC-1")

    assert client.app.state.store.delete("DOC-1") is True
    assert client.app.state.store.delete("DOC-1") is False
    assert client.get("/documents/DOC-1").status_code == 404


def test_delete_tool(fake, invoice, capsys):
    extract(service(fake), invoice, "DOC-1")
    store = MinioStore(fake, BUCKET)

    assert delete_document.delete_documents(store, ["DOC-1", "DOC-2"]) == 0
    assert capsys.readouterr().out.splitlines() == ["deleted: DOC-1", "not found: DOC-2"]
    assert delete_document.delete_documents(store, ["../x", "DOC-1"]) == 1
    assert capsys.readouterr().out.splitlines() == ["invalid id: '../x'", "not found: DOC-1"]
    fake.fail["stat_object"] = UNREACHABLE
    assert delete_document.delete_documents(store, ["DOC-1"]) == 1
    assert "failed: MinIO read failed for DOC-1" in capsys.readouterr().out


def test_delete_tool_needs_minio_storage(monkeypatch, capsys):
    monkeypatch.delenv("DOC_SERVICE_STORAGE", raising=False)

    assert delete_document.main(["DOC-1"]) == 1
    assert "not minio" in capsys.readouterr().out


# ------------------------------------------------------------------ real MinIO


@pytest.fixture
def minio_settings() -> Settings:
    """The environment's MinIO (``DOC_SERVICE_STORAGE=minio`` and its settings); skipped
    without it."""
    settings = Settings.from_env()
    if settings.storage != "minio":
        pytest.skip("DOC_SERVICE_STORAGE=minio and a MinIO server are needed")
    return settings


@pytest.mark.integration
def test_real_minio_round_trip(minio_settings, grn, order):
    document_id = f"TEST-{uuid.uuid4().hex[:12]}"
    first = TestClient(create_app(minio_settings))
    try:
        extracted = extract(first, grn, document_id)
        assert extracted.status_code == 200, extracted.text
        pages = first.get(f"/documents/{document_id}/pages").json()

        restarted = TestClient(create_app(minio_settings))

        assert restarted.get(f"/documents/{document_id}").json() == extracted.json()
        assert restarted.get(f"/documents/{document_id}/pages").json() == pages
        assert "Karim Alaoui" not in json.dumps(pages, ensure_ascii=False)
        assert extract(restarted, order, document_id).status_code == 409
        store = MinioStore.from_settings(minio_settings)
        assert store.original(document_id) == grn
    finally:
        deleted = MinioStore.from_settings(minio_settings).delete(document_id)
    assert deleted is True
    assert restarted.get(f"/documents/{document_id}").status_code == 404
    assert MinioStore.from_settings(minio_settings).original(document_id) is None


@pytest.mark.integration
def test_real_minio_wrong_credentials(minio_settings, invoice):
    wrong = Settings(
        storage="minio",
        minio_endpoint=minio_settings.minio_endpoint,
        minio_bucket=minio_settings.minio_bucket,
        minio_secure=minio_settings.minio_secure,
        minio_access_key="wrong-access",
        minio_secret_key="wrong-secret-value",
    )

    response = extract(TestClient(create_app(wrong)), invoice, f"TEST-{uuid.uuid4().hex[:12]}")

    assert response.status_code == 503
    assert response.json()["error_code"] == "storage_unavailable"


def test_unreachable_server_answers_quickly(invoice):
    """Nothing listens on port 9: the answer comes within seconds, not minutes."""
    settings = Settings(storage="minio", minio_endpoint="127.0.0.1:9", **KEYS)

    response = extract(TestClient(create_app(settings)), invoice, "DOC-1")

    assert_unavailable(response)
