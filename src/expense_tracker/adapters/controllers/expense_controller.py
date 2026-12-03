from expense_tracker.adapters.presenters.json_presenter import JsonPresenter
from expense_tracker.adapters.presenters.text_presenter import TextPresenter
from expense_tracker.application.dto.create_expense_request import (
    CreateExpenseRequest,
)
from expense_tracker.application.use_cases.create_expense import CreateExpense
from expense_tracker.application.use_cases.list_expenses import ListExpenses


class ExpenseController:
    def __init__(
        self,
        create_expense: CreateExpense,
        list_expenses: ListExpenses,
    ) -> None:
        self.create_expense = create_expense
        self.list_expenses = list_expenses

    def register_expense(
        self,
        request: CreateExpenseRequest,
        output_format: str = "text",
    ) -> str:
        expense = self.create_expense.execute(request)

        if output_format == "json":
            return JsonPresenter.present_expense(expense)

        if output_format == "text":
            return TextPresenter.present_expense(expense)

        raise ValueError("Formato no válido. Use 'text' o 'json'.")

    def get_all_expenses(self, output_format: str = "text") -> str:
        expenses = self.list_expenses.execute()

        if output_format == "json":
            return JsonPresenter.present_expenses(expenses)

        if output_format == "text":
            return TextPresenter.present_expenses(expenses)

        raise ValueError("Formato no válido. Use 'text' o 'json'.")

    def get_expenses_by_month(
        self,
        year: int,
        month: int,
        output_format: str = "text",
    ) -> str:
        expenses = self.list_expenses.execute_by_month(year, month)

        if output_format == "json":
            return JsonPresenter.present_expenses(expenses)

        if output_format == "text":
            return TextPresenter.present_expenses(expenses)

        raise ValueError("Formato no válido. Use 'text' o 'json'.")
