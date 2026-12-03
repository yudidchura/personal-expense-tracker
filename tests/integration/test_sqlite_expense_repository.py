import sqlite3
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

from expense_tracker.adapters.repositories.sqlite_expense_repository import (
    SQLiteExpenseRepository,
)
from expense_tracker.domain.entities.category import Category
from expense_tracker.domain.entities.expense import Expense


@pytest.fixture
def connection():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row

    schema_path = (
        Path(__file__).resolve().parents[2]
        / "src"
        / "expense_tracker"
        / "infrastructure"
        / "database"
        / "schema.sql"
    )
    schema = schema_path.read_text(encoding="utf-8")
    connection.executescript(schema)

    yield connection
    connection.close()


@pytest.fixture
def repository(connection):
    return SQLiteExpenseRepository(connection)


def create_expense(
    amount: str,
    category: Category,
    description: str,
    expense_date: date,
) -> Expense:
    return Expense(
        amount=Decimal(amount),
        category=category,
        description=description,
        expense_date=expense_date,
    )


def test_save_and_get_by_id(repository):
    expense = create_expense(
        "25.50",
        Category.FOOD,
        "Almuerzo",
        date(2026, 11, 10),
    )

    repository.save(expense)

    result = repository.get_by_id(expense.id)

    assert result == expense


def test_list_all_returns_saved_expenses(repository):
    first = create_expense(
        "25.50",
        Category.FOOD,
        "Almuerzo",
        date(2026, 11, 10),
    )
    second = create_expense(
        "15.00",
        Category.TRANS,
        "Transporte",
        date(2026, 11, 12),
    )

    repository.save(first)
    repository.save(second)

    result = repository.list_all()

    assert result == [first, second]


def test_list_by_month_returns_only_matching_expenses(repository):
    november_expense = create_expense(
        "25.50",
        Category.FOOD,
        "Almuerzo",
        date(2026, 11, 10),
    )
    december_expense = create_expense(
        "15.00",
        Category.TRANS,
        "Transporte",
        date(2026, 12, 1),
    )

    repository.save(november_expense)
    repository.save(december_expense)

    result = repository.list_by_month(2026, 11)

    assert result == [november_expense]


def test_get_total_by_category_and_month(repository):
    first = create_expense(
        "10.10",
        Category.FOOD,
        "Desayuno",
        date(2026, 11, 10),
    )
    second = create_expense(
        "20.20",
        Category.FOOD,
        "Almuerzo",
        date(2026, 11, 11),
    )
    third = create_expense(
        "15.00",
        Category.TRANS,
        "Transporte",
        date(2026, 11, 12),
    )

    repository.save(first)
    repository.save(second)
    repository.save(third)

    result = repository.get_total_by_category_and_month(
        Category.FOOD,
        2026,
        11,
    )

    assert result == Decimal("30.30")


def test_get_total_by_month(repository):
    first = create_expense(
        "10.10",
        Category.FOOD,
        "Desayuno",
        date(2026, 11, 10),
    )
    second = create_expense(
        "20.20",
        Category.TRANS,
        "Transporte",
        date(2026, 11, 11),
    )

    repository.save(first)
    repository.save(second)

    result = repository.get_total_by_month(2026, 11)

    assert result == Decimal("30.30")


def test_exists_returns_true_when_expense_is_saved(repository):
    expense = create_expense(
        "25.50",
        Category.FOOD,
        "Almuerzo",
        date(2026, 11, 10),
    )

    repository.save(expense)

    assert repository.exists(expense.id) is True


def test_exists_returns_false_when_expense_does_not_exist(repository):
    from uuid import uuid4

    assert repository.exists(uuid4()) is False
