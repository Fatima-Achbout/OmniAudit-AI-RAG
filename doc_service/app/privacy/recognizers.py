"""Presidio recognisers built on the dedicated rules (no network access, no model download)."""

import re

from presidio_analyzer import EntityRecognizer, RecognizerResult
from presidio_analyzer.nlp_engine import NlpArtifacts
from presidio_analyzer.predefined_recognizers import PhoneRecognizer, SpacyRecognizer

from doc_service.app.privacy import rules

PERSON = "PERSON"
PHONE_NUMBER = "PHONE_NUMBER"
EMAIL_ADDRESS = "EMAIL_ADDRESS"
BANK_ACCOUNT = "BANK_ACCOUNT"

PHONE_REGIONS = ("MA", "FR", "ES", "BE", "GB", "US", "DE", "IT")
"""Regions whose national formats are read (international ``+`` numbers are read for all)."""
_PHONE_CONTEXT = ["tel", "tél", "telephone", "phone", "gsm", "fax", "mobile", "portable"]
_LEGAL_FORM_AFTER = re.compile(
    r"^[ ]*(?:sarlau|sarl|sas|sasu|sa|snc|eurl|ltd|llc|inc|plc|gmbh|& ?co)\b", re.IGNORECASE
)
_AMOUNT = re.compile(r"\d[.,]\d{2}(?!\d)")
_POSTCODE = re.compile(r"(?<!\d)\d{5}(?!\d)")


class CheckedSpacyRecognizer(SpacyRecognizer):
    """spaCy's person names, kept only when plausible (see ``plausible_model_name``).

    The check runs inside the recogniser: Presidio drops a span contained in a longer one of
    the same type, so a rejected model span must not be returned at all.
    """

    def __init__(self, supported_language: str) -> None:
        super().__init__(supported_language=supported_language, supported_entities=[PERSON])

    def analyze(
        self, text: str, entities: list[str], nlp_artifacts: NlpArtifacts | None = None
    ) -> list[RecognizerResult]:
        found = super().analyze(text, entities, nlp_artifacts)
        return [r for r in found if plausible_model_name(text, r.start, r.end)]


def plausible_model_name(text: str, start: int, end: int) -> bool:
    """A name proposed by the spaCy model is kept when it has two words or more, none from the
    document vocabulary, is not part of a company name (``... SARL``) or a place (an address
    word earlier in its segment: ``boulevard Mohammed VI``), and is not on a line with amounts
    (a table row) or a postcode (an address)."""
    span = text[start:end]
    if "\n" in span or not rules.plausible_name(span, min_words=2):
        return False
    line_start = text.rfind("\n", 0, start) + 1
    line_end = text.find("\n", end)
    line_end = len(text) if line_end < 0 else line_end
    if _LEGAL_FORM_AFTER.match(text[end:line_end]):
        return False
    line = text[line_start:line_end]
    if rules.after_address_word(line, start - line_start):
        return False
    return _AMOUNT.search(line) is None and _POSTCODE.search(line) is None


class CheckedPhoneRecognizer(PhoneRecognizer):
    """Phone numbers of the ``phonenumbers`` library, kept when written as a phone or announced
    by a phone word (``rules.phone_shaped``).

    Leniency ``POSSIBLE`` (0): a number of the right length is taken even when its range is not
    allocated (Presidio's default, ``VALID``, missed such numbers); the shape check filters the
    rest.
    """

    def __init__(self, supported_language: str) -> None:
        super().__init__(
            supported_language=supported_language,
            supported_regions=PHONE_REGIONS,
            context=_PHONE_CONTEXT,
            leniency=0,
        )

    def analyze(
        self, text: str, entities: list[str], nlp_artifacts: NlpArtifacts | None = None
    ) -> list[RecognizerResult]:
        found = super().analyze(text, entities, nlp_artifacts)
        return [r for r in found if rules.phone_shaped(text[r.start : r.end], text[: r.start])]


class _RuleRecognizer(EntityRecognizer):
    """Base of the rule recognisers: nothing to load, results tagged with the recogniser name."""

    def load(self) -> None:
        return None

    def _result(self, entity: str, start: int, end: int, score: float) -> RecognizerResult:
        return RecognizerResult(
            entity_type=entity,
            start=start,
            end=end,
            score=score,
            recognition_metadata={
                RecognizerResult.RECOGNIZER_NAME_KEY: self.name,
                RecognizerResult.RECOGNIZER_IDENTIFIER_KEY: self.id,
            },
        )


class ContextNameRecognizer(_RuleRecognizer):
    """Names from their context, two capitalised words or more (one after a title), none from
    the document vocabulary:

    - after a civility title (``Mme Salma Bennani``); ``M.`` is masked with the name, since it
      may be an initial (``M. Sqalli`` for Meryem Sqalli) as well as "Monsieur";
    - after a person label (``Réceptionné par : Karim Alaoui``, ``Contact : Salma Bennani``);
    - a part of a line holding only a name (under a signature, or ``Hicham Martin — e-mail``);
    - inside a sentence, after a lower-case word (``contactez SMITH Meryem au ...``), unless an
      address word comes earlier in the segment (``Zone industrielle Sidi Ghanem``).
    """

    def __init__(self, supported_language: str) -> None:
        super().__init__(
            supported_entities=[PERSON],
            name="ContextNameRecognizer",
            supported_language=supported_language,
        )

    def analyze(
        self, text: str, entities: list[str], nlp_artifacts: NlpArtifacts | None = None
    ) -> list[RecognizerResult]:
        results = []
        folded = rules.fold(text)
        contexts = (
            (rules.TITLE_CONTEXT, text, 1, 0.85),
            (rules.BY_CONTEXT, folded, 2, 0.8),
            (rules.ROLE_CONTEXT, folded, 2, 0.75),
        )
        # A label followed by a title (``Réceptionné par : M. Alaoui``) is found by the title.
        for pattern, searched, min_words, score in contexts:
            for context in pattern.finditer(searched):
                name = rules.NAME.match(text, context.end())
                if name is None or not rules.plausible_name(name.group(), min_words=min_words):
                    continue
                start = name.start()
                if pattern is rules.TITLE_CONTEXT and context.group().strip() == "M.":
                    start = context.start()
                results.append(self._result(PERSON, start, name.end(), score))
        position = 0
        for line in text.split("\n"):
            for offset, segment in rules.segments(line):
                if rules.plausible_name(segment, min_words=2):
                    start = position + offset
                    results.append(self._result(PERSON, start, start + len(segment), 0.6))
            for name in rules.NAME_IN_TEXT.finditer(line):
                before = line[: name.start()].split()
                if (
                    before
                    and before[-1].isalpha()
                    and before[-1].islower()
                    and rules.plausible_name(name.group(), min_words=2)
                    and not rules.inside_proper_noun(before)
                    and not rules.after_address_word(line, name.start())
                ):
                    start = position + name.start()
                    results.append(self._result(PERSON, start, position + name.end(), 0.55))
            position += len(line) + 1
        return results


class BankAccountRecognizer(_RuleRecognizer):
    """IBAN (any country, ISO 13616 check), Moroccan RIB (24 digits) and French RIB (key
    checked)."""

    def __init__(self, supported_language: str) -> None:
        super().__init__(
            supported_entities=[BANK_ACCOUNT],
            name="BankAccountRecognizer",
            supported_language=supported_language,
        )

    def analyze(
        self, text: str, entities: list[str], nlp_artifacts: NlpArtifacts | None = None
    ) -> list[RecognizerResult]:
        results = []
        for match in rules.IBAN_CANDIDATE.finditer(text):
            iban = rules.longest_valid_iban(match.group())
            if iban is not None:
                results.append(
                    self._result(BANK_ACCOUNT, match.start(), match.start() + len(iban), 1.0)
                )
        for match in rules.MOROCCAN_RIB.finditer(text):
            results.append(self._result(BANK_ACCOUNT, match.start(), match.end(), 0.85))
        for match in rules.FRENCH_RIB.finditer(text):
            if rules.french_rib_valid(match.group()):
                results.append(self._result(BANK_ACCOUNT, match.start(), match.end(), 0.9))
        return results


class EmailRecognizer(_RuleRecognizer):
    def __init__(self, supported_language: str) -> None:
        super().__init__(
            supported_entities=[EMAIL_ADDRESS],
            name="EmailRecognizer",
            supported_language=supported_language,
        )

    def analyze(
        self, text: str, entities: list[str], nlp_artifacts: NlpArtifacts | None = None
    ) -> list[RecognizerResult]:
        return [
            self._result(EMAIL_ADDRESS, m.start(), m.end(), 0.9) for m in rules.EMAIL.finditer(text)
        ]
