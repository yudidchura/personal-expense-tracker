from expense_tracker.application.dto.budget_response import BudgetResponse
from expense_tracker.application.dto.create_budget_request import (
    CreateBudgetRequest,
)
from expense_tracker.application.ports.budget_repository import BudgetRepository
from expense_tracker.domain.entities.budget import Budget


class CreateBudget:
    def __init__(self, budget_repository: BudgetRepository) -> None:
        self.budget_repository = budget_repository

    def execute(self, request: CreateBudgetRequest) -> BudgetResponse:
        existing_budget = self.budget_repository.get_by_category_and_month(
            category=request.category,
            year=request.year,
            month=request.month,
        )

        if existing_budget is not None:
            raise ValueError(
                "Ya existe un presupuesto para esta categoría y este periodo."
            )

        budget = Budget(
            category=request.category,
            amount=request.amount,
            year=request.year,
            month=request.month,
        )

        self.budget_repository.save(budget)

        return BudgetResponse(
            id=budget.id,
            category=budget.category.value,
            amount=budget.amount,
            year=budget.year,
            month=budget.month,
        )
