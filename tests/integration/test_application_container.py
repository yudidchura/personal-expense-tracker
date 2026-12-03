from datetime import date
from decimal import Decimal

from expense_tracker.adapters.controllers.budget_controller import (
    BudgetController,
)
from expense_tracker.adapters.controllers.expense_controller import (
    ExpenseController,
)
from expense_tracker.application.dto.create_expense_request import (
    CreateExpenseRequest,
)
from expense_tracker.domain.entities.category import Category
from expense_tracker.infrastructure.container import ApplicationContainer


def test_container_creates_application_components(tmp_path):
    database_path = str(tmp_path / "test.db")

    container = ApplicationContainer(database_path)

    assert isinstance(container.expense_controller, ExpenseController)
    assert isinstance(container.budget_controller, BudgetController)
    assert container.connection is not None

    container.close()


def test_container_registers_expense(tmp_path):
    database_path = str(tmp_path / "test_expenses.db")
    container = ApplicationContainer(database_path)

    request = CreateExpenseRequest(
        amount=Decimal("50.00"),
        category=Category.FOOD,
        description="Compra de alimentos",
        expense_date=date.today(),
    )

    try:
        result = container.expense_controller.register_expense(request)
        expenses = container.expense_controller.get_all_expenses()

        assert "50.00" in result
        assert "Compra de alimentos" in result
        assert "Compra de alimentos" in expenses
    finally:
        container.close()


def test_container_uses_default_database_path():
    from expense_tracker.infrastructure.config.settings import DATABASE_PATH

    container = ApplicationContainer()

    try:
        assert container.database.database_path == str(DATABASE_PATH)
    finally:
        container.close()
