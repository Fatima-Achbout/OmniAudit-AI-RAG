"""Generate the annotated evaluation sets of personal-data masking (``data/pii_*``).

Each set is the page text of synthetic documents already in the repository (native PDFs only,
read by the service's own reader) with personal data lines inserted at random line breaks. Every
span of personal data is known by construction: the inserted values, and the three values the
evaluation-set generator itself writes (``KNOWN_VALUES``). The text also gets lines that look like
personal data but are not (a department after ``Contact :``, a document number), to measure
over-masking.

The sets share no name, no phone or account format and no sentence. ``pii_dev`` is used to
write and correct the rules. ``pii_test`` was generated before the detector was run on any of
these texts and run once; the rules were then corrected on it (it is development data since).
``pii_test2`` was generated and frozen before that correction, and is run once. The file hashes
are recorded in docs/privacy.md. ``pii_test2`` reuses the eval documents as page text (already
seen); only its inserted lines are new.

Usage, from the repository root::

    python -m doc_service.tools.make_pii_eval
"""

import hashlib
import json
import random
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from doc_service.app.extraction.document import read_document

DATA = Path(__file__).resolve().parents[1] / "data"

KNOWN_VALUES = (
    ("PERSON", "Karim Alaoui"),
    ("PHONE", "+212 5 39 34 12 78"),
    ("BANK_ACCOUNT", "011 640 0001234567890123 45"),
)
"""Personal data written by tools/make_eval_set.py in the eval, eval2 and eval3 documents."""

Slot = tuple[str, str]
"""(type, value) of a personal value, or ("", text) for plain text."""


# --- Values -----------------------------------------------------------------------------------


def _digits(rng: random.Random, n: int) -> str:
    return "".join(rng.choice("0123456789") for _ in range(n))


def _pairs(digits: str, sep: str = " ") -> str:
    return sep.join(digits[i : i + 2] for i in range(0, len(digits), 2))


def _iban(country: str, bban: str) -> str:
    numeric = "".join(str(int(c, 36)) for c in bban + country + "00")
    check = 98 - int(numeric) % 97
    compact = f"{country}{check:02d}{bban}"
    return " ".join(compact[i : i + 4] for i in range(0, len(compact), 4))


def _french_rib(rng: random.Random) -> tuple[str, str, str, str]:
    bank, branch, account = _digits(rng, 5), _digits(rng, 5), _digits(rng, 11)
    key = 97 - (89 * int(bank) + 15 * int(branch) + 3 * int(account)) % 97
    return bank, branch, account, f"{key:02d}"


def _moroccan_rib(rng: random.Random) -> str:
    return rng.choice(("011", "007", "145", "230", "050")) + _digits(rng, 21)


@dataclass(frozen=True)
class Pools:
    first_names: tuple[str, ...]
    last_names: tuple[str, ...]
    titles: tuple[str, ...]
    name_formats: tuple[Callable[[str, str], str], ...]
    phones: tuple[Callable[[random.Random], str], ...]
    banks: tuple[Callable[[random.Random], str], ...]
    email_domains: tuple[str, ...]
    email_formats: tuple[Callable[[str, str], str], ...]
    bank_names: tuple[str, ...]


def _ascii(text: str) -> str:
    return text.lower().replace(" ", "").replace("é", "e").replace("ï", "i")


DEV_POOLS = Pools(
    first_names=("Salma", "Youssef", "Nadia", "Hamza", "Imane", "Omar", "Leila", "Mehdi"),
    last_names=("Bennani", "El Idrissi", "Tazi", "Berrada", "Chraibi", "Amrani", "Lahlou"),
    titles=("M.", "Mme", "Mr", "Mrs"),
    name_formats=(
        lambda first, last: f"{first} {last}",
        lambda first, last: f"{first} {last}",
        lambda first, last: f"{last.upper()} {first}",
    ),
    phones=(
        lambda r: "+212 6 " + _pairs(_digits(r, 8)),
        lambda r: "06 " + _pairs(_digits(r, 8)),
        lambda r: "05 22 " + _pairs(_digits(r, 6)),
        lambda r: "0522-" + _pairs(_digits(r, 6), "-"),
    ),
    banks=(
        lambda r: (lambda d: f"{d[:3]} {d[3:6]} {d[6:22]} {d[22:]}")(_moroccan_rib(r)),
        lambda r: _iban("FR", "".join(_french_rib(r))),
    ),
    email_domains=("atlas-bureau.ma", "medina-papeterie.ma", "horizon-distribution.com"),
    email_formats=(
        lambda first, last: f"{_ascii(first)}.{_ascii(last)}",
        lambda first, last: f"{_ascii(first)[0]}.{_ascii(last)}",
    ),
    bank_names=("Attijariwafa Bank Rabat", "BMCE Bank Casablanca", "Crédit du Maroc Fès"),
)

TEST_POOLS = Pools(
    first_names=(
        "Khadija",
        "Rachid",
        "Sanae",
        "Anas",
        "Zineb",
        "Hicham",
        "Meryem",
        "Adil",
        "Claire",
        "Thomas",
        "Sarah",
        "James",
    ),
    last_names=(
        "Benjelloun",
        "Ouazzani",
        "Sqalli",
        "Kettani",
        "Belkadi",
        "Ait Lahcen",
        "Dupont",
        "Martin",
        "Smith",
        "Moreau",
    ),
    titles=("M.", "Mme", "Mlle", "Ms", "Dr"),
    name_formats=(
        lambda first, last: f"{first} {last}",
        lambda first, last: f"{last.upper()} {first}",
        lambda first, last: f"{first[0]}. {last}",
        lambda first, last: f"{first} {last.upper()}",
    ),
    phones=(
        lambda r: "+212 (0)5 37 " + _pairs(_digits(r, 6)),
        lambda r: "06." + _pairs(_digits(r, 8), "."),
        lambda r: "+33 1 " + _pairs(_digits(r, 8)),
        lambda r: "+2126" + _digits(r, 8),
        lambda r: "0537 " + _pairs(_digits(r, 6)),
    ),
    banks=(
        lambda r: _iban("MA", _moroccan_rib(r)),
        lambda r: _moroccan_rib(r),
        lambda r: " ".join(_french_rib(r)),
        lambda r: (
            lambda d: f"{d[:3]} {d[3:6]} {d[6:10]} {d[10:14]} {d[14:18]} {d[18:22]} {d[22:]}"
        )(_moroccan_rib(r)),
    ),
    email_domains=("gmail.com", "menara.ma", "sqalli-conseil.ma", "outlook.fr"),
    email_formats=(
        lambda first, last: f"{_ascii(first)}{_ascii(last)}",
        lambda first, last: f"{_ascii(last)}.{_ascii(first)}",
        lambda first, last: f"{_ascii(first)}_{_ascii(last)}26",
    ),
    bank_names=("CIH Bank Marrakech", "Société Générale Maroc", "Bank of Africa Agadir"),
)

TEST2_POOLS = Pools(
    first_names=(
        "Fatima-Zahra",
        "Mohamed",
        "Ilyas",
        "Houda",
        "Yassine",
        "Ghita",
        "Soufiane",
        "Asmae",
        "Pierre",
        "Julie",
        "Emma",
        "David",
    ),
    last_names=(
        "Alami",
        "Bensouda",
        "El Mansouri",
        "Naciri",
        "Tahiri",
        "Filali",
        "Zniber",
        "Lefebvre",
        "Garcia",
        "Brown",
        "Rousseau",
    ),
    titles=("Monsieur", "Madame", "Mr.", "Mme.", "Pr"),
    name_formats=(
        lambda first, last: f"{first} {last}",
        lambda first, last: f"{last.upper()} {first}",
        lambda first, last: f"{first[0]}. {last}",
        lambda first, last: f"{first} {last.upper()}",
    ),
    phones=(
        lambda r: "+212 6-" + _pairs(_digits(r, 8), "-"),
        lambda r: "(+212) 522 " + _pairs(_digits(r, 6)),
        lambda r: "00212 6 " + _pairs(_digits(r, 8)),
        lambda r: "05 22-" + _pairs(_digits(r, 6), "-"),
        lambda r: "+33 6 " + _pairs(_digits(r, 8)),
        lambda r: "07 " + _pairs(_digits(r, 8)),
    ),
    banks=(
        lambda r: _iban("MA", _moroccan_rib(r)).replace(" ", ""),
        lambda r: (lambda d: f"{d[:3]}-{d[3:6]}-{d[6:22]}-{d[22:]}")(_moroccan_rib(r)),
        lambda r: _iban("ES", _digits(r, 20)),
        lambda r: _iban("FR", "".join(_french_rib(r))).replace(" ", ""),
    ),
    email_domains=("yahoo.fr", "zniber-freres.co.ma", "iam.net.ma", "hotmail.com"),
    email_formats=(
        lambda first, last: f"{_ascii(first)}.{_ascii(last)}",
        lambda first, last: f"{_ascii(first)[0].upper()}.{_ascii(last).upper()}",
        lambda first, last: f"{_ascii(first)}{_ascii(last)}1990",
        lambda first, last: f"{_ascii(first)}-{_ascii(last)}",
    ),
    bank_names=("Al Barid Bank Oujda", "Crédit Agricole du Maroc Meknès", "CFG Bank Rabat"),
)


# --- Lines ------------------------------------------------------------------------------------

Template = Callable[["Values"], list[Slot]]


class Values:
    """Draws the personal values of one inserted line."""

    def __init__(self, rng: random.Random, pools: Pools) -> None:
        self.rng, self.pools = rng, pools

    def name(self) -> Slot:
        first = self.rng.choice(self.pools.first_names)
        last = self.rng.choice(self.pools.last_names)
        return "PERSON", self.rng.choice(self.pools.name_formats)(first, last)

    def title(self) -> str:
        return self.rng.choice(self.pools.titles)

    def phone(self) -> Slot:
        return "PHONE", self.rng.choice(self.pools.phones)(self.rng)

    def bank(self) -> Slot:
        return "BANK_ACCOUNT", self.rng.choice(self.pools.banks)(self.rng)

    def bank_name(self) -> str:
        return self.rng.choice(self.pools.bank_names)

    def email(self) -> Slot:
        first = self.rng.choice(self.pools.first_names)
        last = self.rng.choice(self.pools.last_names)
        local = self.rng.choice(self.pools.email_formats)(first, last)
        return "EMAIL", f"{local}@{self.rng.choice(self.pools.email_domains)}"


def _t(text: str) -> Slot:
    return "", text


DEV_TEMPLATES: tuple[Template, ...] = (
    lambda v: [_t(f"Réceptionné par : {v.title()} "), v.name()],
    lambda v: [_t("Received by: "), v.name()],
    lambda v: [_t("Contact : "), v.name(), _t(" - Tél : "), v.phone()],
    lambda v: [_t("Contact: "), v.name(), _t(" | "), v.email()],
    lambda v: [_t("GSM : "), v.phone()],
    lambda v: [_t("Email : "), v.email()],
    lambda v: [_t("RIB : "), v.bank(), _t(f" - {v.bank_name()}")],
    lambda v: [_t("IBAN : "), v.bank()],
    lambda v: [_t("Livré par : "), v.name(), _t(" (chauffeur)")],
    lambda v: [_t("Attn: "), v.name()],
    lambda v: [v.name()],
)
TEST_TEMPLATES: tuple[Template, ...] = (
    lambda v: [_t(f"Signé par {v.title()} "), v.name(), _t(", responsable achats")],
    lambda v: [
        _t("Pour toute question, contactez "),
        v.name(),
        _t(" au "),
        v.phone(),
        _t(" ou par e-mail à "),
        v.email(),
        _t("."),
    ],
    lambda v: [_t("Approved by: "), v.name(), _t(" ("), v.email(), _t(")")],
    lambda v: [_t(f"Coordonnées bancaires : {v.bank_name()} — compte n° "), v.bank()],
    lambda v: [_t("Driver: "), v.name(), _t(" – mobile "), v.phone()],
    lambda v: [_t("Magasinier : "), v.name()],
    lambda v: [_t("Visa du responsable : "), v.name()],
    lambda v: [_t("Tél. direct "), v.phone(), _t(" / Fax "), v.phone()],
    lambda v: [_t("Virement sur le compte "), v.bank()],
    lambda v: [_t("Prepared by "), v.name(), _t(", Accounts Payable")],
    lambda v: [v.name(), _t(" — "), v.email()],
)
DEV_DECOYS = (
    "Contact : Service comptabilité",
    "Réceptionné par : Magasin central",
    "Livré par : Transports Atlas SARL",
    "Réf. client : CL-2026-0412",
    "Code fournisseur : 0004512",
    "Received by: Main Warehouse",
)
TEST_DECOYS = (
    "Approved by: Purchasing Department",
    "Contact : Direction Financière",
    "N° de lot : 2026-118734",
    "Commande n° 0012-77881",
    "Attn: Accounts Payable",
    "Signé par : Le Directeur Général",
    "Magasinier : Dépôt Sud",
    "Dossier 2026/04587 - Tél. standard voir en-tête",
)
TEST2_TEMPLATES: tuple[Template, ...] = (
    lambda v: [_t("Nom : "), v.name(), _t(" / Tél : "), v.phone()],
    lambda v: [_t("Livreur : "), v.name(), _t("    Réceptionnaire : "), v.name()],
    lambda v: [
        _t("Merci de joindre "),
        v.name(),
        _t(" ("),
        v.phone(),
        _t(") pour toute réclamation."),
    ],
    lambda v: [_t(f"Interlocuteur commercial : {v.title()} "), v.name(), _t(" - "), v.email()],
    lambda v: [_t("Paiement par virement : "), v.bank(), _t(f" ({v.bank_name()})")],
    lambda v: [_t("Responsable du dépôt: "), v.name()],
    lambda v: [_t("Please contact "), v.name(), _t(" at "), v.email(), _t(" or "), v.phone()],
    lambda v: [_t("Checked by "), v.name(), _t(" on 12/11/2026")],
    lambda v: [_t(f"{v.title()} "), v.name()],
    lambda v: [_t("Bénéficiaire : "), v.name(), _t(" — RIB "), v.bank()],
    lambda v: [_t("Fax : "), v.phone()],
    lambda v: [_t("IBAN "), v.bank()],
)
TEST2_DECOYS = (
    "M. le Responsable des achats",
    "Madame la Directrice Financière",
    "Contact : Plateforme Ouest",
    "Code article : 0522001144",
    "Livreur : Messagerie Express",
    "Checked by Quality Control",
    "Réf. dossier : 2026/77/0612",
    "Imprimé le 05.12.2026 à 10:42",
)


@dataclass(frozen=True)
class PiiSet:
    name: str
    seed: int
    sources: tuple[str, ...]
    pools: Pools
    templates: tuple[Template, ...]
    decoys: tuple[str, ...]

    @property
    def path(self) -> Path:
        return DATA / self.name / "pages.json"


SETS = {
    "pii_dev": PiiSet(
        "pii_dev", 20261204, ("samples", "eval", "eval2"), DEV_POOLS, DEV_TEMPLATES, DEV_DECOYS
    ),
    "pii_test": PiiSet("pii_test", 20261205, ("eval3",), TEST_POOLS, TEST_TEMPLATES, TEST_DECOYS),
    "pii_test2": PiiSet(
        "pii_test2",
        20261206,
        ("eval", "eval2", "eval3"),
        TEST2_POOLS,
        TEST2_TEMPLATES,
        TEST2_DECOYS,
    ),
}


# --- Assembly ---------------------------------------------------------------------------------


def _known_spans(text: str) -> list[dict]:
    spans = []
    for pii_type, value in KNOWN_VALUES:
        start = text.find(value)
        while start >= 0:
            spans.append({"type": pii_type, "start": start, "end": start + len(value)})
            start = text.find(value, start + 1)
    return spans


def _insert(lines: list[str], spans_by_line: dict[int, list[dict]], at: int, slots: list[Slot]):
    """Insert one line made of ``slots`` before line ``at``; spans are relative to the line."""
    text, spans = "", []
    for pii_type, value in slots:
        if pii_type:
            spans.append({"type": pii_type, "start": len(text), "end": len(text) + len(value)})
        text += value
    lines.insert(at, text)
    shifted = {(i + 1 if i >= at else i): s for i, s in spans_by_line.items()}
    shifted[at] = spans
    return shifted


def _page(text: str, rng: random.Random, spec: PiiSet, insertions: int) -> dict:
    lines = text.split("\n")
    offsets, position = [], 0
    for line in lines:
        offsets.append(position)
        position += len(line) + 1
    spans_by_line: dict[int, list[dict]] = {}
    for span in _known_spans(text):
        index = max(i for i, o in enumerate(offsets) if o <= span["start"])
        spans_by_line.setdefault(index, []).append(
            {**span, "start": span["start"] - offsets[index], "end": span["end"] - offsets[index]}
        )
    values = Values(rng, spec.pools)
    for _ in range(insertions):
        at = rng.randint(1, len(lines))
        if rng.random() < 0.25:
            slots: list[Slot] = [_t(rng.choice(spec.decoys))]
        else:
            slots = rng.choice(spec.templates)(values)
        spans_by_line = _insert(lines, spans_by_line, at, slots)
    page_spans, position = [], 0
    for index, line in enumerate(lines):
        for span in spans_by_line.get(index, []):
            page_spans.append(
                {**span, "start": span["start"] + position, "end": span["end"] + position}
            )
        position += len(line) + 1
    return {"text": "\n".join(lines), "spans": page_spans}


def build(spec: PiiSet) -> list[dict]:
    rng = random.Random(spec.seed)
    pages = []
    for source in spec.sources:
        for pdf in sorted((DATA / source).glob("*.pdf")):
            if pdf.stem.endswith("_scan"):
                continue
            document = read_document(pdf.read_bytes())
            for page in document.pages:
                entry = _page(page.text, rng, spec, rng.randint(1, 4))
                pages.append({"document": f"{source}/{pdf.stem}", "page": page.number, **entry})
    for entry in pages:
        for span in entry["spans"]:
            assert entry["text"][span["start"] : span["end"]].strip(), span
    return pages


def main() -> None:
    for spec in SETS.values():
        pages = build(spec)
        spec.path.parent.mkdir(parents=True, exist_ok=True)
        data = json.dumps(pages, ensure_ascii=False, indent=1) + "\n"
        spec.path.write_bytes(data.encode("utf-8"))
        spans = sum(len(p["spans"]) for p in pages)
        digest = hashlib.sha256(data.encode("utf-8")).hexdigest()
        print(f"{spec.name}: {len(pages)} pages, {spans} spans, sha256 {digest}")


if __name__ == "__main__":
    main()
