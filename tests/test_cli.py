import pytest

from finlog.cli import main
from finlog.storage import Storage


@pytest.fixture
def storage(tmp_path):
    return Storage(tmp_path / "data.json")


def test_add_returns_zero_and_stores(storage, capsys):
    code = main(["add", "250", "еда", "-n", "обед"], storage=storage)
    assert code == 0
    assert "Добавлено #1" in capsys.readouterr().out
    assert len(storage.load()) == 1


def test_add_rejects_non_positive(storage, capsys):
    code = main(["add", "0", "еда"], storage=storage)
    assert code == 1
    assert "больше нуля" in capsys.readouterr().out


def test_list_empty(storage, capsys):
    code = main(["list"], storage=storage)
    assert code == 0
    assert "не найдено" in capsys.readouterr().out


def test_summary_percentages(storage, capsys):
    main(["add", "300", "еда"], storage=storage)
    main(["add", "100", "транспорт"], storage=storage)
    capsys.readouterr()  # очищаем буфер
    code = main(["summary"], storage=storage)
    out = capsys.readouterr().out
    assert code == 0
    assert "Всего" in out
    assert "400.00" in out


def test_list_filters_by_category(storage, capsys):
    main(["add", "300", "еда"], storage=storage)
    main(["add", "100", "транспорт"], storage=storage)
    capsys.readouterr()
    main(["list", "-c", "еда"], storage=storage)
    out = capsys.readouterr().out
    assert "еда" in out
    assert "транспорт" not in out


def test_delete_missing_returns_one(storage, capsys):
    code = main(["delete", "5"], storage=storage)
    assert code == 1
    assert "не найдена" in capsys.readouterr().out
