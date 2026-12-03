import json
from datetime import date
from decimal import Decimal
from uuid import UUID

from expense_tracker.application.dto.budget_response import BudgetResponse
from expense_tracker.application.dto.budget_summary_response import (
    BudgetSummaryResponse,
)
from expense_tracker.application.dto.expense_response import ExpenseResponse


class JsonPresenter:
    @staticmethod
    def _serialize(value: object) -> str:
        if isinstance(value, (Decimal, UUID)):
            return str(value)
        if isinstance(value, date):
            return value.isoformat()
        raise TypeError(f"Tipo no serializable: {type(value).__name__}")

    @classmethod
    def present_expense(cls, expense: ExpenseResponse) -> str:
        return json.dumps(
            {
                "id": expense.id,
                "amount": expense.amount,
                "category": expense.category,
                "description": expense.description,
                "expense_date": expense.expense_date,
                "status": expense.status,
            },
            default=cls._serialize,
            ensure_ascii=False,
            indent=4,
        )

    @classmethod
    def present_expenses(cls, expenses: list[ExpenseResponse]) -> str:
        return json.dumps(
            [
                {
                    "id": expense.id,
                    "amount": expense.amount,
                    "category": expense.category,
                    "description": expense.description,
                    "expense_date": expense.expense_date,
                }
                for expense in expenses
            ],
            default=cls._serialize,
            ensure_ascii=False,
            indent=4,
        )

    @classmethod
    def present_budget(cls, budget: BudgetResponse) -> str:
        return json.dumps(
            {
                "id": budget.id,
                "category": budget.category,
                "amount": budget.amount,
                "year": budget.year,
                "month": budget.month,
            },
            default=cls._serialize,
            ensure_ascii=False,
            indent=4,
        )

    @classmethod
    def present_monthly_summary(
        cls,
        summaries: list[BudgetSummaryResponse],
        year: int,
        month: int,
    ) -> str:
        return json.dumps(
            {
                "year": year,
                "month": month,
                "categories": [
                    {
                        "category": summary.category,
                        "budget": summary.budget,
                        "spent": summary.spent,
                        "remaining": summary.remaining,
                        "status": summary.status,
                    }
                    for summary in summaries
                ],
            },
            default=cls._serialize,
            ensure_ascii=False,
            indent=4,
        )
