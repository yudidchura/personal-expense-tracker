from datetime import date
from decimal import Decimal

import pytest

from expense_tracker.application.use_cases.monthly_summary import MonthlySummary
from expense_tracker.domain.entities.budget import Budget
from expense_tracker.domain.entities.category import Category
from expense_tracker.domain.entities.expense import Expense


class FakeExpenseRepository:
    def __init__(self, expenses=None):
        self.expenses = expenses or []

    def get_total_by_category_and_month(self, category, year, month):
        return sum(
            (
                expense.amount
                for expense in self.expenses
                if expense.category == category
                and expense.expense_date.year == year
                and expense.expense_date.month == month
            ),
            Decimal("0"),
        )


class FakeBudgetRepository:
    def __init__(self, budgets=None):
        self.budgets = budgets or []

    def list_by_month(self, year, month):
        return [
            budget
            for budget in self.budgets
            if budget.year == year and budget.month == month
        ]


def test_monthly_summary_returns_all_categories_and_statuses():
    expenses = [
        Expense(
            amount=Decimal("100"),
            category=Category.FOOD,
            description="Compras",
            expense_date=date(2026, 12, 1),
        ),
        Expense(
            amount=Decimal("150"),
            category=Category.TRANS,
            description="Transporte",
            expense_date=date(2026, 12, 1),
        ),
        Expense(
            amount=Decimal("120"),
            category=Category.EDU,
            description="Material",
            expense_date=date(2026, 12, 1),
        ),
        Expense(
            amount=Decimal("300"),
            category=Category.ENTER,
            description="Entretenimiento",
            expense_date=date(2026, 12, 1),
        ),
    ]

    budgets = [
        Budget(
            category=Category.FOOD,
            amount=Decimal("500"),
            year=2026,
            month=12,
        ),
        Budget(
            category=Category.TRANS,
            amount=Decimal("200"),
            year=2026,
            month=12,
        ),
        Budget(
            category=Category.EDU,
            amount=Decimal("100"),
            year=2026,
            month=12,
        ),
        Budget(
            category=Category.ENTER,
            amount=Decimal("300"),
            year=2026,
            month=12,
        ),
    ]

    use_case = MonthlySummary(
        FakeExpenseRepository(expenses),
        FakeBudgetRepository(budgets),
    )

    result = use_case.execute(2026, 12)

    assert len(result) == 5

    summaries = {item.category: item for item in result}

    assert summaries["Alimentación"].status == "OK"
    assert summaries["Alimentación"].remaining == Decimal("400")

    assert summaries["Transporte"].status == "CERCA DEL LÍMITE"
    assert summaries["Transporte"].remaining == Decimal("50")

    assert summaries["Educación"].status == "EXCEDIDO"
    assert summaries["Educación"].remaining == Decimal("-20")

    assert summaries["Salud"].status == "SIN PRESUPUESTO"
    assert summaries["Salud"].budget is None
    assert summaries["Salud"].remaining is None

    assert summaries["Entretenimiento"].status == "CERCA DEL LÍMITE"
    assert summaries["Entretenimiento"].remaining == Decimal("0")


def test_monthly_summary_rejects_invalid_month():
    use_case = MonthlySummary(
        FakeExpenseRepository(),
        FakeBudgetRepository(),
    )

    with pytest.raises(ValueError):
        use_case.execute(2026, 13)


def test_monthly_summary_rejects_invalid_year():
    use_case = MonthlySummary(
        FakeExpenseRepository(),
        FakeBudgetRepository(),
    )

    with pytest.raises(ValueError):
        use_case.execute(1999, 12)
