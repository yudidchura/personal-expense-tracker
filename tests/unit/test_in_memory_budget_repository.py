from decimal import Decimal

from expense_tracker.adapters.repositories.in_memory_budget_repository import (
    InMemoryBudgetRepository,
)
from expense_tracker.domain.entities.budget import Budget
from expense_tracker.domain.entities.category import Category


def create_budget(
    category=Category.FOOD,
    amount=Decimal("500"),
    year=2026,
    month=12,
):
    return Budget(
        category=category,
        amount=amount,
        year=year,
        month=month,
    )


def test_save_and_get_budget():
    repository = InMemoryBudgetRepository()
    budget = create_budget()

    repository.save(budget)

    result = repository.get_by_category_and_month(
        Category.FOOD,
        2026,
        12,
    )

    assert result == budget


def test_get_budget_returns_none_when_not_found():
    repository = InMemoryBudgetRepository()

    result = repository.get_by_category_and_month(
        Category.TRANS,
        2026,
        12,
    )

    assert result is None


def test_list_budgets_by_month():
    repository = InMemoryBudgetRepository()

    december = create_budget()
    november = create_budget(
        category=Category.TRANS,
        year=2026,
        month=11,
    )

    repository.save(december)
    repository.save(november)

    result = repository.list_by_month(2026, 12)

    assert result == [december]


def test_exists_for_category_and_month():
    repository = InMemoryBudgetRepository()
    budget = create_budget()

    repository.save(budget)

    assert (
        repository.exists_for_category_and_month(
            Category.FOOD,
            2026,
            12,
        )
        is True
    )

    assert (
        repository.exists_for_category_and_month(
            Category.TRANS,
            2026,
            12,
        )
        is False
    )


def test_save_different_categories_in_same_month():
    repository = InMemoryBudgetRepository()

    food_budget = create_budget()
    transport_budget = create_budget(
        category=Category.TRANS,
        amount=Decimal("200"),
    )

    repository.save(food_budget)
    repository.save(transport_budget)

    result = repository.list_by_month(2026, 12)

    assert len(result) == 2


def test_save_same_category_and_month_replaces_existing_budget():
    repository = InMemoryBudgetRepository()

    first_budget = create_budget(amount=Decimal("500"))
    second_budget = create_budget(amount=Decimal("700"))

    repository.save(first_budget)
    repository.save(second_budget)

    result = repository.list_by_month(2026, 12)

    assert len(result) == 1
    assert result[0].amount == Decimal("700")
