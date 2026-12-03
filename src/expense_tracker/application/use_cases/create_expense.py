from expense_tracker.application.dto.create_expense_request import (
    CreateExpenseRequest,
)
from expense_tracker.application.dto.expense_response import ExpenseResponse
from expense_tracker.application.ports.expense_repository import ExpenseRepository
from expense_tracker.domain.entities.expense import Expense


class CreateExpense:
    def __init__(self, expense_repository: ExpenseRepository) -> None:
        self.expense_repository = expense_repository

    def execute(self, request: CreateExpenseRequest) -> ExpenseResponse:
        expense = Expense(
            amount=request.amount,
            category=request.category,
            description=request.description,
            expense_date=request.expense_date,
        )

        self.expense_repository.save(expense)

        return ExpenseResponse(
            id=expense.id,
            amount=expense.amount,
            category=expense.category.value,
            description=expense.description,
            expense_date=expense.expense_date,
        )
