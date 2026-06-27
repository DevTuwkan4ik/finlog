"""Командный интерфейс finlog."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

from . import __version__
from .models import Expense, summary_by_category, total
from .storage import Storage


def _filter(expenses: list[Expense], month: str | None, category: str | None) -> list[Expense]:
    result = expenses
    if month:
        result = [e for e in result if e.date.startswith(month)]
    if category:
        result = [e for e in result if e.category == category.strip().lower()]
    return result


def cmd_add(args: argparse.Namespace, storage: Storage) -> int:
    if args.amount <= 0:
        print("Ошибка: сумма должна быть больше нуля.")
        return 1
    expense = storage.add(args.amount, args.category, args.note or "")
    print(f"Добавлено #{expense.id}: {expense.amount:.2f} ₽ — {expense.category}")
    return 0


def cmd_list(args: argparse.Namespace, storage: Storage) -> int:
    items = _filter(storage.load(), args.month, args.category)
    if not items:
        print("Записей не найдено.")
        return 0
    print(f"{'ID':>3}  {'Дата':<10}  {'Категория':<14}  {'Сумма':>10}  Заметка")
    print("-" * 60)
    for e in items:
        print(f"{e.id:>3}  {e.date:<10}  {e.category:<14}  {e.amount:>10.2f}  {e.note}")
    print("-" * 60)
    print(f"Итого: {total(items):.2f} ₽")
    return 0


def cmd_summary(args: argparse.Namespace, storage: Storage) -> int:
    items = _filter(storage.load(), args.month, None)
    if not items:
        print("Записей не найдено.")
        return 0
    totals = summary_by_category(items)
    grand = total(items)
    title = f"Сводка{' за ' + args.month if args.month else ''}"
    print(title)
    print("-" * 32)
    for category, amount in totals.items():
        share = amount / grand * 100 if grand else 0
        print(f"{category:<16} {amount:>10.2f} ₽  ({share:4.1f}%)")
    print("-" * 32)
    print(f"{'Всего':<16} {grand:>10.2f} ₽")
    return 0


def cmd_delete(args: argparse.Namespace, storage: Storage) -> int:
    if storage.delete(args.id):
        print(f"Удалено #{args.id}.")
        return 0
    print(f"Запись #{args.id} не найдена.")
    return 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="finlog", description="Учёт личных расходов в командной строке."
    )
    parser.add_argument("--version", action="version", version=f"finlog {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="добавить расход")
    p_add.add_argument("amount", type=float, help="сумма")
    p_add.add_argument("category", help="категория (еда, транспорт, …)")
    p_add.add_argument("-n", "--note", help="заметка", default="")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="показать расходы")
    p_list.add_argument("-m", "--month", help="фильтр по месяцу YYYY-MM")
    p_list.add_argument("-c", "--category", help="фильтр по категории")
    p_list.set_defaults(func=cmd_list)

    p_sum = sub.add_parser("summary", help="сводка по категориям")
    p_sum.add_argument("-m", "--month", help="фильтр по месяцу YYYY-MM")
    p_sum.set_defaults(func=cmd_summary)

    p_del = sub.add_parser("delete", help="удалить расход по id")
    p_del.add_argument("id", type=int, help="id записи")
    p_del.set_defaults(func=cmd_delete)

    return parser


def _ensure_utf8() -> None:
    """Печатаем в UTF-8 независимо от кодовой страницы консоли (важно для ₽ и кириллицы)."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
        except (AttributeError, ValueError):
            pass  # поток уже подменён (например, в тестах) — пропускаем


def main(argv: Sequence[str] | None = None, storage: Storage | None = None) -> int:
    _ensure_utf8()
    parser = build_parser()
    args = parser.parse_args(argv)
    store = storage or Storage()
    return args.func(args, store)


if __name__ == "__main__":
    raise SystemExit(main())
