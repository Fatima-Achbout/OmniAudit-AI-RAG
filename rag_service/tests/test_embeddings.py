import math
import os
import sys
import types

import pytest

from rag_service.app.config import Settings
from rag_service.app.embeddings import get_embedder
from rag_service.app.embeddings.base import Embedder
from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.app.embeddings.fastembed_adapter import (
    FastEmbedEmbedder,
    ModelNotAvailableError,
    is_model_cached,
)

MODEL = "intfloat/multilingual-e5-small"


def cosine(a, b):
    return sum(x * y for x, y in zip(a, b))


def test_fake_dim_and_unit_norm():
    emb = FakeEmbedder()
    vec = emb.embed_query("Les factures sont payables à 45 jours")
    assert len(vec) == emb.dim == 384
    assert math.isclose(math.sqrt(sum(v * v for v in vec)), 1.0, rel_tol=1e-9)
    assert emb.model_name == "fake-embedder@v1"
    assert isinstance(emb, Embedder)


def test_fake_deterministic():
    a = FakeEmbedder().embed_documents(["payment within 45 days"])
    b = FakeEmbedder().embed_documents(["payment within 45 days"])
    assert a == b


def test_fake_similarity():
    emb = FakeEmbedder()
    q = emb.embed_query("payment deadline invoice days")
    similar = emb.embed_documents(["invoice payment deadline is 45 days"])[0]
    unrelated = emb.embed_documents(["delivery of goods to warehouse Casablanca"])[0]
    assert cosine(q, similar) > cosine(q, unrelated)


def test_fake_diacritics_folded():
    emb = FakeEmbedder()
    assert emb.embed_query("Pénalités") == emb.embed_query("penalites")


def test_fake_empty_is_zero_vector():
    emb = FakeEmbedder(dim=16)
    assert emb.embed_query("") == [0.0] * 16
    assert emb.embed_query("the of and") == [0.0] * 16


def test_get_embedder_fake_and_fastembed():
    settings = Settings()
    assert isinstance(get_embedder("fake", settings), FakeEmbedder)
    emb = get_embedder(MODEL, settings)
    assert isinstance(emb, FastEmbedEmbedder)
    assert emb.model_name == MODEL
    assert emb.dim == settings.EMBEDDING_DIM


def test_constructor_does_not_import_fastembed(monkeypatch, tmp_path):
    monkeypatch.setitem(sys.modules, "fastembed", None)
    emb = FastEmbedEmbedder(MODEL, 384, cache_dir=str(tmp_path))
    with pytest.raises((ImportError, ModelNotAvailableError)):
        emb.embed_query("hello")


def test_is_model_cached_empty(tmp_path):
    assert is_model_cached(MODEL, str(tmp_path)) is False
    assert is_model_cached(MODEL, str(tmp_path / "missing")) is False


def test_is_model_cached_detects_onnx(tmp_path):
    _make_cache(tmp_path)
    assert is_model_cached(MODEL, str(tmp_path)) is True


def _make_cache(root):
    snap = root / "models--intfloat--multilingual-e5-small" / "snapshots" / "abc"
    snap.mkdir(parents=True)
    (snap / "model.onnx").write_bytes(b"x")


class _FakeModel:
    def __init__(self, dim=384):
        self.calls = []
        self.dim = dim

    def _vecs(self, n):
        return iter([[0.5] * self.dim for _ in range(n)])

    def passage_embed(self, texts):
        self.calls.append(("passage_embed", list(texts)))
        return self._vecs(len(texts))

    def query_embed(self, text):
        self.calls.append(("query_embed", text))
        return self._vecs(1)


class _PlainModel:
    def __init__(self, dim=384):
        self.calls = []
        self.dim = dim

    def embed(self, texts):
        self.calls.append(list(texts))
        return iter([[0.1] * self.dim for _ in texts])


def _inject(monkeypatch, model_cls=_FakeModel, **model_kwargs):
    captured = {}
    model = model_cls(**model_kwargs)

    class TextEmbedding:
        def __init__(self, *args, **kwargs):
            captured["args"] = args
            captured["kwargs"] = kwargs
            captured["offline"] = os.environ.get("HF_HUB_OFFLINE")
            for name in ("passage_embed", "query_embed", "embed"):
                if hasattr(model, name):
                    setattr(self, name, getattr(model, name))

    module = types.ModuleType("fastembed")
    module.TextEmbedding = TextEmbedding
    monkeypatch.setitem(sys.modules, "fastembed", module)
    return captured, model


def test_adapter_offline_and_prefix_methods(monkeypatch, tmp_path):
    monkeypatch.delenv("HF_HUB_OFFLINE", raising=False)
    _make_cache(tmp_path)
    captured, model = _inject(monkeypatch)
    emb = FastEmbedEmbedder(MODEL, 384, cache_dir=str(tmp_path))
    assert "HF_HUB_OFFLINE" not in os.environ

    docs = emb.embed_documents(["a b", "c d"])
    query = emb.embed_query("question")

    assert captured["kwargs"]["local_files_only"] is True
    assert captured["kwargs"]["cache_dir"] == str(tmp_path)
    assert captured["offline"] == "1"
    assert os.environ["HF_HUB_OFFLINE"] == "1"
    assert [c[0] for c in model.calls] == ["passage_embed", "query_embed"]
    assert len(docs) == 2 and len(docs[0]) == 384
    assert isinstance(docs[0], list) and isinstance(docs[0][0], float)
    assert isinstance(query, list) and len(query) == 384
    os.environ.pop("HF_HUB_OFFLINE", None)


def test_adapter_fallback_adds_e5_prefixes(monkeypatch, tmp_path):
    _make_cache(tmp_path)
    _, model = _inject(monkeypatch, model_cls=_PlainModel)
    emb = FastEmbedEmbedder(MODEL, 384, cache_dir=str(tmp_path))
    emb.embed_documents(["clause"])
    emb.embed_query("what")
    assert model.calls == [["passage: clause"], ["query: what"]]
    os.environ.pop("HF_HUB_OFFLINE", None)


def test_adapter_dim_mismatch(monkeypatch, tmp_path):
    _make_cache(tmp_path)
    _inject(monkeypatch, dim=10)
    emb = FastEmbedEmbedder(MODEL, 384, cache_dir=str(tmp_path))
    with pytest.raises(ValueError):
        emb.embed_query("x")
    os.environ.pop("HF_HUB_OFFLINE", None)


def test_adapter_uncached_model_raises_without_import(monkeypatch, tmp_path):
    captured, _ = _inject(monkeypatch)
    emb = FastEmbedEmbedder(MODEL, 384, cache_dir=str(tmp_path))
    with pytest.raises(ModelNotAvailableError):
        emb.embed_documents(["x"])
    assert "kwargs" not in captured
