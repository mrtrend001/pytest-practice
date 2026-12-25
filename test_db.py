import pytest
from db import DataBase


@pytest.fixture
def db():
    database = DataBase()
    yield database
    database.data.clear()


def test_add_user(db):
    db.add_user(1, 'alice')
    assert db.get_user(1) == 'alice'


def test_add_dup_user(db):
    db.add_user(1, 'alice')
    with pytest.raises(ValueError, match="User exists"):
        db.add_user(1, 'Bob')


def test_delete_user(db):
    db.add_user(2, 'Bob')
    db.delete_user(2)
    assert db.get_user(2) is None