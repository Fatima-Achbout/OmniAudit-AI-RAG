"""Arithmetic and date consistency of a typed document.

A failed check is reported as a ``warning`` issue and every ``ok`` field it involves becomes
``uncertain``: the check cannot tell which printed value is wrong, and no value is changed or
recomputed. A check whose inputs are not all readable (``missing`` or ``invalid``) is skipped;
those fields already have their own issue.
"""

from collections import defaultdict
from collections.abc import Callable, Iterable
from decimal import ROUND_HALF_UP, Decimal

from doc_service.app.schemas.result import Issue
from doc_service.app.validation.draft import Draft
from doc_service.app.validation.rules import describe

CENT = Decimal("0.01")
PRICED_TYPES = ("invoice", "purchase_order")
DATE_ORDER = {
    "invoice": ("invoice_date", "due_date"),
    "purchase_order": ("po_date", "expected_delivery_date"),
}
"""(earlier, later) date pairs: the second may not be before the first."""


def cents(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def run_checks(document_type: str, drafts: dict[str, Draft], line_count: int) -> list[Issue]:
    issues: list[Issue] = []

    def value(path: str) -> object:
        draft = drafts[f"document.{path}"]
        return draft.value if draft.readable else None

    def fail(code: str, message: str, paths: Iterable[str], field_path: str) -> None:
        for path in paths:
            drafts[f"document.{path}"].doubt()
        issues.append(
            Issue(
                code=code, severity="warning", message=message, field_path=f"document.{field_path}"
            )
        )

    if document_type in PRICED_TYPES:
        _check_lines(value, fail, line_count)
        _check_totals(value, fail, line_count)
    if document_type in DATE_ORDER:
        earlier, later = DATE_ORDER[document_type]
        first, second = value(earlier), value(later)
        if first is not None and second is not None and second < first:
            fail(
                "date_order",
                f"{_name(later)} {second.isoformat()} is before {_name(earlier).lower()} "
                f"{first.isoformat()}.",
                (earlier, later),
                later,
            )
    return issues


def _check_lines(value: Callable, fail: Callable, line_count: int) -> None:
    for index in range(line_count):
        line = f"lines[{index}]"
        quantity, price, total = (
            value(f"{line}.{name}") for name in ("quantity", "unit_price", "line_total_excl_tax")
        )
        if None in (quantity, price, total):
            continue
        expected = cents(quantity * price)
        if expected != total:
            fail(
                "line_total_mismatch",
                f"Line {index + 1}: {quantity} × {price} = {expected}, but the printed line "
                f"total is {total}.",
                (f"{line}.quantity", f"{line}.unit_price", f"{line}.line_total_excl_tax"),
                f"{line}.line_total_excl_tax",
            )


def _check_totals(value: Callable, fail: Callable, line_count: int) -> None:
    excl, tax, incl = (
        value(f"totals.{name}") for name in ("total_excl_tax", "total_tax", "total_incl_tax")
    )
    line_totals = [value(f"lines[{i}].line_total_excl_tax") for i in range(line_count)]
    rates = [value(f"lines[{i}].tax_rate_percent") for i in range(line_count)]
    lines_readable = line_count > 0 and None not in line_totals

    if lines_readable and excl is not None and sum(line_totals) != excl:
        fail(
            "subtotal_mismatch",
            f"The {line_count} line totals add up to {sum(line_totals)}, but the printed total "
            f"excluding tax is {excl}.",
            ("totals.total_excl_tax",),
            "totals.total_excl_tax",
        )
    if lines_readable and None not in rates and tax is not None:
        accepted = tax_amounts(line_totals, rates)
        if tax not in accepted:
            fail(
                "tax_mismatch",
                f"The printed total tax is {tax}, but the line totals and tax rates give "
                f"{accepted[0]}.",
                ("totals.total_tax",),
                "totals.total_tax",
            )
    if excl is not None and tax is not None and incl is not None and excl + tax != incl:
        fail(
            "total_mismatch",
            f"Total excluding tax {excl} + total tax {tax} = {excl + tax}, but the printed total "
            f"including tax is {incl}.",
            ("totals.total_excl_tax", "totals.total_tax", "totals.total_incl_tax"),
            "totals.total_incl_tax",
        )


def tax_amounts(line_totals: list[Decimal], rates: list[Decimal]) -> list[Decimal]:
    """Total tax under the three usual rounding practices, document level first.

    Tax rounded once for the document, once per rate, or once per line: each is correct
    accounting, and they can differ by a few cents. A printed total equal to any of them is
    consistent.
    """
    bases: dict[Decimal, Decimal] = defaultdict(Decimal)
    for total, rate in zip(line_totals, rates, strict=True):
        bases[rate] += total
    document = cents(sum((base * rate / 100 for rate, base in bases.items()), Decimal(0)))
    per_rate = sum((cents(base * rate / 100) for rate, base in bases.items()), Decimal(0))
    per_line = sum(
        (cents(total * rate / 100) for total, rate in zip(line_totals, rates, strict=True)),
        Decimal(0),
    )
    return [document, per_rate, per_line]


def _name(path: str) -> str:
    return describe(f"document.{path}")
