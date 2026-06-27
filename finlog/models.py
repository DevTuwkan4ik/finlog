"""Модель расхода и агрегирующие функции."""

from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import date


@dataclass
class Expense:
    id: int
    amount: float
    category: str
    note: str
    date: str  # ISO-формат YYYY-MM-DD

    @staticmethod
    def create(id: int, amount: float, category: str, note: str = "", on: str | None = None) -> "Expense":
        return Expense(
            id=id,
            amount=round(float(amount), 2),
            category=category.strip().lower(),
            note=note.strip(),
            date=on or date.today().isoformat(),
        )

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(data: dict) -> "Expense":
        return Expense(
            id=int(data["id"]),
            amount=float(data["amount"]),
            category=str(data["category"]),
            note=str(data.get("note", "")),
            date=str(data["date"]),
        )


def summary_by_category(expenses: list[Expense]) -> dict[str, float]:
    """Суммы расходов по категориям, отсортированы по убыванию."""
    totals: dict[str, float] = {}
    for e in expenses:
        totals[e.category] = round(totals.get(e.category, 0.0) + e.amount, 2)
    return dict(sorted(totals.items(), key=lambda kv: kv[1], reverse=True))


def total(expenses: list[Expense]) -> float:
    return round(sum(e.amount for e in expenses), 2)
