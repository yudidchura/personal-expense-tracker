from expense_tracker.adapters.presenters.json_presenter import JsonPresenter
from expense_tracker.adapters.presenters.text_presenter import TextPresenter
from expense_tracker.application.dto.create_budget_request import (
    CreateBudgetRequest,
)
from expense_tracker.application.use_cases.create_budget import CreateBudget
from expense_tracker.application.use_cases.monthly_summary import MonthlySummary


class BudgetController:
    def __init__(
        self,
        create_budget: CreateBudget,
        monthly_summary: MonthlySummary,
    ) -> None:
        self.create_budget = create_budget
        self.monthly_summary = monthly_summary

    @staticmethod
    def _validate_output_format(output_format: str) -> None:
        if output_format not in ("text", "json"):
            raise ValueError("Formato no válido. Use 'text' o 'json'.")

    def register_budget(
        self,
        request: CreateBudgetRequest,
        output_format: str = "text",
    ) -> str:
        self._validate_output_format(output_format)

        budget = self.create_budget.execute(request)

        if output_format == "json":
            return JsonPresenter.present_budget(budget)

        return TextPresenter.present_budget(budget)

    def get_monthly_summary(
        self,
        year: int,
        month: int,
        output_format: str = "text",
    ) -> str:
        self._validate_output_format(output_format)

        summaries = self.monthly_summary.execute(year, month)

        if output_format == "json":
            return JsonPresenter.present_monthly_summary(
                summaries,
                year,
                month,
            )

        return TextPresenter.present_monthly_summary(
            summaries,
            year,
            month,
        )
