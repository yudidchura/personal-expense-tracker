from datetime import date
from decimal import Decimal

from expense_tracker.application.dto.create_expense_request import (
    CreateExpenseRequest,
)
from expense_tracker.application.use_cases.create_expense import CreateExpense
from expense_tracker.domain.entities.category import Category
from expense_tracker.domain.entities.expense import Expense


class FakeExpenseRepository:
    def __init__(self) -> None:
        self.expenses: list[Expense] = []

    def save(self, expense: Expense) -> None:
        self.expenses.append(expense)


def test_create_expense_saves_and_returns_expense() -> None:
    repository = FakeExpenseRepository()
    use_case = CreateExpense(repository)

    request = CreateExpenseRequest(
        amount=Decimal("50.00"),
        category=Category.FOOD,
        description="Compra de alimentos",
        expense_date=date.today(),
    )

    response = use_case.execute(request)

    assert len(repository.expenses) == 1
    assert response.amount == Decimal("50.00")
    assert response.category == "Alimentación"
    assert response.description == "Compra de alimentos"
    assert response.expense_date == date.today()
    assert response.id == repository.expenses[0].id
