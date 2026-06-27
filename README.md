<p align="right">🇷🇺 <b>Русский</b> · <a href="README_EN.md">🇬🇧 English</a></p>

# 💰 finlog

CLI-приложение для учёта личных расходов на **чистом Python** (только стандартная
библиотека). Добавляй траты, смотри списки и сводку по категориям. С автотестами и CI.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Tests](https://github.com/DevTuwkan4ik/finlog/actions/workflows/tests.yml/badge.svg)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)

## ✨ Возможности

- Добавление расходов с категорией и заметкой
- Список с фильтрами по месяцу и категории
- Сводка по категориям с долями в процентах
- Удаление записи по id
- Хранение в JSON (`~/.finlog.json` или путь из `FINLOG_PATH`)
- **18 автотестов** (pytest) + CI на трёх версиях Python
- Без сторонних зависимостей

## 🚀 Установка и запуск

```bash
git clone https://github.com/DevTuwkan4ik/finlog.git
cd finlog
pip install -e .          # появится команда finlog
# либо без установки:
python -m finlog --help
```

## 📋 Примеры

```bash
finlog add 540 еда -n "продукты"
finlog add 120 транспорт -n "метро"
finlog list                       # все расходы + итог
finlog list -c еда                # только категория «еда»
finlog list -m 2026-06            # только за июнь 2026
finlog summary                    # сводка по категориям
finlog delete 2                   # удалить запись #2
```

Пример вывода `summary`:

```
Сводка
--------------------------------
еда                  840.00 ₽  (87.5%)
транспорт            120.00 ₽  (12.5%)
--------------------------------
Всего                960.00 ₽
```

## 🧪 Тесты

```bash
pip install pytest
pytest -q
```

## 🧱 Структура

```
finlog/
├── finlog/
│   ├── cli.py        # argparse, команды add/list/summary/delete
│   ├── storage.py    # хранилище в JSON
│   ├── models.py     # модель Expense и агрегаты
│   └── __main__.py   # python -m finlog
├── tests/            # pytest: models, storage, cli
├── pyproject.toml
└── .github/workflows/tests.yml
```

## 📝 Лицензия

[MIT](LICENSE)
