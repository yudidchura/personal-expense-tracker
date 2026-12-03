from expense_tracker.application.dto.expense_response import ExpenseResponse
from expense_tracker.application.ports.expense_repository import ExpenseRepository


class ListExpenses:
    def __init__(self, expense_repository: ExpenseRepository) -> None:
        self.expense_repository = expense_repository

    def execute(self) -> list[ExpenseResponse]:
        expenses = self.expense_repository.list_all()

        return [
            ExpenseResponse(
                id=expense.id,
                amount=expense.amount,
                category=expense.category.value,
                description=expense.description,
                expense_date=expense.expense_date,
            )
            for expense in expenses
        ]

    def execute_by_month(
        self,
        year: int,
        month: int,
    ) -> list[ExpenseResponse]:
        if year < 2000:
            raise ValueError("El año debe ser igual o superior a 2000.")

        if not 1 <= month <= 12:
            raise ValueError("El mes debe estar entre 1 y 12.")

        expenses = self.expense_repository.list_by_month(year, month)

        return [
            ExpenseResponse(
                id=expense.id,
                amount=expense.amount,
                category=expense.category.value,
                description=expense.description,
                expense_date=expense.expense_date,
            )
            for expense in expenses
        ]
