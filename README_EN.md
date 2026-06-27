<p align="right"><a href="README.md">🇷🇺 Русский</a> · 🇬🇧 <b>English</b></p>

# 💰 finlog

A command-line personal expense tracker in **pure Python** (standard library only).
Add expenses, list them and see a per-category summary. Comes with tests and CI.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Tests](https://github.com/DevTuwkan4ik/finlog/actions/workflows/tests.yml/badge.svg)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)

## ✨ Features

- Add expenses with a category and a note
- List with filters by month and category
- Per-category summary with percentage shares
- Delete an entry by id
- JSON storage (`~/.finlog.json` or a path from `FINLOG_PATH`)
- **18 automated tests** (pytest) + CI across three Python versions
- No third-party dependencies

## 🚀 Install & run

```bash
git clone https://github.com/DevTuwkan4ik/finlog.git
cd finlog
pip install -e .          # provides the `finlog` command
# or without installing:
python -m finlog --help
```

## 📋 Examples

```bash
finlog add 540 food -n "groceries"
finlog add 120 transport -n "metro"
finlog list                       # all expenses + total
finlog list -c food               # only the "food" category
finlog list -m 2026-06            # only June 2026
finlog summary                    # per-category summary
finlog delete 2                   # delete entry #2
```

Example `summary` output:

```
Сводка
--------------------------------
food                 840.00 ₽  (87.5%)
transport            120.00 ₽  (12.5%)
--------------------------------
Всего                960.00 ₽
```

## 🧪 Tests

```bash
pip install pytest
pytest -q
```

## 🧱 Structure

```
finlog/
├── finlog/
│   ├── cli.py        # argparse, commands add/list/summary/delete
│   ├── storage.py    # JSON storage
│   ├── models.py     # Expense model and aggregates
│   └── __main__.py   # python -m finlog
├── tests/            # pytest: models, storage, cli
├── pyproject.toml
└── .github/workflows/tests.yml
```

## 📝 License

[MIT](LICENSE)
