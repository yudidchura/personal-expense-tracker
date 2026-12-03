from datetime import date
from decimal import Decimal
from types import SimpleNamespace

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

    def get_total_by_category_and_month(
        self,
        category: Category,
        year: int,
        month: int,
    ) -> Decimal:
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
    def __init__(self, amount: Decimal | None = None) -> None:
        self.budget = SimpleNamespace(amount=amount) if amount is not None else None

    def get_by_category_and_month(
        self,
        category: Category,
        year: int,
        month: int,
    ):
        return self.budget


def make_request(amount: str) -> CreateExpenseRequest:
    return CreateExpenseRequest(
        amount=Decimal(amount),
        category=Category.FOOD,
        description="Compra de alimentos",
        expense_date=date.today(),
    )


def test_create_expense_saves_and_returns_expense() -> None:
    expenses = FakeExpenseRepository()
    budgets = FakeBudgetRepository()
    use_case = CreateExpense(expenses, budgets)

    response = use_case.execute(make_request("50.00"))

    assert len(expenses.expenses) == 1
    assert response.amount == Decimal("50.00")
    assert response.category == "Alimentación"
    assert response.description == "Compra de alimentos"
    assert response.status == "SIN PRESUPUESTO"


def test_create_expense_warns_near_budget_limit() -> None:
    expenses = FakeExpenseRepository()
    budgets = FakeBudgetRepository(Decimal("100"))
    use_case = CreateExpense(expenses, budgets)

    response = use_case.execute(make_request("75"))

    assert response.status == "CERCA DEL LÍMITE"


def test_create_expense_warns_when_budget_is_exceeded() -> None:
    expenses = FakeExpenseRepository()
    budgets = FakeBudgetRepository(Decimal("100"))
    use_case = CreateExpense(expenses, budgets)

    response = use_case.execute(make_request("110"))

    assert response.status == "EXCEDIDO"
