import importlib
import sys

import pytest

from rag_service.app.ingestion import minio_source
from rag_service.app.ingestion.loader import Page, TextFileSource
from rag_service.app.ingestion.minio_source import MinioSource

SECRET = "super-secret-key-123"


class FakeResponse:
    def __init__(self, data):
        self._data = data
        self.closed = False
        self.released = False

    def read(self):
        return self._data

    def close(self):
        self.closed = True

    def release_conn(self):
        self.released = True


class FakeClient:
    def __init__(self, objects):
        self.objects = objects
        self.calls = []
        self.responses = []

    def get_object(self, bucket, key):
        self.calls.append((bucket, key))
        if (bucket, key) not in self.objects:
            raise FakeS3Error("NoSuchKey")
        resp = FakeResponse(self.objects[(bucket, key)])
        self.responses.append(resp)
        return resp


class FakeS3Error(Exception):
    def __init__(self, code):
        super().__init__(f"S3 operation failed; code: {code}")
        self.code = code


@pytest.fixture
def settings(settings_factory):
    return settings_factory(MINIO_BUCKET="contracts", MINIO_ACCESS_KEY="ak", MINIO_SECRET_KEY=SECRET)


def test_txt_matches_text_file_source(samples_dir, settings):
    path = samples_dir / "contract_en_001.txt"
    client = FakeClient({("contracts", "a/contract_en_001.txt"): path.read_bytes()})
    pages = MinioSource("a/contract_en_001.txt", settings, lambda s: client).load("C1")
    expected = TextFileSource(path).load("C1")
    assert pages == expected
    assert all(isinstance(p, Page) for p in pages)
    assert client.calls == [("contracts", "a/contract_en_001.txt")]
    assert client.responses[0].closed and client.responses[0].released


def test_pdf_routes_to_pymupdf_source(settings, monkeypatch):
    seen = {}

    class StubPdf:
        def __init__(self, pdf_path=None, pdf_bytes=None):
            seen["bytes"] = pdf_bytes

        def load(self, contract_id):
            seen["contract_id"] = contract_id
            return [Page(number=1, text="stub")]

    monkeypatch.setattr(minio_source, "PyMuPDFSource", StubPdf)
    client = FakeClient({("contracts", "c.pdf"): b"%PDF-fake"})
    pages = MinioSource("c.pdf", settings, lambda s: client).load("C9")
    assert pages == [Page(number=1, text="stub")]
    assert seen == {"bytes": b"%PDF-fake", "contract_id": "C9"}
    assert client.responses[0].closed and client.responses[0].released


@pytest.mark.parametrize(
    "key",
    ["", "/a.pdf", "../a.pdf", "a/../b.pdf", "a/..", "a.docx", "a", "_a.pdf", "a b.pdf", "a.pdf\n", "a\\b.txt"],
)
def test_invalid_keys_raise(key, settings):
    with pytest.raises(ValueError):
        MinioSource(key, settings, lambda s: None)


def test_not_found_maps_to_file_not_found_without_secret(settings):
    client = FakeClient({})
    src = MinioSource("missing.txt", settings, lambda s: client)
    with pytest.raises(FileNotFoundError) as info:
        src.load("C1")
    msg = str(info.value)
    assert "contracts" in msg and "missing.txt" in msg
    assert SECRET not in msg and "ak" not in msg.split("key=")[0].replace("bucket", "")


def test_other_errors_propagate(settings):
    class Boom:
        def get_object(self, bucket, key):
            raise FakeS3Error("AccessDenied")

    with pytest.raises(FakeS3Error):
        MinioSource("x.txt", settings, lambda s: Boom()).load("C1")


def test_release_even_if_read_fails(settings):
    class BadResponse(FakeResponse):
        def read(self):
            raise OSError("boom")

    resp = BadResponse(b"")

    class C:
        def get_object(self, bucket, key):
            return resp

    with pytest.raises(OSError):
        MinioSource("x.txt", settings, lambda s: C()).load("C1")
    assert resp.closed and resp.released


def test_import_without_minio(monkeypatch):
    monkeypatch.setitem(sys.modules, "minio", None)
    mod = importlib.reload(minio_source)
    assert mod.MinioSource is not None
    importlib.reload(minio_source)


def test_default_factory_without_minio_raises_import_error_without_secret(settings, monkeypatch):
    monkeypatch.setitem(sys.modules, "minio", None)
    with pytest.raises(ImportError) as info:
        MinioSource("x.txt", settings).load("C1")
    assert SECRET not in str(info.value)
