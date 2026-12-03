import json
from datetime import date
from decimal import Decimal
from unittest.mock import Mock
from uuid import uuid4

import pytest

from expense_tracker.adapters.controllers.expense_controller import (
    ExpenseController,
)
from expense_tracker.application.dto.create_expense_request import (
    CreateExpenseRequest,
)
from expense_tracker.application.dto.expense_response import ExpenseResponse
from expense_tracker.domain.entities.category import Category


@pytest.fixture
def expense_response():
    return ExpenseResponse(
        id=uuid4(),
        amount=Decimal("50.00"),
        category="Alimentación",
        description="Compra de alimentos",
        expense_date=date(2026, 12, 2),
    )


@pytest.fixture
def create_request():
    return CreateExpenseRequest(
        amount=Decimal("50.00"),
        category=Category.FOOD,
        description="Compra de alimentos",
        expense_date=date(2026, 12, 2),
    )


@pytest.fixture
def controller(expense_response):
    create_expense = Mock()
    create_expense.execute.return_value = expense_response

    list_expenses = Mock()
    list_expenses.execute.return_value = [expense_response]
    list_expenses.execute_by_month.return_value = [expense_response]

    return ExpenseController(create_expense, list_expenses)


def test_register_expense_returns_text(controller, create_request):
    result = controller.register_expense(create_request)

    assert "GASTO REGISTRADO" in result
    assert "Bs 50.00" in result


def test_register_expense_returns_json(controller, create_request):
    result = controller.register_expense(create_request, "json")
    data = json.loads(result)

    assert data["amount"] == "50.00"
    assert data["category"] == "Alimentación"


def test_get_all_expenses_returns_text(controller):
    result = controller.get_all_expenses()

    assert "LISTA DE GASTOS" in result
    assert "Compra de alimentos" in result


def test_get_all_expenses_returns_json(controller):
    result = controller.get_all_expenses("json")
    data = json.loads(result)

    assert len(data) == 1
    assert data[0]["category"] == "Alimentación"


def test_get_expenses_by_month_returns_text(controller):
    result = controller.get_expenses_by_month(2026, 12)

    assert "LISTA DE GASTOS" in result
    assert "Compra de alimentos" in result


def test_get_expenses_by_month_returns_json(controller):
    result = controller.get_expenses_by_month(2026, 12, "json")
    data = json.loads(result)

    assert len(data) == 1
    assert data[0]["amount"] == "50.00"


@pytest.mark.parametrize(
    "method",
    [
        "register_expense",
        "get_all_expenses",
        "get_expenses_by_month",
    ],
)
def test_controller_rejects_invalid_output_format(
    controller,
    create_request,
    method,
):
    with pytest.raises(ValueError, match="Formato no válido"):
        if method == "register_expense":
            controller.register_expense(create_request, "xml")
        elif method == "get_all_expenses":
            controller.get_all_expenses("xml")
        else:
            controller.get_expenses_by_month(2026, 12, "xml")
