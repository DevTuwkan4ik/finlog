from finlog.models import Expense, summary_by_category, total


def test_create_normalizes_category_and_rounds_amount():
    e = Expense.create(1, 99.999, "  Еда  ", "  обед ")
    assert e.category == "еда"
    assert e.note == "обед"
    assert e.amount == 100.0
    assert e.id == 1


def test_create_uses_given_date():
    e = Expense.create(1, 10, "транспорт", on="2026-01-15")
    assert e.date == "2026-01-15"


def test_summary_sorted_descending():
    items = [
        Expense.create(1, 100, "еда"),
        Expense.create(2, 50, "транспорт"),
        Expense.create(3, 200, "еда"),
    ]
    result = summary_by_category(items)
    assert list(result.keys()) == ["еда", "транспорт"]
    assert result["еда"] == 300.0
    assert result["транспорт"] == 50.0


def test_total():
    items = [Expense.create(1, 10.5, "a"), Expense.create(2, 4.5, "b")]
    assert total(items) == 15.0


def test_roundtrip_dict():
    e = Expense.create(7, 12.34, "кафе", "латте", on="2026-06-01")
    assert Expense.from_dict(e.to_dict()) == e
