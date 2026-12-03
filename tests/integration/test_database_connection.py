import sqlite3
from contextlib import closing

from expense_tracker.infrastructure.database.connection import DatabaseConnection


def test_initialize_creates_database_tables(tmp_path):
    database_path = tmp_path / "test_expenses.db"
    database = DatabaseConnection(str(database_path))

    database.initialize()

    assert database_path.exists()

    with closing(database.connect()) as connection:
        rows = connection.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            """
        ).fetchall()

    table_names = {row["name"] for row in rows}

    assert "expenses" in table_names
    assert "budgets" in table_names


def test_initialize_can_be_executed_multiple_times(tmp_path):
    database_path = tmp_path / "test_expenses.db"
    database = DatabaseConnection(str(database_path))

    database.initialize()
    database.initialize()

    with closing(database.connect()) as connection:
        rows = connection.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            """
        ).fetchall()

    table_names = {row["name"] for row in rows}

    assert "expenses" in table_names
    assert "budgets" in table_names


def test_connect_returns_sqlite_row_objects(tmp_path):
    database_path = tmp_path / "test_expenses.db"
    database = DatabaseConnection(str(database_path))

    with closing(database.connect()) as connection:
        assert connection.row_factory is sqlite3.Row
