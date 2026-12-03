from datetime import date
from decimal import Decimal

import pytest

from expense_tracker.domain.entities.category import Category
from expense_tracker.domain.entities.expense import Expense


def test_create_valid_expense():
    expense = Expense(
        amount=Decimal("150.00"),
        category=Category.FOOD,
        description="Compra de alimentos",
        expense_date=date.today(),
    )

    assert expense.amount == Decimal("150.00")
    assert expense.category == Category.FOOD
    assert expense.description == "Compra de alimentos"


def test_expense_amount_must_be_positive():
    with pytest.raises(ValueError):
        Expense(
            amount=Decimal("0"),
            category=Category.FOOD,
            description="Compra",
            expense_date=date.today(),
        )


def test_expense_description_cannot_be_empty():
    with pytest.raises(ValueError):
        Expense(
            amount=Decimal("50"),
            category=Category.FOOD,
            description="   ",
            expense_date=date.today(),
        )


def test_expense_date_cannot_be_future():
    from datetime import timedelta

    future_date = date.today() + timedelta(days=1)

    with pytest.raises(ValueError):
        Expense(
            amount=Decimal("50"),
            category=Category.FOOD,
            description="Compra",
            expense_date=future_date,
        )


def test_expenses_receive_different_ids():
    expense1 = Expense(
        amount=Decimal("50"),
        category=Category.FOOD,
        description="Compra 1",
        expense_date=date.today(),
    )

    expense2 = Expense(
        amount=Decimal("60"),
        category=Category.TRANS,
        description="Transporte",
        expense_date=date.today(),
    )

    assert expense1.id != expense2.id


def test_expense_amount_cannot_exceed_800():
    with pytest.raises(ValueError):
        Expense(
            amount=Decimal("800.01"),
            category=Category.FOOD,
            description="Compra de alimentos",
            expense_date=date.today(),
        )


def test_expense_amount_can_be_exactly_800():
    expense = Expense(
        amount=Decimal("800"),
        category=Category.FOOD,
        description="Compra de alimentos",
        expense_date=date.today(),
    )

    assert expense.amount == Decimal("800")
