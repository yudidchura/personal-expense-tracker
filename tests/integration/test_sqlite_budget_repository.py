import sqlite3
from decimal import Decimal
from pathlib import Path

import pytest

from expense_tracker.adapters.repositories.sqlite_budget_repository import (
    SQLiteBudgetRepository,
)
from expense_tracker.domain.entities.budget import Budget
from expense_tracker.domain.entities.category import Category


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
    return SQLiteBudgetRepository(connection)


def create_budget(
    category: Category,
    amount: str,
    year: int,
    month: int,
) -> Budget:
    return Budget(
        category=category,
        amount=Decimal(amount),
        year=year,
        month=month,
    )


def test_save_and_get_by_category_and_month(repository):
    budget = create_budget(
        Category.FOOD,
        "500.00",
        2026,
        11,
    )

    repository.save(budget)

    result = repository.get_by_category_and_month(
        Category.FOOD,
        2026,
        11,
    )

    assert result == budget


def test_get_by_category_and_month_returns_none_when_not_found(repository):
    result = repository.get_by_category_and_month(
        Category.FOOD,
        2026,
        11,
    )

    assert result is None


def test_list_by_month_returns_only_matching_budgets(repository):
    first = create_budget(Category.FOOD, "500.00", 2026, 11)
    second = create_budget(Category.TRANS, "200.00", 2026, 11)
    third = create_budget(Category.EDU, "300.00", 2026, 12)

    repository.save(first)
    repository.save(second)
    repository.save(third)

    result = repository.list_by_month(2026, 11)

    assert len(result) == 2
    assert set(result) == {first, second}


def test_exists_for_category_and_month_returns_true(repository):
    budget = create_budget(Category.FOOD, "500.00", 2026, 11)
    repository.save(budget)

    result = repository.exists_for_category_and_month(
        Category.FOOD,
        2026,
        11,
    )

    assert result is True


def test_exists_for_category_and_month_returns_false(repository):
    result = repository.exists_for_category_and_month(
        Category.FOOD,
        2026,
        11,
    )

    assert result is False


def test_database_rejects_duplicate_budget_for_same_category_and_month(
    repository,
):
    first = create_budget(Category.FOOD, "500.00", 2026, 11)
    second = create_budget(Category.FOOD, "600.00", 2026, 11)

    repository.save(first)

    with pytest.raises(sqlite3.IntegrityError):
        repository.save(second)
