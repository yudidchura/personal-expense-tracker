import json
from datetime import date
from decimal import Decimal
from uuid import uuid4

from expense_tracker.adapters.presenters.json_presenter import JsonPresenter
from expense_tracker.application.dto.budget_response import BudgetResponse
from expense_tracker.application.dto.budget_summary_response import (
    BudgetSummaryResponse,
)
from expense_tracker.application.dto.expense_response import ExpenseResponse


def test_present_expense_returns_valid_json():
    expense_id = uuid4()
    expense = ExpenseResponse(
        id=expense_id,
        amount=Decimal("45.50"),
        category="Alimentación",
        description="Compra de alimentos",
        expense_date=date(2026, 12, 2),
    )

    result = json.loads(JsonPresenter.present_expense(expense))

    assert result["id"] == str(expense_id)
    assert result["amount"] == "45.50"
    assert result["category"] == "Alimentación"
    assert result["description"] == "Compra de alimentos"
    assert result["expense_date"] == "2026-12-02"


def test_present_expenses_returns_valid_json_list():
    expenses = [
        ExpenseResponse(
            id=uuid4(),
            amount=Decimal("25.00"),
            category="Alimentación",
            description="Almuerzo",
            expense_date=date(2026, 12, 1),
        ),
        ExpenseResponse(
            id=uuid4(),
            amount=Decimal("10.00"),
            category="Transporte",
            description="Pasaje",
            expense_date=date(2026, 12, 2),
        ),
    ]

    result = json.loads(JsonPresenter.present_expenses(expenses))

    assert len(result) == 2
    assert result[0]["amount"] == "25.00"
    assert result[1]["amount"] == "10.00"


def test_present_expenses_returns_empty_json_list():
    result = json.loads(JsonPresenter.present_expenses([]))

    assert result == []


def test_present_budget_returns_valid_json():
    budget_id = uuid4()
    budget = BudgetResponse(
        id=budget_id,
        category="Alimentación",
        amount=Decimal("500.00"),
        year=2026,
        month=12,
    )

    result = json.loads(JsonPresenter.present_budget(budget))

    assert result["id"] == str(budget_id)
    assert result["category"] == "Alimentación"
    assert result["amount"] == "500.00"
    assert result["year"] == 2026
    assert result["month"] == 12


def test_present_monthly_summary_returns_valid_json():
    summaries = [
        BudgetSummaryResponse(
            category="Alimentación",
            budget=Decimal("500.00"),
            spent=Decimal("300.00"),
            remaining=Decimal("200.00"),
            status="OK",
        ),
        BudgetSummaryResponse(
            category="Transporte",
            budget=None,
            spent=Decimal("50.00"),
            remaining=None,
            status="SIN PRESUPUESTO",
        ),
    ]

    result = json.loads(JsonPresenter.present_monthly_summary(summaries, 2026, 12))

    assert result["year"] == 2026
    assert result["month"] == 12
    assert len(result["categories"]) == 2
    assert result["categories"][0]["budget"] == "500.00"
    assert result["categories"][0]["spent"] == "300.00"
    assert result["categories"][1]["budget"] is None
    assert result["categories"][1]["remaining"] is None
