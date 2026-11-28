"""Shared text helpers (stdlib only): diacritic folding, tokenizing, language guess."""

import re
import unicodedata
from typing import List, Optional


def fold_diacritics(s: str) -> str:
    """'pénalité' -> 'penalite' (NFKD, combining marks dropped)."""
    decomposed = unicodedata.normalize("NFKD", s)
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def casefold_fold(s: str) -> str:
    return fold_diacritics(s).casefold()


_STOPWORDS_RAW = """
le la les l de des du d et a au aux un une pour sur en dans par avec sans ce cet
cette ces son sa ses se qui que quoi dont ou où est sont etre ete il elle ils elles
on ne pas plus quel quelle quels quelles comment combien y
the of and an is are was were be been what which who to for in on at by with from
as it its this that these those or not do does how
"""

STOPWORDS = frozenset(casefold_fold(w) for w in _STOPWORDS_RAW.split())

# Words distinctive of one language, used by guess_language.
_FR_MARKERS = frozenset(
    casefold_fold(w)
    for w in "le la les des du et au aux une pour dans par est sont quel quelle sur avec ce cette ou ne pas".split()
)
_EN_MARKERS = frozenset(
    "the of and is are what which to for in on at by with from this that or not be shall".split()
)

# Numbers (with dotted/comma decimals and optional %), or words with inner apostrophes/hyphens.
_TOKEN_RE = re.compile(r"\d+(?:[.,]\d+)*%?|[^\W\d_]+(?:['’\-][^\W\d_]+)*|\w+")


def tokenize(text: str, drop_stopwords: bool = True) -> List[str]:
    folded = casefold_fold(text)
    tokens = []
    for match in _TOKEN_RE.finditer(folded):
        tok = match.group(0)
        parts = re.split(r"['’]", tok) if "'" in tok or "’" in tok else [tok]
        for part in parts:
            if not part:
                continue
            if drop_stopwords and part in STOPWORDS:
                continue
            tokens.append(part)
    return tokens


def guess_language(text: str) -> Optional[str]:
    words = tokenize(text, drop_stopwords=False)
    fr = sum(1 for w in words if w in _FR_MARKERS)
    en = sum(1 for w in words if w in _EN_MARKERS)
    if fr == en:
        return None
    return "fr" if fr > en else "en"
