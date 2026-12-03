from expense_tracker.application.dto.budget_response import BudgetResponse
from expense_tracker.application.dto.budget_summary_response import (
    BudgetSummaryResponse,
)
from expense_tracker.application.dto.expense_response import ExpenseResponse


class TextPresenter:
    @staticmethod
    def present_expense(expense: ExpenseResponse) -> str:
        return (
            "GASTO REGISTRADO\n"
            f"ID: {expense.id}\n"
            f"Monto: Bs {expense.amount:.2f}\n"
            f"Categoría: {expense.category}\n"
            f"Descripción: {expense.description}\n"
            f"Fecha: {expense.expense_date.isoformat()}"
        )

    @staticmethod
    def present_expenses(expenses: list[ExpenseResponse]) -> str:
        if not expenses:
            return "No hay gastos registrados."

        lines = ["LISTA DE GASTOS"]

        for expense in expenses:
            lines.extend(
                [
                    "------------------------------",
                    f"ID: {expense.id}",
                    f"Monto: Bs {expense.amount:.2f}",
                    f"Categoría: {expense.category}",
                    f"Descripción: {expense.description}\n"
                    f"Fecha: {expense.expense_date.isoformat()}\n"
                    f"Estado del presupuesto: {expense.status}",
                ]
            )

        return "\n".join(lines)

    @staticmethod
    def present_budget(budget: BudgetResponse) -> str:
        return (
            "PRESUPUESTO REGISTRADO\n"
            f"ID: {budget.id}\n"
            f"Categoría: {budget.category}\n"
            f"Monto: Bs {budget.amount:.2f}\n"
            f"Periodo: {budget.month:02d}/{budget.year}"
        )

    @staticmethod
    def present_monthly_summary(
        summaries: list[BudgetSummaryResponse],
        year: int,
        month: int,
    ) -> str:
        lines = [f"RESUMEN MENSUAL: {month:02d}/{year}"]

        for summary in summaries:
            budget = (
                f"Bs {summary.budget:.2f}"
                if summary.budget is not None
                else "Sin presupuesto"
            )
            remaining = (
                f"Bs {summary.remaining:.2f}"
                if summary.remaining is not None
                else "No disponible"
            )

            lines.extend(
                [
                    "------------------------------",
                    f"Categoría: {summary.category}",
                    f"Presupuesto: {budget}",
                    f"Gastado: Bs {summary.spent:.2f}",
                    f"Disponible: {remaining}",
                    f"Estado: {summary.status}",
                ]
            )

        return "\n".join(lines)
