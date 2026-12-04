"""Table columns, and the naming of columns whose title the rules do not know.

A header row may print titles the dictionaries do not know (``Nature``, ``Cpt``, ``Somme``).
Such a column used to be kept without a name and its cells left out. It is
now named from what its cells contain, over the item rows below the header, by these rules:

- **arithmetic**: three numeric columns where quantity × unit price = line total, to the cent,
  on at least two thirds of the rows where all three are read (invoice and purchase order).
  The line total is the one that holds the product; when two choices hold (every quantity is
  1), the rightmost column is the line total. Quantity and unit price give the same product:
  the unit price is the column printed with two decimals on more rows;
- **line numbers**: a first column of whole numbers that follow each other (1, 2, 3 ...);
- **rate**: a numeric column printed with ``%`` on every row;
- **received quantity** (goods received note): the only numeric column left, or the one that
  is not the titled ordered quantity, provided no other column without a name has cells that
  start with a number (``1,5 bidon``: OCR read a quantity and a unit as one cell);
- **text**: the text column with the longest cells is the description; a column of single
  tokens with a digit (``ECR-M8-100``) is the reference; a column of single short words
  (``pièce``) is the unit;
- **glued line numbers**: description cells that all start with 1, 2, 3 ... (OCR read the
  line-number column and the description as one line) are marked, and the number is left out
  of the description.

When the content cannot tell and a position is assumed, the column is marked ``guess``: the
quantity left of the unit price when both print the same decimals, the received quantity
right of the ordered one, a rate without ``%`` right of the unit price. Its cells are reported
``uncertain`` with the issue ``column_guessed``. A column no rule names keeps no name.
"""

import re
from dataclasses import dataclass, replace
from decimal import Decimal
from itertools import combinations
from typing import Literal

from doc_service.app.validation.parse import parse_amount

How = Literal["title", "content", "guess"]
"""How a column got its name: its printed title, its content, or an assumed position."""

PRICED_TYPES = frozenset({"invoice", "purchase_order"})
CENT = Decimal("0.01")
_TWO_DECIMALS = re.compile(r"\d[.,]\d\d\s*\D*$")
_TOKEN = re.compile(r"\S+")
_UNIT_WORD = re.compile(r"[^\W\d_][^\W\d_.²³]*\.?[²³]?")
MAX_UNIT_LENGTH = 10
MIN_DESCRIPTION_LENGTH = 6
"""Mean length of the cells of a description column, in characters."""


@dataclass(frozen=True)
class Column:
    name: str | None  # None: a title the rules do not know, not named by its content either
    x0: float
    x1: float
    how: How = "title"
    numbered: bool = False
    """Description cells that start with the line number: OCR read the line-number column and
    the description as one line (``1 Toner noir``). The number is not part of the value."""


Body = list[dict[int, str]]
"""Item rows below a header: the text of each cell, by column position."""


def name_columns(kind: str, columns: list[Column], body: Body) -> list[Column]:
    """The columns, with names given by content to those without a title the rules know."""
    if not body:
        return columns
    if any(column.name is None for column in columns):
        table = _Table(columns, body)
        table.line_numbers()
        if kind in PRICED_TYPES:
            table.arithmetic()
            table.rate()
        else:
            table.received()
        table.texts()
        columns = table.result()
    return _numbered(columns, body)


def _numbered(columns: list[Column], body: Body) -> list[Column]:
    """The description column marked ``numbered`` when, on two item rows or more and without a
    line-number column, every description starts with a whole number followed by text, and
    these numbers follow each other from 1 or more (1, 2, 3 ...)."""
    index = next((i for i, c in enumerate(columns) if c.name == "description"), None)
    if index is None or len(body) < 2 or any(c.name == "line_number" for c in columns):
        return columns
    firsts = []
    for row in body:
        tokens = row.get(index, "").split()
        if len(tokens) < 2 or not tokens[0].isdigit():
            return columns
        firsts.append(int(tokens[0]))
    if firsts[0] < 1 or any(b != a + 1 for a, b in zip(firsts, firsts[1:], strict=False)):
        return columns
    return [replace(c, numbered=True) if i == index else c for i, c in enumerate(columns)]


class _Table:
    def __init__(self, columns: list[Column], body: Body):
        self.columns = columns
        self.body = body
        self.found: dict[int, tuple[str, How]] = {}
        self.cells = [[row[i] for row in body if i in row] for i in range(len(columns))]
        self.numbers = [[_number(text) for text in cells] for cells in self.cells]

    # ---------------------------------------------------------------- state

    def name(self, index: int) -> str | None:
        if self.columns[index].name is not None:
            return self.columns[index].name
        found = self.found.get(index)
        return None if found is None else found[0]

    def names(self) -> set[str]:
        return {name for i in range(len(self.columns)) if (name := self.name(i)) is not None}

    def free(self, index: int) -> bool:
        return self.name(index) is None

    def put(self, index: int, name: str, how: How) -> None:
        if self.free(index) and name not in self.names():
            self.found[index] = (name, how)

    def numeric(self, index: int) -> bool:
        """At least one cell, and at least 80 % of the cells read as numbers."""
        values = self.numbers[index]
        return bool(values) and sum(v is not None for v in values) >= 0.8 * len(values)

    def result(self) -> list[Column]:
        return [
            replace(column, name=self.found[i][0], how=self.found[i][1])
            if i in self.found
            else column
            for i, column in enumerate(self.columns)
        ]

    # ---------------------------------------------------------------- rules

    def line_numbers(self) -> None:
        if not self.columns or not self.free(0) or not self.numeric(0):
            return
        values = self.numbers[0]
        if None in values or any(v != v.to_integral_value() for v in values):
            return
        if all(b == a + 1 for a, b in zip(values, values[1:], strict=False)) and values[0] >= 1:
            self.put(0, "line_number", "content")

    def arithmetic(self) -> None:
        roles = ("quantity", "unit_price", "line_total_excl_tax")
        titled = {column.name for column in self.columns}
        if all(role in titled for role in roles):
            return
        candidates = [
            i
            for i in range(len(self.columns))
            if self.numeric(i) and self.name(i) in (None, *roles)
        ]
        best = None
        for trio in combinations(candidates, 3):
            for total in trio:
                pair = tuple(i for i in trio if i != total)
                if not self._fits(total, pair, roles):
                    continue
                score = self._products(pair, total)
                if score is None:
                    continue
                key = (score, total == max(trio))
                if best is None or key > best[0]:
                    best = (key, total, pair)
        if best is None:
            return
        _, total, (left, right) = best
        self.put(total, "line_total_excl_tax", "content")
        if self.name(left) == "quantity" or self.name(right) == "unit_price":
            quantity, price, how = left, right, "content"
        elif self.name(left) == "unit_price" or self.name(right) == "quantity":
            quantity, price, how = right, left, "content"
        else:
            decimals = self._two_decimals(left), self._two_decimals(right)
            if decimals[0] == decimals[1]:
                quantity, price, how = left, right, "guess"
            elif decimals[0] < decimals[1]:
                quantity, price, how = left, right, "content"
            else:
                quantity, price, how = right, left, "content"
        self.put(quantity, "quantity", how)
        self.put(price, "unit_price", how)

    def _fits(self, total: int, pair: tuple[int, int], roles: tuple[str, ...]) -> bool:
        """The titles already known agree with this choice of line total and pair."""
        if self.name(total) not in (None, roles[2]):
            return False
        pair_names = [self.name(i) for i in pair]
        if any(name not in (None, roles[0], roles[1]) for name in pair_names):
            return False
        known = [name for name in pair_names if name is not None]
        if len(known) != len(set(known)):
            return False
        # A role titled on a column outside this choice cannot be taken again.
        outside = {self.name(i) for i in range(len(self.columns)) if i not in (total, *pair)}
        return not outside & set(roles)

    def _products(self, pair: tuple[int, int], total: int) -> int | None:
        """Rows where the pair's product equals the total, or None if fewer than 2/3 do."""
        rows = [
            (self._number_at(pair[0], r), self._number_at(pair[1], r), self._number_at(total, r))
            for r in range(len(self.body))
        ]
        read = [(a, b, c) for a, b, c in rows if a is not None and b is not None and c is not None]
        matches = sum(abs(a * b - c) <= CENT for a, b, c in read)
        if not read or matches == 0 or 3 * matches < 2 * len(read):
            return None
        return matches

    def _number_at(self, index: int, row: int) -> Decimal | None:
        text = self.body[row].get(index)
        return None if text is None else _number(text)

    def _two_decimals(self, index: int) -> int:
        return sum(_TWO_DECIMALS.search(text) is not None for text in self.cells[index])

    def rate(self) -> None:
        if "tax_rate_percent" in self.names():
            return
        price = next((i for i in self.found if self.name(i) == "unit_price"), None)
        if price is None:
            price = next((i for i, c in enumerate(self.columns) if c.name == "unit_price"), None)
        for index in range(len(self.columns)):
            if not self.free(index) or not self.numeric(index):
                continue
            cells, values = self.cells[index], self.numbers[index]
            if all(text.rstrip().endswith("%") for text in cells):
                self.put(index, "tax_rate_percent", "content")
                return
            in_range = all(v is not None and 0 <= v <= 100 for v in values)
            if price is not None and index > price and in_range:
                self.put(index, "tax_rate_percent", "guess")
                return

    def received(self) -> None:
        names = self.names()
        if "quantity_received" in names:
            return
        candidates = [
            i
            for i in range(len(self.columns))
            if self.free(i)
            and self.numeric(i)
            and all(v is None or v >= 0 for v in self.numbers[i])
        ]
        others = [
            i
            for i in range(len(self.columns))
            if self.free(i) and i not in candidates and self._starts_with_numbers(i)
        ]
        if others:
            return  # another column also holds quantities, glued to a word: cannot tell
        if len(candidates) == 1:
            self.put(candidates[0], "quantity_received", "content")
        elif len(candidates) == 2 and "quantity_ordered" not in names:
            self.put(candidates[0], "quantity_ordered", "guess")
            self.put(candidates[1], "quantity_received", "guess")

    def _starts_with_numbers(self, index: int) -> bool:
        """At least 80 % of the cells start with a number (``1,5 bidon``: OCR read the received
        quantity and the unit as one cell)."""
        cells = self.cells[index]
        starts = [_number(text.split()[0]) is not None for text in cells if text.split()]
        return bool(cells) and sum(starts) >= 0.8 * len(cells)

    def texts(self) -> None:
        text_columns = [
            i
            for i in range(len(self.columns))
            if self.free(i) and self.cells[i] and not self.numeric(i)
        ]
        if "description" not in self.names():
            lengths = {
                i: sum(len(t) for t in self.cells[i]) / len(self.cells[i]) for i in text_columns
            }
            widest = max(lengths, key=lambda i: lengths[i], default=None)
            if widest is not None and lengths[widest] >= MIN_DESCRIPTION_LENGTH:
                self.put(widest, "description", "content")
        rest = [i for i in text_columns if self.free(i)]
        if "reference" not in self.names():
            codes = [i for i in rest if all(_is_code(t) for t in self.cells[i])]
            if len(codes) == 1:
                self.put(codes[0], "reference", "content")
        if "unit" not in self.names():
            units = [i for i in rest if self.free(i) and all(_is_unit(t) for t in self.cells[i])]
            if len(units) == 1:
                self.put(units[0], "unit", "content")


def _number(text: str) -> Decimal | None:
    return parse_amount(text, percent=text.rstrip().endswith("%")).value


def _is_code(text: str) -> bool:
    tokens = _TOKEN.findall(text)
    return len(tokens) == 1 and len(text) >= 3 and any(c.isdigit() for c in text)


def _is_unit(text: str) -> bool:
    text = text.strip()
    return len(text) <= MAX_UNIT_LENGTH and _UNIT_WORD.fullmatch(text) is not None
