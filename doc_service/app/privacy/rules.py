"""Dedicated rules of the personal data detector (French and English).

Written before measuring, then corrected on the annotated sets ``pii_dev`` and ``pii_test``
(never on ``pii_test2``); docs/privacy.md lists the corrections.

Presidio's spaCy recogniser finds person names, but the small French and English models also
tag column labels, product words and company names as persons on business documents. These
rules (1) find names from their context (a civility title, a label such as ``Réceptionné par``)
and (2) decide whether a name proposed by the model is plausible. Bank accounts, phone context
and e-mail addresses are rules as well. docs/privacy.md lists what they cover and what they do
not.
"""

import re
import unicodedata

from doc_service.app.classification.rules import EXCLUDED_TITLES, LABELS, TITLES, normalise
from doc_service.app.fields import labels as field_labels

# --- Name shape -------------------------------------------------------------------------------

_UPPER = "A-ZÀ-ÖØ-Þ"
_LOWER = "a-zß-öø-ÿ"
_TITLE_TOKEN = rf"[{_UPPER}][{_LOWER}]+(?:[-'’][{_UPPER}{_LOWER}][{_LOWER}]*)*"
_CAPS_TOKEN = rf"[{_UPPER}]{{3,}}(?:[-'’][{_UPPER}]+)*"
PARTICLES = frozenset({"de", "du", "des", "d", "el", "al", "ben", "bin", "ibn", "ait", "la", "le"})
_PARTICLE = "|".join(
    p for w in sorted(PARTICLES, key=len, reverse=True) for p in (w, w.capitalize(), w.upper())
)
_LEADING_PARTICLE = "|".join(
    p for w in sorted(PARTICLES - {"d"}, key=len, reverse=True) for p in (w.capitalize(), w.upper())
)
_TOKEN = rf"(?:{_TITLE_TOKEN}|{_CAPS_TOKEN})"
_INITIAL = rf"[{_UPPER}]\.(?:-[{_UPPER}]\.)?"
_NAME = (
    rf"(?:{_INITIAL}[ ])?(?:(?:{_LEADING_PARTICLE})[ ])?{_TOKEN}"
    rf"(?:[ ](?:(?:{_PARTICLE})[ ])?{_TOKEN}){{0,3}}"
    rf"(?![{_UPPER}{_LOWER}])"
)
NAME = re.compile(_NAME)
"""One to four capitalised words (``Karim Alaoui``, ``ALAOUI Karim``, ``Salma Ben Ali``), words
in capitals having three letters or more (``Full HD`` is not a name), particles allowed between
them in any case (``Hamid el Fassi``, ``EL IDRISSI Mehdi`` before the first word), possibly after
an initial (``K. Benjelloun``, ``J.-P. Martin``)."""
NAME_IN_TEXT = re.compile(rf"(?<![{_UPPER}{_LOWER}0-9.'’-]){_NAME}")
"""``NAME`` starting at a word boundary, to search inside a sentence."""

_TITLE_CASE = re.compile(rf"^{_TITLE_TOKEN}$")

# --- Vocabulary that is not a name -----------------------------------------------------------

_ORGANISATION_WORDS = """
sarl sarlau sa sas sasu snc eurl ste ltd llc inc plc gmbh co corp company compagnie cie group
groupe holding societe entreprise ets etablissements banque bank magasin depot service services
distribution industrie industries hotel hotels papeterie bureau bureautique transport transports
logistique logistics trading import export consulting solutions maroc morocco international
technologies systems office central centrale centre center agence direction departement
department atelier usine fournitures equipements materiel electro informatique cooperative warehouse
entrepot
"""
_ROLE_WORDS = """
directeur directrice general generale responsable chef manager president presidente gerant
gerante adjoint adjointe assistant assistante comptable
"""
"""Job titles: ``Le Directeur Général`` is a role, not a name."""
_ADDRESS_WORDS = """
rue avenue av boulevard bd place route quartier residence immeuble lotissement angle zone km bp
cedex street road floor etage appartement parc industriel industrielle cite hay douar lot
"""
_DOCUMENT_WORDS = """
signature cachet visa page tel telephone phone fax gsm mobile email rib iban swift bic compte
account banque bank nom name prenom contact attention objet adresse address ville city pays
country designation description quantite qte montant prix total ht ttc tva remise conditions
paiement payment reglement livraison delivery reception commande order facture invoice bon note
date echeance merci thank
"""


def _words_of(phrases: object) -> set[str]:
    words: set[str] = set()
    if isinstance(phrases, str):
        words.update(phrases.split())
    elif isinstance(phrases, dict):
        for value in phrases.values():
            words |= _words_of(value)
    elif isinstance(phrases, tuple | list | frozenset | set):
        for value in phrases:
            words |= _words_of(value)
    return words


def _business_words() -> frozenset[str]:
    words = _words_of((_ORGANISATION_WORDS, _ROLE_WORDS, _ADDRESS_WORDS, _DOCUMENT_WORDS))
    words |= _words_of((TITLES, LABELS, EXCLUDED_TITLES))
    for name in dir(field_labels):
        value = getattr(field_labels, name)
        if name.isupper() and isinstance(value, tuple | dict):
            words |= {w for w in _words_of(value) if not w.isdigit()}
    return frozenset(w for w in words if len(w) > 1)


BUSINESS_WORDS = _business_words()
"""Words of the document vocabulary (labels, titles, organisation and address words): a span
containing one of them is not taken as a person's name."""

STREET_WORDS = frozenset(_words_of(_ADDRESS_WORDS))
"""A name after one of these, in the same segment, is a place (``boulevard Mohammed VI``,
``Zone industrielle Sidi Ghanem``)."""

SEGMENT_BREAK = re.compile(r"[ ]+[—–|/-][ ]+|[,;()]|[ ]{2,}|\t")
"""What separates the parts of a line: a dash, bar or slash between spaces, a comma, a
semicolon, brackets, a run of spaces (``Hicham Martin — h.martin@...``)."""


def segments(line: str) -> list[tuple[int, str]]:
    """(offset in the line, text) of each part of the line, stripped, empty parts left out."""
    parts, start = [], 0
    for separator in [*SEGMENT_BREAK.finditer(line), None]:
        end = len(line) if separator is None else separator.start()
        text = line[start:end]
        if text.strip():
            parts.append((start + len(text) - len(text.lstrip()), text.strip()))
        if separator is not None:
            start = separator.end()
    return parts


CONNECTORS = frozenset({"of", "and", "de", "du", "des", "d", "la", "le", "et", "&"})
"""Words that join the parts of an organisation name (``Bank of Africa``, ``Crédit du Maroc``)."""


def inside_proper_noun(words_before: list[str]) -> bool:
    """``Bank of Africa Agadir``: a capitalised word then a connector come right before, so the
    capitalised words that follow continue a name already started (an organisation)."""
    return (
        len(words_before) >= 2
        and words_before[-1].casefold() in CONNECTORS
        and words_before[-2][:1].isupper()
    )


def after_address_word(line: str, offset: int) -> bool:
    """An address word earlier in the segment of ``line`` that holds ``offset``: what follows
    is a place, not a person."""
    start = 0
    for separator in SEGMENT_BREAK.finditer(line, 0, offset):
        start = separator.end()
    words = (w.strip(",.:").casefold() for w in fold(line[start:offset]).split())
    return any(w in STREET_WORDS for w in words)


def plausible_name(span: str, *, min_words: int) -> bool:
    """A person's name: capitalised words only, none from the document vocabulary, at least
    one in title case (``Karim``), ``min_words`` words or more (particles not counted)."""
    if NAME.fullmatch(span) is None:
        return False
    words = [w for w in span.split() if w.lower() not in PARTICLES]
    if len(words) < min_words:
        return False
    if any(normalise(w) in BUSINESS_WORDS for w in words):
        return False
    if any(set(normalise(w).split()) & BUSINESS_WORDS for w in words):
        return False
    return min_words == 1 or any(_TITLE_CASE.match(w) for w in words)


# --- Name contexts ----------------------------------------------------------------------------


def _fold_table() -> dict[int, str]:
    """Accented Latin letters to their base letter, one character for one (offsets kept)."""
    table: dict[int, str] = {}
    for code in range(0xC0, 0x250):
        char = chr(code)
        base = unicodedata.normalize("NFKD", char)[0]
        if base != char and base.isascii() and base.isalpha():
            table[code] = base
    return table


_FOLD = _fold_table()


def fold(text: str) -> str:
    """Accents removed, character for character, so that offsets stay those of ``text``."""
    return text.translate(_FOLD)


TITLE_CONTEXT = re.compile(
    r"(?<![A-Za-z])(?:M\.|Mr\.?|Mme\.?|Mlle\.?|Mrs\.?|Ms\.?|Dr\.?|Pr\.?"
    r"|Monsieur|Madame|Mademoiselle)[ ]+"
)
"""A civility title: the name that follows it may be a single word (``M. Alaoui``)."""

_BY_LABELS = (
    "receptionne par",
    "receptionnee par",
    "recu par",
    "recue par",
    "livre par",
    "livree par",
    "signe par",
    "controle par",
    "verifie par",
    "etabli par",
    "prepare par",
    "approuve par",
    "valide par",
    "vise par",
    "redige par",
    "demande par",
    "received by",
    "delivered by",
    "signed by",
    "checked by",
    "verified by",
    "prepared by",
    "approved by",
    "authorised by",
    "authorized by",
    "requested by",
    "a l'attention de",
    "a l attention de",
    "attn",
)
_ROLE_LABELS = (
    "contact",
    "personne a contacter",
    "interlocuteur",
    "responsable",
    "receptionnaire",
    "signataire",
    "nom du signataire",
    "nom",
    "nom et prenom",
    "chauffeur",
    "livreur",
    "magasinier",
    "representant",
    "commercial",
    "gerant",
    "attention",
    "contact person",
    "name",
    "driver",
    "storekeeper",
    "representative",
    "sales representative",
    "signatory",
)


def _label_pattern(labels: tuple[str, ...], separator: str) -> re.Pattern[str]:
    alternatives = "|".join(
        re.escape(label).replace(r"\ ", "[ ]+") for label in sorted(labels, key=len, reverse=True)
    )
    return re.compile(rf"(?<![A-Za-z])(?:{alternatives}){separator}", re.IGNORECASE)


BY_CONTEXT = _label_pattern(_BY_LABELS, r"[ ]*[:.\-–]?[ ]*")
"""``Réceptionné par`` and the like: a separator is optional."""
ROLE_CONTEXT = _label_pattern(_ROLE_LABELS, r"[ ]*[:\-–][ ]*")
"""``Contact``, ``Chauffeur`` and the like: only with a separator, these words are frequent."""

# --- Phones -----------------------------------------------------------------------------------

PHONE_CONTEXT = re.compile(
    r"(?<![A-Za-z])(?:tel|telephone|phone|fax|gsm|mobile|portable|mob|cell|standard)"
    r"(?![A-Za-z])",
    re.IGNORECASE,
)
"""Words announcing a phone number on the same line."""


_DATE = re.compile(r"\d{1,2}[./-]\d{1,2}[./-]\d{2,4}")
_NATIONAL = re.compile(r"0\d{9}")


def phone_shaped(candidate: str, before: str) -> bool:
    """A number found by the phone library is kept when it is written as a phone (``+212``,
    ``06 ...``, ``(0)``) or announced by a phone word earlier on its line. A date
    (``05-01-2027``), a number of fewer than 8 digits (``02-16`` in a reference), a document
    number (``2026-000123``) or an identifier written without separators (``004954159444272``)
    is not a phone; a number without separators must be a 10-digit national number
    (``0661234567``) or start with ``+``."""
    if _DATE.fullmatch(candidate) or sum(c.isdigit() for c in candidate) < 8:
        return False
    if candidate.isdigit() and _NATIONAL.fullmatch(candidate) is None:
        return False
    if candidate[:1] in "+0(":
        return True
    line_start = before.rfind("\n") + 1
    return PHONE_CONTEXT.search(fold(before[line_start:])) is not None


# --- Bank accounts ----------------------------------------------------------------------------

IBAN_CANDIDATE = re.compile(
    r"(?<![A-Z0-9])[A-Z]{2}\d{2}(?:[ ]?[A-Z0-9]{4}){2,7}(?:[ ]?[A-Z0-9]{1,3})?"
)
MOROCCAN_RIB = re.compile(
    r"(?<!\d)\d{3}[ ]?\d{3}[ ]?(?:\d{16}|\d{4}[ ]\d{4}[ ]\d{4}[ ]\d{4})[ ]?\d{2}(?!\d)"
)
"""24 digits: bank (3), town (3), account (16), key (2); the key is not checked."""
FRENCH_RIB = re.compile(r"(?<![0-9A-Z])\d{5}[ ]\d{5}[ ][0-9A-Z]{11}[ ]\d{2}(?![0-9A-Z])")
"""Bank (5), branch (5), account (11), key (2), separated by spaces; the key is checked."""


def iban_valid(candidate: str) -> bool:
    """ISO 13616 check: moving the first four characters to the end, the number is 1 mod 97."""
    compact = candidate.replace(" ", "")
    if not 15 <= len(compact) <= 34:
        return False
    digits = "".join(str(int(c, 36)) for c in compact[4:] + compact[:4])
    return int(digits) % 97 == 1


def longest_valid_iban(candidate: str) -> str | None:
    """The candidate, or the longest prefix of it ending at a group boundary, that is valid:
    the pattern may swallow a following word (``... 4921 BANQUE``)."""
    groups = candidate.split(" ")
    if len(groups) == 1:
        return candidate if iban_valid(candidate) else None
    for end in range(len(groups), 2, -1):
        prefix = " ".join(groups[:end])
        if iban_valid(prefix):
            return prefix
    return None


_LETTER_DIGITS = {
    **{c: d for c, d in zip("ABCDEFGHI", "123456789", strict=True)},
    **{c: d for c, d in zip("JKLMNOPQR", "123456789", strict=True)},
    **{c: d for c, d in zip("STUVWXYZ", "23456789", strict=True)},
}


def french_rib_valid(candidate: str) -> bool:
    """Key = 97 - (89 x bank + 15 x branch + 3 x account) mod 97, letters as digits."""
    bank, branch, account, key = candidate.split()
    account_digits = "".join(_LETTER_DIGITS.get(c, c) for c in account)
    total = 89 * int(bank) + 15 * int(branch) + 3 * int(account_digits)
    return 97 - total % 97 == int(key)


# --- E-mail addresses -------------------------------------------------------------------------

EMAIL = re.compile(r"(?<![\w.+-])[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
"""A plain pattern: Presidio's own e-mail recogniser may download the public suffix list."""
