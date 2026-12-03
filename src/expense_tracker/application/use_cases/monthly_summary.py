from expense_tracker.application.dto.budget_summary_response import (
    BudgetSummaryResponse,
)
from expense_tracker.application.ports.budget_repository import BudgetRepository
from expense_tracker.application.ports.expense_repository import ExpenseRepository
from expense_tracker.domain.entities.category import Category
from expense_tracker.domain.rules.budget_status import get_budget_status


class MonthlySummary:
    def __init__(
        self,
        expense_repository: ExpenseRepository,
        budget_repository: BudgetRepository,
    ) -> None:
        self.expense_repository = expense_repository
        self.budget_repository = budget_repository

    def execute(self, year: int, month: int) -> list[BudgetSummaryResponse]:
        if year < 2000:
            raise ValueError("El año debe ser igual o superior a 2000.")

        if not 1 <= month <= 12:
            raise ValueError("El mes debe estar entre 1 y 12.")

        budgets = self.budget_repository.list_by_month(year, month)
        summaries = []

        for category in Category:
            budget = next(
                (item for item in budgets if item.category == category),
                None,
            )

            spent = self.expense_repository.get_total_by_category_and_month(
                category,
                year,
                month,
            )

            budget_amount = budget.amount if budget else None
            remaining = budget_amount - spent if budget_amount is not None else None
            status = get_budget_status(spent, budget_amount)

            summaries.append(
                BudgetSummaryResponse(
                    category=category.value,
                    budget=budget_amount,
                    spent=spent,
                    remaining=remaining,
                    status=status.value,
                )
            )

        return summaries
