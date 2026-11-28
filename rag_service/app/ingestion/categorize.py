"""Rule-based bilingual (fr/en) multi-label clause categorisation (stdlib only).

Keywords are matched after folding case and diacritics on both the keyword and
the text, on whole words or whole phrases, so 'pénalités' and 'penalites' hit
the same rule. Results follow the order of ``config.CATEGORIES``; ``'other'``
is returned only when no rule matches.
"""

import re
from typing import Dict, List, Pattern, Sequence, Tuple

from rag_service.app.config import CATEGORIES
from rag_service.app.ingestion.clauses import Clause
from rag_service.app.text_utils import casefold_fold

OTHER = "other"

KEYWORDS: Dict[str, List[str]] = {
    "payment_terms": [
        "paiement", "payable", "échéance", "jours fin de mois",
        "payment", "due date", "net 30",
    ],
    "penalties": [
        "pénalité", "pénalités", "pénalités de retard", "indemnité de retard",
        "penalty", "penalties", "liquidated damages",
    ],
    "price_revision": [
        "révision des prix", "révision", "indexation", "indice",
        "price revision", "indexation clause", "index",
    ],
    "discount": ["remise", "escompte", "rabais", "ristourne", "discount", "rebate"],
    "transport": [
        "transport", "franco", "frais de port", "incoterm",
        "freight", "carriage", "shipping",
    ],
    "tax": ["TVA", "taxe", "taxes", "impôt", "VAT", "tax"],
    "delivery": ["livraison", "délai de livraison", "delivery", "lead time"],
    "quantity": ["quantité", "tolérance", "quantity", "tolerance"],
    "pricing": ["prix", "tarif", "prix unitaire", "price", "unit price"],
    "termination": ["résiliation", "résilier", "termination", "terminate"],
    "liability": ["responsabilité", "indemnisation", "liability", "indemnify"],
}


def _compile(keywords: Sequence[str]) -> Pattern[str]:
    folded = sorted({casefold_fold(k) for k in keywords}, key=len, reverse=True)
    parts = [r"\s+".join(re.escape(w) for w in k.split()) for k in folded]
    return re.compile(r"(?<!\w)(?:" + "|".join(parts) + r")(?!\w)")


_PATTERNS: List[Tuple[str, Pattern[str]]] = [
    (category, _compile(KEYWORDS[category]))
    for category in CATEGORIES
    if category != OTHER
]


def categorize_text(text: str) -> List[str]:
    """Categories matching ``text`` in CATEGORIES order, or ['other']."""
    folded = casefold_fold(text or "")
    found = [category for category, pattern in _PATTERNS if pattern.search(folded)]
    return found or [OTHER]


def categorize_clause(clause: Clause) -> List[str]:
    """Categorise a clause from its title and text."""
    return categorize_text(f"{clause.title or ''}\n{clause.text or ''}")


def categorize_clauses(clauses: Sequence[Clause]) -> List[Tuple[Clause, List[str]]]:
    return [(clause, categorize_clause(clause)) for clause in clauses]
