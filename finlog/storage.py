"""Хранилище расходов в JSON-файле."""

from __future__ import annotations

import json
import os
from pathlib import Path

from .models import Expense


def default_path() -> Path:
    """Путь к файлу данных: из FINLOG_PATH или ~/.finlog.json."""
    env = os.environ.get("FINLOG_PATH")
    if env:
        return Path(env)
    return Path.home() / ".finlog.json"


class Storage:
    def __init__(self, path: Path | str | None = None):
        self.path = Path(path) if path else default_path()

    def load(self) -> list[Expense]:
        if not self.path.exists():
            return []
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return []
        return [Expense.from_dict(item) for item in raw]

    def save(self, expenses: list[Expense]) -> None:
        data = [e.to_dict() for e in expenses]
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    def _next_id(self, expenses: list[Expense]) -> int:
        return max((e.id for e in expenses), default=0) + 1

    def add(self, amount: float, category: str, note: str = "", on: str | None = None) -> Expense:
        expenses = self.load()
        expense = Expense.create(self._next_id(expenses), amount, category, note, on)
        expenses.append(expense)
        self.save(expenses)
        return expense

    def delete(self, expense_id: int) -> bool:
        expenses = self.load()
        remaining = [e for e in expenses if e.id != expense_id]
        if len(remaining) == len(expenses):
            return False
        self.save(remaining)
        return True
