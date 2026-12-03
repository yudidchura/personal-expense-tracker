from decimal import Decimal
from uuid import UUID

from expense_tracker.domain.entities.category import Category
from expense_tracker.domain.entities.expense import Expense


class InMemoryExpenseRepository:
    def __init__(self) -> None:
        self._expenses: dict[UUID, Expense] = {}

    def save(self, expense: Expense) -> None:
        self._expenses[expense.id] = expense

    def get_by_id(self, expense_id: UUID) -> Expense | None:
        return self._expenses.get(expense_id)

    def list_all(self) -> list[Expense]:
        return list(self._expenses.values())

    def list_by_month(self, year: int, month: int) -> list[Expense]:
        return [
            expense
            for expense in self._expenses.values()
            if expense.expense_date.year == year and expense.expense_date.month == month
        ]

    def get_total_by_category_and_month(
        self,
        category: Category,
        year: int,
        month: int,
    ) -> Decimal:
        return sum(
            (
                expense.amount
                for expense in self._expenses.values()
                if expense.category == category
                and expense.expense_date.year == year
                and expense.expense_date.month == month
            ),
            Decimal("0"),
        )

    def get_total_by_month(self, year: int, month: int) -> Decimal:
        return sum(
            (
                expense.amount
                for expense in self._expenses.values()
                if expense.expense_date.year == year
                and expense.expense_date.month == month
            ),
            Decimal("0"),
        )

    def exists(self, expense_id: UUID) -> bool:
        return expense_id in self._expenses
