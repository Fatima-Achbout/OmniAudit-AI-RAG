import pytest

from rag_service.app.config import Settings
from rag_service.app.retrieval.fusion import (
    FusedHit,
    apply_threshold,
    fuse,
    reciprocal_rank_fusion,
    single_channel,
    weighted_score,
)
from rag_service.app.retrieval.models import StoredChunk

S = Settings()


def _c(cid, v=None, k=None):
    return StoredChunk(
        chunk_id=cid,
        contract_id="C1",
        supplier_id="S1",
        clause_number="1",
        title=None,
        text="t",
        page_start=1,
        page_end=1,
        embedding=[0.1],
        model_version="m",
        vector_score=v,
        keyword_score=k,
    )


def _rrf(vec, kw):
    return fuse(vec, kw, "rrf", S.VECTOR_WEIGHT, S.KEYWORD_WEIGHT, S.RRF_K)


def test_raw_rrf_values():
    out = reciprocal_rank_fusion([["a", "b"], ["b", "c"]], 60)
    assert out["a"] == pytest.approx(1 / 61)
    assert out["b"] == pytest.approx(1 / 62 + 1 / 61)
    assert out["c"] == pytest.approx(1 / 62)


def test_weighted_score_formula():
    assert weighted_score(0.8, 0.2, 1, 3) == pytest.approx((0.8 + 0.6) / 4)
    with pytest.raises(ValueError):
        weighted_score(0.5, 0.5, 0, 0)


def test_item_high_in_both_beats_item_high_in_one():
    vec = [_c("both", v=0.6), _c("vonly", v=0.59)]
    kw = [_c("konly", k=0.9), _c("both", k=0.5)]
    # vonly: rank 2 in vector; both: rank 1 vector + rank 2 keyword
    hits = _rrf(vec, kw)
    assert hits[0].chunk.chunk_id == "both"
    assert hits[0].final_score > hits[1].final_score


def test_first_in_both_channels_has_final_score_one():
    hits = _rrf([_c("a", v=0.7), _c("b", v=0.5)], [_c("a", k=0.6), _c("c", k=0.3)])
    assert hits[0].chunk.chunk_id == "a"
    assert hits[0].final_score == pytest.approx(1.0)


def test_scores_within_unit_interval_and_union():
    vec = [_c("a", v=0.9), _c("b", v=1.4), _c("c", v=-0.2)]
    kw = [_c("d", k=0.5), _c("a", k=0.4)]
    for method in ("rrf", "weighted"):
        hits = fuse(vec, kw, method, 0.5, 0.5, 60)
        assert {h.chunk.chunk_id for h in hits} == {"a", "b", "c", "d"}
        for h in hits:
            for s in (h.vector_score, h.keyword_score, h.final_score, h.relevance_score):
                assert 0.0 <= s <= 1.0
    missing = {h.chunk.chunk_id: h for h in fuse(vec, kw, "weighted", 0.5, 0.5, 60)}
    assert missing["d"].vector_score == 0.0
    assert missing["b"].keyword_score == 0.0


def test_rrf_relevance_is_weighted_absolute_score():
    hits = _rrf([_c("a", v=0.8)], [_c("a", k=0.4)])
    assert hits[0].relevance_score == pytest.approx(0.6)


def test_weak_off_topic_hit_removed_by_default_threshold():
    vec = [_c("weak", v=0.05)]
    kw = [_c("weak", k=0.02)]
    hits = _rrf(vec, kw)
    assert hits[0].final_score == pytest.approx(1.0)
    kept, found = apply_threshold(hits, S.RELEVANCE_THRESHOLD_HYBRID)
    assert kept == []
    assert found is False


def test_apply_threshold_keeps_boundary_and_flags_evidence():
    hits = fuse([_c("a", v=0.3), _c("b", v=0.1)], [], "weighted", 0.5, 0.5, 60)
    kept, found = apply_threshold(hits, 0.15)
    assert [h.chunk.chunk_id for h in kept] == ["a"]
    assert found is True
    kept, found = apply_threshold(hits, 0.15 * 1.0)
    assert found is True


def test_weighted_results_sorted():
    vec = [_c("a", v=0.2), _c("b", v=0.9), _c("c", v=0.5)]
    kw = [_c("a", k=0.1), _c("c", k=0.8)]
    hits = fuse(vec, kw, "weighted", 0.5, 0.5, 60)
    scores = [h.final_score for h in hits]
    assert scores == sorted(scores, reverse=True)
    assert all(h.final_score == h.relevance_score for h in hits)
    assert [h.chunk.chunk_id for h in hits] == ["c", "b", "a"]


def test_single_channel_zeroes_other_score():
    chunks = [_c("a", v=0.7, k=0.9), _c("b", v=0.4, k=0.1)]
    vec = single_channel(chunks, "vector")
    assert [h.chunk.chunk_id for h in vec] == ["a", "b"]
    assert all(h.keyword_score == 0.0 for h in vec)
    assert vec[0].final_score == vec[0].relevance_score == pytest.approx(0.7)
    kw = single_channel(chunks, "keyword")
    assert kw[0].chunk.chunk_id == "a"
    assert all(h.vector_score == 0.0 for h in kw)
    assert kw[0].final_score == kw[0].relevance_score == pytest.approx(0.9)
    with pytest.raises(ValueError):
        single_channel(chunks, "other")


def test_ties_break_by_chunk_id_deterministically():
    a = [_c("z", v=0.5), _c("m", v=0.5), _c("a", v=0.5)]
    first = fuse(a, [], "weighted", 0.5, 0.5, 60)
    second = fuse(list(reversed(a)), [], "weighted", 0.5, 0.5, 60)
    assert [h.chunk.chunk_id for h in first] == ["a", "m", "z"]
    assert [h.chunk.chunk_id for h in second] == ["a", "m", "z"]
    assert [h.chunk.chunk_id for h in single_channel(a, "vector")] == ["a", "m", "z"]


def test_invalid_method_rejected_and_fusedhit_fields():
    with pytest.raises(ValueError):
        fuse([], [], "bogus", 0.5, 0.5, 60)
    h = FusedHit(_c("a"), 0.1, 0.2, 0.3, 0.4)
    assert (h.vector_score, h.keyword_score, h.final_score, h.relevance_score) == (0.1, 0.2, 0.3, 0.4)
