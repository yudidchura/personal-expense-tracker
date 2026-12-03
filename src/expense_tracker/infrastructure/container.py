from expense_tracker.adapters.controllers.budget_controller import (
    BudgetController,
)
from expense_tracker.adapters.controllers.expense_controller import (
    ExpenseController,
)
from expense_tracker.adapters.repositories.sqlite_budget_repository import (
    SQLiteBudgetRepository,
)
from expense_tracker.adapters.repositories.sqlite_expense_repository import (
    SQLiteExpenseRepository,
)
from expense_tracker.application.use_cases.create_budget import CreateBudget
from expense_tracker.application.use_cases.create_expense import CreateExpense
from expense_tracker.application.use_cases.list_expenses import ListExpenses
from expense_tracker.application.use_cases.monthly_summary import MonthlySummary
from expense_tracker.infrastructure.config.settings import DATABASE_PATH
from expense_tracker.infrastructure.database.connection import DatabaseConnection


class ApplicationContainer:
    def __init__(self, database_path: str | None = None) -> None:
        resolved_database_path = (
            str(database_path) if database_path is not None else str(DATABASE_PATH)
        )

        self.database = DatabaseConnection(resolved_database_path)
        self.database.initialize()

        self.connection = self.database.connect()

        self.expense_repository = SQLiteExpenseRepository(self.connection)
        self.budget_repository = SQLiteBudgetRepository(self.connection)

        self.create_expense = CreateExpense(
            self.expense_repository,
            self.budget_repository,
        )
        self.list_expenses = ListExpenses(self.expense_repository)

        self.create_budget = CreateBudget(self.budget_repository)
        self.monthly_summary = MonthlySummary(
            self.expense_repository,
            self.budget_repository,
        )

        self.expense_controller = ExpenseController(
            self.create_expense,
            self.list_expenses,
        )

        self.budget_controller = BudgetController(
            self.create_budget,
            self.monthly_summary,
        )

    def close(self) -> None:
        self.connection.close()
