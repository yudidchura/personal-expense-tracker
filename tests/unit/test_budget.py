from decimal import Decimal

import pytest

from expense_tracker.domain.entities.budget import Budget
from expense_tracker.domain.entities.category import Category


def test_create_valid_budget():
    budget = Budget(
        category=Category.FOOD,
        amount=Decimal("1000"),
        year=2026,
        month=12,
    )

    assert budget.category == Category.FOOD
    assert budget.amount == Decimal("1000")
    assert budget.year == 2026
    assert budget.month == 12


def test_budget_amount_must_be_positive():
    with pytest.raises(ValueError):
        Budget(
            category=Category.FOOD,
            amount=Decimal("0"),
            year=2026,
            month=12,
        )


def test_budget_month_must_be_valid():
    with pytest.raises(ValueError):
        Budget(
            category=Category.FOOD,
            amount=Decimal("500"),
            year=2026,
            month=13,
        )


def test_budget_year_must_be_valid():
    with pytest.raises(ValueError):
        Budget(
            category=Category.FOOD,
            amount=Decimal("500"),
            year=1999,
            month=12,
        )


def test_budgets_receive_different_ids():
    budget1 = Budget(
        category=Category.FOOD,
        amount=Decimal("1000"),
        year=2026,
        month=12,
    )

    budget2 = Budget(
        category=Category.TRANS,
        amount=Decimal("500"),
        year=2026,
        month=12,
    )

    assert budget1.id != budget2.id
