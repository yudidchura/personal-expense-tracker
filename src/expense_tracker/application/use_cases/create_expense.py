from expense_tracker.application.dto.create_expense_request import (
    CreateExpenseRequest,
)
from expense_tracker.application.dto.expense_response import ExpenseResponse
from expense_tracker.application.ports.budget_repository import BudgetRepository
from expense_tracker.application.ports.expense_repository import ExpenseRepository
from expense_tracker.domain.entities.expense import Expense
from expense_tracker.domain.rules.budget_status import get_budget_status


class CreateExpense:
    def __init__(
        self,
        expense_repository: ExpenseRepository,
        budget_repository: BudgetRepository,
    ) -> None:
        self.expense_repository = expense_repository
        self.budget_repository = budget_repository

    def execute(self, request: CreateExpenseRequest) -> ExpenseResponse:
        expense = Expense(
            amount=request.amount,
            category=request.category,
            description=request.description,
            expense_date=request.expense_date,
        )

        self.expense_repository.save(expense)

        spent = self.expense_repository.get_total_by_category_and_month(
            expense.category,
            expense.expense_date.year,
            expense.expense_date.month,
        )

        budget = self.budget_repository.get_by_category_and_month(
            expense.category,
            expense.expense_date.year,
            expense.expense_date.month,
        )

        status = get_budget_status(
            spent,
            budget.amount if budget else None,
        )

        return ExpenseResponse(
            id=expense.id,
            amount=expense.amount,
            category=expense.category.value,
            description=expense.description,
            expense_date=expense.expense_date,
            status=status.value,
        )
