"""Score fusion and relevance threshold (B5.4, stdlib only).

Score semantics follow the ``rag_service.app.config`` docstring. No per-query
min-max normalization is done: it would force the top hit to 1.0 and make the
absolute relevance threshold meaningless.
"""

from dataclasses import dataclass
from typing import Dict, List, Sequence, Tuple

from rag_service.app.retrieval.models import StoredChunk

_CHANNELS = ("vector", "keyword")
_METHODS = ("rrf", "weighted")


@dataclass
class FusedHit:
    chunk: StoredChunk
    vector_score: float
    keyword_score: float
    final_score: float
    relevance_score: float


def _clamp(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def _score(value) -> float:
    return 0.0 if value is None else _clamp(value)


def reciprocal_rank_fusion(rankings: List[List[str]], k: int) -> Dict[str, float]:
    """Raw RRF: sum over rankings of 1 / (k + rank), rank starting at 1."""
    if k < 0:
        raise ValueError("k must be >= 0")
    scores: Dict[str, float] = {}
    for ranking in rankings:
        seen = set()
        for position, chunk_id in enumerate(ranking, start=1):
            if chunk_id in seen:
                continue
            seen.add(chunk_id)
            scores[chunk_id] = scores.get(chunk_id, 0.0) + 1.0 / (k + position)
    return scores


def weighted_score(v: float, k: float, w_vec: float, w_kw: float) -> float:
    total = w_vec + w_kw
    if w_vec < 0 or w_kw < 0 or total <= 0:
        raise ValueError("weights must be non-negative with a positive sum")
    return _clamp((w_vec * v + w_kw * k) / total)


def _sorted(hits: List[FusedHit]) -> List[FusedHit]:
    return sorted(hits, key=lambda h: (-h.final_score, h.chunk.chunk_id))


def fuse(
    vector_hits: Sequence[StoredChunk],
    keyword_hits: Sequence[StoredChunk],
    method: str,
    w_vec: float,
    w_kw: float,
    rrf_k: int,
) -> List[FusedHit]:
    """Merge both channels by chunk_id; a missing channel score counts as 0.

    Each input list must already be ranked best first (used for RRF ranks).
    """
    if method not in _METHODS:
        raise ValueError(f"method must be one of {_METHODS}, got {method!r}")
    chunks: Dict[str, StoredChunk] = {}
    vec: Dict[str, float] = {}
    kw: Dict[str, float] = {}
    for hit in vector_hits:
        chunks.setdefault(hit.chunk_id, hit)
        vec.setdefault(hit.chunk_id, _score(hit.vector_score))
    for hit in keyword_hits:
        chunks.setdefault(hit.chunk_id, hit)
        kw.setdefault(hit.chunk_id, _score(hit.keyword_score))

    rrf: Dict[str, float] = {}
    rrf_max = 2.0 / (rrf_k + 1)
    if method == "rrf":
        rrf = reciprocal_rank_fusion(
            [[h.chunk_id for h in vector_hits], [h.chunk_id for h in keyword_hits]],
            rrf_k,
        )

    fused: List[FusedHit] = []
    for chunk_id, chunk in chunks.items():
        v = vec.get(chunk_id, 0.0)
        k = kw.get(chunk_id, 0.0)
        relevance = weighted_score(v, k, w_vec, w_kw)
        final = _clamp(rrf[chunk_id] / rrf_max) if method == "rrf" else relevance
        fused.append(FusedHit(chunk, v, k, final, relevance))
    return _sorted(fused)


def single_channel(hits: Sequence[StoredChunk], channel: str) -> List[FusedHit]:
    """Wrap one channel's hits; the other channel's score is 0."""
    if channel not in _CHANNELS:
        raise ValueError(f"channel must be one of {_CHANNELS}, got {channel!r}")
    result: Dict[str, FusedHit] = {}
    for hit in hits:
        if hit.chunk_id in result:
            continue
        if channel == "vector":
            score = _score(hit.vector_score)
            result[hit.chunk_id] = FusedHit(hit, score, 0.0, score, score)
        else:
            score = _score(hit.keyword_score)
            result[hit.chunk_id] = FusedHit(hit, 0.0, score, score, score)
    return _sorted(list(result.values()))


def apply_threshold(
    hits: Sequence[FusedHit], threshold: float
) -> Tuple[List[FusedHit], bool]:
    """Keep hits with relevance_score >= threshold; evidence iff any is kept."""
    kept = [h for h in hits if h.relevance_score >= threshold]
    return kept, bool(kept)
