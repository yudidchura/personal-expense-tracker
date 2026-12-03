import argparse
from datetime import date
from decimal import Decimal
from unittest.mock import Mock

import pytest

from expense_tracker.domain.entities.category import Category
from expense_tracker.infrastructure.cli.app import run_command


@pytest.fixture
def container():
    mock_container = Mock()

    mock_container.expense_controller.register_expense.return_value = "GASTO REGISTRADO"
    mock_container.expense_controller.get_all_expenses.return_value = "LISTA DE GASTOS"
    mock_container.expense_controller.get_expenses_by_month.return_value = (
        "GASTOS DEL MES"
    )
    mock_container.budget_controller.register_budget.return_value = (
        "PRESUPUESTO REGISTRADO"
    )
    mock_container.budget_controller.get_monthly_summary.return_value = (
        "RESUMEN MENSUAL"
    )

    return mock_container


def test_run_add_expense(container):
    args = argparse.Namespace(
        command="add-expense",
        amount="50.00",
        category="FOOD",
        description="Lunch",
        date="2026-12-02",
        format="text",
    )

    result = run_command(args, container)

    request = container.expense_controller.register_expense.call_args.args[0]

    assert result == "GASTO REGISTRADO"
    assert request.amount == Decimal("50.00")
    assert request.category == Category.FOOD
    assert request.description == "Lunch"
    assert request.expense_date == date(2026, 12, 2)


def test_run_list_expenses(container):
    args = argparse.Namespace(
        command="list-expenses",
        format="json",
    )

    result = run_command(args, container)

    assert result == "LISTA DE GASTOS"
    container.expense_controller.get_all_expenses.assert_called_once_with("json")


def test_run_list_expenses_by_month(container):
    args = argparse.Namespace(
        command="list-expenses-month",
        year=2026,
        month=12,
        format="text",
    )

    result = run_command(args, container)

    assert result == "GASTOS DEL MES"
    container.expense_controller.get_expenses_by_month.assert_called_once_with(
        2026, 12, "text"
    )


def test_run_set_budget(container):
    args = argparse.Namespace(
        command="set-budget",
        amount="500",
        category="FOOD",
        year=2026,
        month=12,
        format="json",
    )

    result = run_command(args, container)

    request = container.budget_controller.register_budget.call_args.args[0]

    assert result == "PRESUPUESTO REGISTRADO"
    assert request.amount == Decimal("500")
    assert request.category == Category.FOOD
    assert request.year == 2026
    assert request.month == 12


def test_run_monthly_summary(container):
    args = argparse.Namespace(
        command="summary",
        year=2026,
        month=12,
        format="json",
    )

    result = run_command(args, container)

    assert result == "RESUMEN MENSUAL"
    container.budget_controller.get_monthly_summary.assert_called_once_with(
        2026, 12, "json"
    )


def test_run_command_rejects_unknown_command(container):
    args = argparse.Namespace(
        command="unknown",
    )

    with pytest.raises(ValueError, match="Comando no reconocido"):
        run_command(args, container)
