from datetime import date
from decimal import Decimal

import pytest

from expense_tracker.application.use_cases.list_expenses import ListExpenses
from expense_tracker.domain.entities.category import Category
from expense_tracker.domain.entities.expense import Expense


class FakeExpenseRepository:
    def __init__(self, expenses: list[Expense] | None = None) -> None:
        self.expenses = expenses or []

    def list_all(self) -> list[Expense]:
        return self.expenses

    def list_by_month(self, year: int, month: int) -> list[Expense]:
        return [
            expense
            for expense in self.expenses
            if expense.expense_date.year == year and expense.expense_date.month == month
        ]


def test_list_all_expenses() -> None:
    expenses = [
        Expense(
            amount=Decimal("50.00"),
            category=Category.FOOD,
            description="Compra de alimentos",
            expense_date=date(2026, 12, 1),
        ),
        Expense(
            amount=Decimal("20.00"),
            category=Category.TRANS,
            description="Transporte",
            expense_date=date(2026, 12, 2),
        ),
    ]

    repository = FakeExpenseRepository(expenses)
    use_case = ListExpenses(repository)

    result = use_case.execute()

    assert len(result) == 2
    assert result[0].category == "Alimentación"
    assert result[1].category == "Transporte"


def test_list_expenses_by_month() -> None:
    expenses = [
        Expense(
            amount=Decimal("50.00"),
            category=Category.FOOD,
            description="Compra de alimentos",
            expense_date=date(2026, 12, 1),
        ),
        Expense(
            amount=Decimal("20.00"),
            category=Category.TRANS,
            description="Transporte",
            expense_date=date(2026, 11, 15),
        ),
    ]

    repository = FakeExpenseRepository(expenses)
    use_case = ListExpenses(repository)

    result = use_case.execute_by_month(2026, 12)

    assert len(result) == 1
    assert result[0].description == "Compra de alimentos"


def test_list_expenses_by_month_rejects_invalid_month() -> None:
    repository = FakeExpenseRepository()
    use_case = ListExpenses(repository)

    with pytest.raises(
        ValueError,
        match="El mes debe estar entre 1 y 12.",
    ):
        use_case.execute_by_month(2026, 13)


def test_list_expenses_by_month_rejects_invalid_year() -> None:
    repository = FakeExpenseRepository()
    use_case = ListExpenses(repository)

    with pytest.raises(
        ValueError,
        match="El año debe ser igual o superior a 2000.",
    ):
        use_case.execute_by_month(1999, 12)
