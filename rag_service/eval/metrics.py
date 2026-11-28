"""Retrieval and citation metrics (stdlib only).

``ranked`` is the ordered list of retrieved clause numbers (best first, duplicates
removed by the caller) and ``relevant`` the gold clause numbers of one question.
"""

from typing import Dict, Iterable, List, Mapping, Sequence


def _check_k(k: int) -> None:
    if k < 1:
        raise ValueError("k must be >= 1")


def _hits_in_top_k(ranked: Sequence[str], relevant: Iterable[str], k: int) -> int:
    wanted = set(relevant)
    return len(wanted.intersection(ranked[:k]))


def recall_at_k(ranked: Sequence[str], relevant: Sequence[str], k: int) -> float:
    """Share of the relevant clauses found in the top ``k``; 0.0 without relevant clauses."""
    _check_k(k)
    wanted = set(relevant)
    if not wanted:
        return 0.0
    return _hits_in_top_k(ranked, wanted, k) / len(wanted)


def precision_at_k(ranked: Sequence[str], relevant: Sequence[str], k: int) -> float:
    """Relevant clauses in the top ``k`` divided by ``k`` (fixed denominator)."""
    _check_k(k)
    return _hits_in_top_k(ranked, relevant, k) / k


def mrr(ranked: Sequence[str], relevant: Sequence[str]) -> float:
    """Reciprocal rank of the first relevant clause; 0.0 when none is retrieved."""
    wanted = set(relevant)
    for position, clause_number in enumerate(ranked, start=1):
        if clause_number in wanted:
            return 1.0 / position
    return 0.0


def citation_accuracy(
    verified_citations: Sequence[str], relevant_clause_numbers: Sequence[str]
) -> float:
    """Share of the verified citations (clause numbers) that point to a relevant clause.

    Returns 0.0 when there is no citation.
    """
    if not verified_citations:
        return 0.0
    wanted = set(relevant_clause_numbers)
    correct = sum(1 for clause_number in verified_citations if clause_number in wanted)
    return correct / len(verified_citations)


def evidence_accuracy(predicted: Sequence[bool], expected: Sequence[bool]) -> float:
    """Share of questions whose predicted evidence_found equals the expected value."""
    if len(predicted) != len(expected):
        raise ValueError("predicted and expected must have the same length")
    if not predicted:
        return 0.0
    same = sum(1 for p, e in zip(predicted, expected) if bool(p) == bool(e))
    return same / len(predicted)


def aggregate(per_query: Sequence[Mapping[str, float]]) -> Dict[str, float]:
    """Mean of every metric over the queries; empty input gives an empty dict."""
    if not per_query:
        return {}
    keys: List[str] = []
    for row in per_query:
        for key in row:
            if key not in keys:
                keys.append(key)
    return {
        key: sum(row[key] for row in per_query if key in row)
        / sum(1 for row in per_query if key in row)
        for key in keys
    }
