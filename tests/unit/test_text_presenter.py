from datetime import date
from decimal import Decimal
from uuid import uuid4

from expense_tracker.adapters.presenters.text_presenter import TextPresenter
from expense_tracker.application.dto.budget_response import BudgetResponse
from expense_tracker.application.dto.budget_summary_response import (
    BudgetSummaryResponse,
)
from expense_tracker.application.dto.expense_response import ExpenseResponse


def test_present_expense():
    expense = ExpenseResponse(
        id=uuid4(),
        amount=Decimal("45.50"),
        category="Alimentación",
        description="Compra de alimentos",
        expense_date=date(2026, 12, 2),
    )

    result = TextPresenter.present_expense(expense)

    assert "GASTO REGISTRADO" in result
    assert "Monto: Bs 45.50" in result
    assert "Categoría: Alimentación" in result
    assert "Descripción: Compra de alimentos" in result
    assert "Fecha: 2026-12-02" in result


def test_present_expenses():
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

    result = TextPresenter.present_expenses(expenses)

    assert "LISTA DE GASTOS" in result
    assert "Almuerzo" in result
    assert "Pasaje" in result
    assert "Bs 25.00" in result
    assert "Bs 10.00" in result


def test_present_expenses_returns_message_when_empty():
    result = TextPresenter.present_expenses([])

    assert result == "No hay gastos registrados."


def test_present_budget():
    budget = BudgetResponse(
        id=uuid4(),
        category="Alimentación",
        amount=Decimal("500.00"),
        year=2026,
        month=12,
    )

    result = TextPresenter.present_budget(budget)

    assert "PRESUPUESTO REGISTRADO" in result
    assert "Categoría: Alimentación" in result
    assert "Monto: Bs 500.00" in result
    assert "Periodo: 12/2026" in result


def test_present_monthly_summary():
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

    result = TextPresenter.present_monthly_summary(summaries, 2026, 12)

    assert "RESUMEN MENSUAL: 12/2026" in result
    assert "Categoría: Alimentación" in result
    assert "Presupuesto: Bs 500.00" in result
    assert "Gastado: Bs 300.00" in result
    assert "Disponible: Bs 200.00" in result
    assert "Estado: OK" in result
    assert "Presupuesto: Sin presupuesto" in result
    assert "Estado: SIN PRESUPUESTO" in result
