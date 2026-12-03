from decimal import Decimal

import pytest

from expense_tracker.application.dto.budget_response import BudgetResponse
from expense_tracker.application.dto.create_budget_request import (
    CreateBudgetRequest,
)
from expense_tracker.application.use_cases.create_budget import CreateBudget
from expense_tracker.domain.entities.budget import Budget
from expense_tracker.domain.entities.category import Category


class FakeBudgetRepository:
    def __init__(self):
        self.budgets = []

    def save(self, budget):
        self.budgets.append(budget)

    def get_by_category_and_month(self, category, year, month):
        return next(
            (
                budget
                for budget in self.budgets
                if budget.category == category
                and budget.year == year
                and budget.month == month
            ),
            None,
        )


def test_create_budget_saves_and_returns_response():
    repository = FakeBudgetRepository()
    use_case = CreateBudget(repository)

    request = CreateBudgetRequest(
        category=Category.FOOD,
        amount=Decimal("500"),
        year=2026,
        month=12,
    )

    result = use_case.execute(request)

    assert len(repository.budgets) == 1
    assert isinstance(repository.budgets[0], Budget)

    assert isinstance(result, BudgetResponse)
    assert result.category == "Alimentación"
    assert result.amount == Decimal("500")
    assert result.year == 2026
    assert result.month == 12
    assert result.id == repository.budgets[0].id


def test_create_budget_rejects_duplicate_category_and_month():
    repository = FakeBudgetRepository()
    use_case = CreateBudget(repository)

    request = CreateBudgetRequest(
        category=Category.FOOD,
        amount=Decimal("500"),
        year=2026,
        month=12,
    )

    use_case.execute(request)

    with pytest.raises(ValueError):
        use_case.execute(request)

    assert len(repository.budgets) == 1
