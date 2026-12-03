from datetime import date
from decimal import Decimal
from uuid import uuid4

from expense_tracker.adapters.repositories.in_memory_expense_repository import (
    InMemoryExpenseRepository,
)
from expense_tracker.domain.entities.category import Category
from expense_tracker.domain.entities.expense import Expense


def create_expense(
    amount=Decimal("100"),
    category=Category.FOOD,
    expense_date=date(2026, 12, 1),
):
    return Expense(
        amount=amount,
        category=category,
        description="Test expense",
        expense_date=expense_date,
    )


def test_save_and_get_expense():
    repository = InMemoryExpenseRepository()
    expense = create_expense()

    repository.save(expense)

    assert repository.get_by_id(expense.id) == expense


def test_get_by_id_returns_none_when_not_found():
    repository = InMemoryExpenseRepository()

    assert repository.get_by_id(uuid4()) is None


def test_list_all_expenses():
    repository = InMemoryExpenseRepository()
    first = create_expense()
    second = create_expense(Decimal("50"), Category.TRANS)

    repository.save(first)
    repository.save(second)

    assert repository.list_all() == [first, second]


def test_list_expenses_by_month():
    repository = InMemoryExpenseRepository()
    december = create_expense()
    november = create_expense(expense_date=date(2026, 11, 15))

    repository.save(december)
    repository.save(november)

    assert repository.list_by_month(2026, 12) == [december]


def test_get_total_by_category_and_month():
    repository = InMemoryExpenseRepository()

    repository.save(create_expense(Decimal("100")))
    repository.save(create_expense(Decimal("50")))
    repository.save(create_expense(Decimal("80"), Category.TRANS))

    total = repository.get_total_by_category_and_month(
        Category.FOOD,
        2026,
        12,
    )

    assert total == Decimal("150")


def test_get_total_by_month():
    repository = InMemoryExpenseRepository()

    repository.save(create_expense(Decimal("100")))
    repository.save(create_expense(Decimal("50"), Category.TRANS))

    assert repository.get_total_by_month(2026, 12) == Decimal("150")


def test_exists_expense():
    repository = InMemoryExpenseRepository()
    expense = create_expense()

    repository.save(expense)

    assert repository.exists(expense.id) is True
    assert repository.exists(uuid4()) is False
