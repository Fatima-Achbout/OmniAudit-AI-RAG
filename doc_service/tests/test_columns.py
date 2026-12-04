"""Naming of table columns whose title the rules do not know (``app/fields/columns.py``)."""

import pytest

from doc_service.app.fields.columns import Column, name_columns


def header(*names):
    """Columns 60 pt wide, left to right; None for a title the rules do not know."""
    return [Column(name, 40 + 60 * i, 90 + 60 * i) for i, name in enumerate(names)]


def body(*rows):
    """Rows of cell texts by column position; None for an empty cell."""
    return [{i: text for i, text in enumerate(row) if text is not None} for row in rows]


def named(kind, columns, rows):
    return [(c.name, c.how) for c in name_columns(kind, columns, body(*rows))]


def test_quantity_price_and_total_are_named_by_their_product():
    result = named(
        "invoice",
        header("description", None, None, None),
        [("Stylo bleu", "10", "2,50", "25,00"), ("Cahier", "4", "12,00", "48,00")],
    )

    assert result[1:] == [
        ("quantity", "content"),
        ("unit_price", "content"),
        ("line_total_excl_tax", "content"),
    ]


def test_unit_price_is_the_column_printed_with_two_decimals_wherever_it_is():
    result = named(
        "purchase_order",
        header("description", None, None, None),
        [("Stylo bleu", "2,50", "10", "25,00"), ("Cahier", "12,00", "4", "48,00")],
    )

    assert result[1:3] == [("unit_price", "content"), ("quantity", "content")]


def test_same_decimals_put_the_quantity_left_of_the_price_as_a_guess():
    result = named(
        "invoice",
        header("description", None, None, None),
        [("Stylo bleu", "10", "3", "30"), ("Cahier", "4", "12", "48")],
    )

    assert result[1:] == [
        ("quantity", "guess"),
        ("unit_price", "guess"),
        ("line_total_excl_tax", "content"),
    ]


def test_when_every_quantity_is_one_the_rightmost_column_is_the_total():
    result = named(
        "invoice",
        header("description", None, None, None),
        [("Stylo bleu", "1", "2,50", "2,50"), ("Cahier", "1", "12,00", "12,00")],
    )

    assert [name for name, _ in result[1:]] == ["quantity", "unit_price", "line_total_excl_tax"]


def test_known_titles_decide_between_quantity_and_price():
    result = named(
        "invoice",
        header("description", "unit_price", None, None),
        [("Stylo bleu", "3", "10", "30"), ("Cahier", "12", "4", "48")],
    )

    assert result[1:] == [
        ("unit_price", "title"),
        ("quantity", "content"),
        ("line_total_excl_tax", "content"),
    ]


def test_a_title_known_elsewhere_is_never_given_again():
    """The total is titled on the last column: the three unknown columns cannot hold it."""
    result = named(
        "invoice",
        header("description", None, None, None, "line_total_excl_tax"),
        [("Stylo", "10", "2,50", "25,00", "25,00"), ("Cahier", "4", "12,00", "48,00", "48,00")],
    )

    assert [name for name, _ in result].count("line_total_excl_tax") == 1
    assert result[4] == ("line_total_excl_tax", "title")


def test_columns_that_rarely_multiply_are_not_named():
    result = named(
        "invoice",
        header("description", None, None, None),
        [
            ("Stylo", "10", "2,50", "25,00"),
            ("Cahier", "4", "12,00", "50,00"),
            ("Gomme", "3", "1,00", "9,00"),
        ],
    )

    assert [name for name, _ in result[1:]] == [None, None, None]


def test_a_mistake_on_one_row_in_three_is_tolerated():
    result = named(
        "invoice",
        header("description", None, None, None),
        [
            ("Stylo", "10", "2,50", "25,00"),
            ("Cahier", "4", "12,00", "48,00"),
            ("Gomme", "3", "1,00", "9,00"),
        ],
    )

    assert [name for name, _ in result[1:]] == ["quantity", "unit_price", "line_total_excl_tax"]


def test_line_numbers_are_recognised_and_never_taken_as_quantities():
    result = named(
        "invoice",
        header(None, "description", None, None, None),
        [("1", "Stylo", "10", "2,50", "25,00"), ("2", "Cahier", "4", "12,00", "48,00")],
    )

    assert result[0] == ("line_number", "content")
    assert result[2][0] == "quantity"


@pytest.mark.parametrize(
    ("rates", "how"), [(("20 %", "10%"), "content"), (("20,00", "10,00"), "guess")]
)
def test_rate_column(rates, how):
    result = named(
        "invoice",
        header("description", "quantity", "unit_price", None, "line_total_excl_tax"),
        [("Stylo", "10", "2,50", rates[0], "25,00"), ("Cahier", "4", "12,00", rates[1], "48,00")],
    )

    assert result[3] == ("tax_rate_percent", how)


def test_a_number_left_of_the_price_without_percent_is_not_a_rate():
    result = named(
        "invoice",
        header("description", None, "quantity", "unit_price", "line_total_excl_tax"),
        [("Stylo", "7", "10", "2,50", "25,00"), ("Cahier", "3", "4", "12,00", "48,00")],
    )

    assert result[1] == (None, "title")


def test_receipt_with_one_quantity_column():
    result = named(
        "goods_received_note",
        header("reference", None, None),
        [("A-1", "Stylo bleu", "50"), ("B-2", "Cahier", "12")],
    )

    assert result[1:] == [("description", "content"), ("quantity_received", "content")]


def test_receipt_with_a_titled_ordered_quantity():
    result = named(
        "goods_received_note",
        header("description", "quantity_ordered", None),
        [("Stylo bleu", "50", "45")],
    )

    assert result[2] == ("quantity_received", "content")


def test_receipt_with_two_unknown_quantities_takes_the_right_one_as_a_guess():
    result = named(
        "goods_received_note",
        header("description", None, None),
        [("Stylo bleu", "50", "45")],
    )

    assert result[1:] == [("quantity_ordered", "guess"), ("quantity_received", "guess")]


def test_a_quantity_glued_to_its_unit_elsewhere_leaves_the_received_quantity_unknown():
    """OCR read the received quantity and the unit as one cell: the only clean numeric column
    may be the ordered quantity."""
    result = named(
        "goods_received_note",
        header("description", None, None),
        [("Stylo bleu", "50", "45 boîte"), ("Cahier", "12", "12 lot")],
    )

    assert [name for name, _ in result[1:]] == [None, None]


def test_text_columns_description_reference_and_unit():
    result = named(
        "goods_received_note",
        header(None, None, "quantity_received", None),
        [("ECR-M8-100", "Écrou M8 inox", "12", "pièce"), ("VIS-4X40", "Vis à bois", "3", "lot")],
    )

    assert result == [
        ("reference", "content"),
        ("description", "content"),
        ("quantity_received", "title"),
        ("unit", "content"),
    ]


def test_short_text_is_not_a_description():
    result = named(
        "goods_received_note",
        header("description", "quantity_received", None),
        [("Stylo bleu", "50", "A"), ("Cahier", "12", "B")],
    )

    assert result[2] == ("unit", "content")
    result = named(
        "goods_received_note",
        header(None, "quantity_received"),
        [("A1", "50"), ("B2", "12")],
    )
    assert result[0] == (None, "title")


@pytest.mark.parametrize(
    ("descriptions", "numbered"),
    [
        (("1 Stylo bleu", "2 Cahier", "3 Gomme"), True),
        (("3 Stylo bleu", "4 Cahier"), True),  # a table going on from the previous page
        (("3 M ruban", "Cahier", "Gomme"), False),
        (("2 Stylo bleu", "5 Cahier"), False),
        (("1 Stylo bleu",), False),  # a single row cannot tell
    ],
)
def test_line_numbers_glued_to_the_description(descriptions, numbered):
    rows = [(d, "1", "2,00", "2,00") for d in descriptions]
    columns = name_columns(
        "invoice",
        header("description", "quantity", "unit_price", "line_total_excl_tax"),
        body(*rows),
    )

    assert columns[0].numbered is numbered


def test_glued_line_numbers_are_not_marked_beside_a_line_number_column():
    columns = name_columns(
        "invoice",
        header("line_number", "description", "quantity"),
        body(("1", "1 Stylo", "4"), ("2", "2 Cahier", "5")),
    )

    assert not columns[1].numbered


def test_titles_all_known_or_no_rows_change_nothing():
    columns = header("description", "quantity", "unit_price", "line_total_excl_tax")
    assert name_columns("invoice", columns, body(("Stylo", "10", "2,50", "25,00"))) == columns
    columns = header("description", None, None, None)
    assert name_columns("invoice", columns, []) == columns
