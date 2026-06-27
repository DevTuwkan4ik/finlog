import pytest

from finlog.storage import Storage


@pytest.fixture
def storage(tmp_path):
    return Storage(tmp_path / "data.json")


def test_empty_when_no_file(storage):
    assert storage.load() == []


def test_add_and_persist(storage):
    storage.add(100, "еда", "обед")
    storage.add(50, "транспорт")
    loaded = storage.load()
    assert len(loaded) == 2
    assert loaded[0].category == "еда"
    assert loaded[1].amount == 50.0


def test_incremental_ids(storage):
    a = storage.add(10, "a")
    b = storage.add(20, "b")
    assert a.id == 1
    assert b.id == 2


def test_ids_survive_reload(storage):
    storage.add(10, "a")
    fresh = Storage(storage.path)  # новый объект, тот же файл
    c = fresh.add(30, "c")
    assert c.id == 2


def test_delete_existing(storage):
    storage.add(10, "a")
    assert storage.delete(1) is True
    assert storage.load() == []


def test_delete_missing(storage):
    storage.add(10, "a")
    assert storage.delete(999) is False
    assert len(storage.load()) == 1


def test_corrupt_file_returns_empty(storage):
    storage.path.write_text("{ not json", encoding="utf-8")
    assert storage.load() == []
