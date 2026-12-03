import json
from decimal import Decimal
from unittest.mock import Mock
from uuid import uuid4

import pytest

from expense_tracker.adapters.controllers.budget_controller import (
    BudgetController,
)
from expense_tracker.application.dto.budget_response import BudgetResponse
from expense_tracker.application.dto.budget_summary_response import (
    BudgetSummaryResponse,
)
from expense_tracker.application.dto.create_budget_request import (
    CreateBudgetRequest,
)
from expense_tracker.domain.entities.category import Category


@pytest.fixture
def budget_response():
    return BudgetResponse(
        id=uuid4(),
        category="Alimentación",
        amount=Decimal("1000.00"),
        year=2026,
        month=12,
    )


@pytest.fixture
def create_request():
    return CreateBudgetRequest(
        category=Category.FOOD,
        amount=Decimal("1000.00"),
        year=2026,
        month=12,
    )


@pytest.fixture
def monthly_summaries():
    return [
        BudgetSummaryResponse(
            category="Alimentación",
            budget=Decimal("1000.00"),
            spent=Decimal("500.00"),
            remaining=Decimal("500.00"),
            status="OK",
        ),
        BudgetSummaryResponse(
            category="Transporte",
            budget=Decimal("500.00"),
            spent=Decimal("400.00"),
            remaining=Decimal("100.00"),
            status="CERCA DEL LÍMITE",
        ),
        BudgetSummaryResponse(
            category="Educación",
            budget=None,
            spent=Decimal("0.00"),
            remaining=None,
            status="SIN PRESUPUESTO",
        ),
        BudgetSummaryResponse(
            category="Salud",
            budget=Decimal("300.00"),
            spent=Decimal("350.00"),
            remaining=Decimal("-50.00"),
            status="EXCEDIDO",
        ),
        BudgetSummaryResponse(
            category="Entretenimiento",
            budget=Decimal("200.00"),
            spent=Decimal("100.00"),
            remaining=Decimal("100.00"),
            status="OK",
        ),
    ]


@pytest.fixture
def controller(budget_response, monthly_summaries):
    create_budget = Mock()
    create_budget.execute.return_value = budget_response

    monthly_summary = Mock()
    monthly_summary.execute.return_value = monthly_summaries

    return BudgetController(create_budget, monthly_summary)


def test_register_budget_returns_text(controller, create_request):
    result = controller.register_budget(create_request)

    assert "PRESUPUESTO REGISTRADO" in result
    assert "Alimentación" in result
    assert "Bs 1000.00" in result


def test_register_budget_returns_json(controller, create_request):
    result = controller.register_budget(create_request, "json")
    data = json.loads(result)

    assert data["category"] == "Alimentación"
    assert data["amount"] == "1000.00"


def test_get_monthly_summary_returns_text(controller):
    result = controller.get_monthly_summary(2026, 12)

    assert "RESUMEN MENSUAL: 12/2026" in result
    assert "Alimentación" in result
    assert "SIN PRESUPUESTO" in result
    assert "EXCEDIDO" in result


def test_get_monthly_summary_returns_json(controller):
    result = controller.get_monthly_summary(2026, 12, "json")
    data = json.loads(result)

    assert data["year"] == 2026
    assert data["month"] == 12
    assert len(data["categories"]) == 5
    assert data["categories"][2]["status"] == "SIN PRESUPUESTO"


@pytest.mark.parametrize(
    "method",
    [
        "register_budget",
        "get_monthly_summary",
    ],
)
def test_controller_rejects_invalid_output_format(
    controller,
    create_request,
    method,
):
    with pytest.raises(ValueError, match="Formato no válido"):
        if method == "register_budget":
            controller.register_budget(create_request, "xml")
        else:
            controller.get_monthly_summary(2026, 12, "xml")


def test_invalid_format_does_not_execute_use_cases(controller, create_request):
    with pytest.raises(ValueError, match="Formato no válido"):
        controller.register_budget(create_request, "xml")

    controller.create_budget.execute.assert_not_called()

    with pytest.raises(ValueError, match="Formato no válido"):
        controller.get_monthly_summary(2026, 12, "xml")

    controller.monthly_summary.execute.assert_not_called()
