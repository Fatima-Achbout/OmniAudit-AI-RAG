"""Detection of personal data in page text: Presidio with spaCy, plus the dedicated rules.

Everything runs locally: the spaCy models are Python packages installed with the service
(requirements.txt), Presidio is given an explicit model list (its default would download a
large English model), and no recogniser that may fetch data over the network is registered.
"""

import threading
from dataclasses import dataclass
from typing import get_args

from doc_service.app.classification.rules import normalise
from doc_service.app.schemas.pages import PiiType

PII_TYPES: tuple[PiiType, ...] = get_args(PiiType)

SPACY_MODELS = {"fr": "fr_core_news_sm", "en": "en_core_web_sm"}
"""Small models (about 15 MB each): French is the default, English for English pages."""

SCORE_THRESHOLD = 0.4
"""Lowest Presidio score kept (the phone library's score); every kept span is then checked by
the rules below."""

_PRESIDIO_TYPES: dict[str, PiiType] = {
    "PERSON": "PERSON",
    "PHONE_NUMBER": "PHONE",
    "EMAIL_ADDRESS": "EMAIL",
    "BANK_ACCOUNT": "BANK_ACCOUNT",
}

_FRENCH_WORDS = frozenset(
    "le la les des du de et pour par au aux une un est en sur avec date facture commande "
    "reception bon fournisseur client montant prix quantite total livraison recu".split()
)
_ENGLISH_WORDS = frozenset(
    "the of and to for by on is in with at from date invoice order received supplier "
    "customer amount price quantity total delivery due".split()
)


class PiiDetectionError(Exception):
    """The detector could not be loaded (Presidio or a spaCy model missing)."""


@dataclass(frozen=True)
class PiiSpan:
    type: PiiType
    start: int
    end: int
    score: float


def guess_language(text: str) -> str:
    """``en`` when the page has more English than French function words, else ``fr``."""
    words = normalise(text).split()
    french = sum(w in _FRENCH_WORDS for w in words)
    english = sum(w in _ENGLISH_WORDS for w in words)
    return "en" if english > french else "fr"


class PiiDetector:
    """Loaded on first use (about 2 s), then shared; thread-safe."""

    def __init__(self) -> None:
        self._engine = None
        self._lock = threading.Lock()

    def detect(self, text: str) -> list[PiiSpan]:
        """Non-overlapping spans of personal data, in text order."""
        if not text.strip():
            return []
        with self._lock:
            engine = self._load()
            found = engine.analyze(
                text=text, language=guess_language(text), score_threshold=SCORE_THRESHOLD
            )
        spans = [
            PiiSpan(_PRESIDIO_TYPES[r.entity_type], r.start, r.end, r.score)
            for r in found
            if r.entity_type in _PRESIDIO_TYPES
        ]
        return _without_overlaps(spans)

    def load(self) -> None:
        """Load now instead of on the first page (e.g. at start-up)."""
        with self._lock:
            self._load()

    def _load(self):  # noqa: ANN202 - presidio types imported lazily
        if self._engine is None:
            self._engine = _build_engine()
        return self._engine


def _skip_unusable_spacy_plugins(spacy_util) -> None:
    """Ignore optional third-party spaCy entry-point plugins that fail to import on this host."""
    reg = getattr(spacy_util.registry, "_entry_point_factories", None)
    if reg is None or getattr(reg, "_safe_entry_points", False):
        return
    import catalogue

    def _safe_get_entry_points() -> dict:
        result = {}
        for ep in catalogue.AVAILABLE_ENTRY_POINTS.select(group=reg.entry_point_namespace):
            try:
                result[ep.name] = ep.load()
            except (ImportError, OSError):
                continue
        return result

    reg.get_entry_points = _safe_get_entry_points
    reg._safe_entry_points = True


def _build_engine():  # noqa: ANN202
    try:
        import spacy.util
        from presidio_analyzer import AnalyzerEngine, RecognizerRegistry
        from presidio_analyzer.nlp_engine import NlpEngineProvider

        _skip_unusable_spacy_plugins(spacy.util)

        # Presidio downloads a missing model: refused here, the service never goes online.
        missing = [name for name in SPACY_MODELS.values() if not spacy.util.is_package(name)]
        if missing:
            raise PiiDetectionError(
                f"spaCy model(s) not installed: {', '.join(missing)} (see requirements.txt)"
            )

        from doc_service.app.privacy.recognizers import (
            BankAccountRecognizer,
            CheckedPhoneRecognizer,
            CheckedSpacyRecognizer,
            ContextNameRecognizer,
            EmailRecognizer,
        )

        provider = NlpEngineProvider(
            nlp_configuration={
                "nlp_engine_name": "spacy",
                "models": [{"lang_code": k, "model_name": v} for k, v in SPACY_MODELS.items()],
            }
        )
        nlp_engine = provider.create_engine()
        languages = list(SPACY_MODELS)
        registry = RecognizerRegistry(supported_languages=languages)
        for language in languages:
            registry.add_recognizer(CheckedSpacyRecognizer(language))
            registry.add_recognizer(CheckedPhoneRecognizer(language))
            registry.add_recognizer(ContextNameRecognizer(language))
            registry.add_recognizer(BankAccountRecognizer(language))
            registry.add_recognizer(EmailRecognizer(language))
        return AnalyzerEngine(
            nlp_engine=nlp_engine, registry=registry, supported_languages=languages
        )
    except (ImportError, OSError) as exc:
        raise PiiDetectionError(f"PII detector unavailable: {type(exc).__name__}") from exc


def _without_overlaps(spans: list[PiiSpan]) -> list[PiiSpan]:
    """Longest span first, then highest score; a span overlapping a kept one is dropped."""
    kept: list[PiiSpan] = []
    for span in sorted(spans, key=lambda s: (-(s.end - s.start), -s.score, s.start)):
        if all(span.end <= k.start or span.start >= k.end for k in kept):
            kept.append(span)
    return sorted(kept, key=lambda s: s.start)


_default: PiiDetector | None = None
_default_lock = threading.Lock()


def default_detector() -> PiiDetector:
    """The detector shared by the service (the models are loaded once per process)."""
    global _default
    with _default_lock:
        if _default is None:
            _default = PiiDetector()
        return _default
