from unittest.mock import Mock

import pytest

from expense_tracker.infrastructure.cli import app


def test_main_executes_command_and_prints_result(monkeypatch, capsys):
    container = Mock()
    container.expense_controller.get_all_expenses.return_value = "LISTA DE GASTOS"

    monkeypatch.setattr(
        app,
        "ApplicationContainer",
        lambda: container,
    )

    result = app.main(["list-expenses"])

    captured = capsys.readouterr()

    assert result == 0
    assert captured.out.strip() == "LISTA DE GASTOS"
    container.close.assert_called_once()


def test_main_closes_container_when_command_fails(monkeypatch):
    container = Mock()
    container.expense_controller.get_all_expenses.side_effect = ValueError(
        "Error de prueba"
    )

    monkeypatch.setattr(
        app,
        "ApplicationContainer",
        lambda: container,
    )

    with pytest.raises(SystemExit) as error:
        app.main(["list-expenses"])

    assert error.value.code == 2
    container.close.assert_called_once()


def test_main_handles_invalid_date(monkeypatch):
    container = Mock()

    monkeypatch.setattr(
        app,
        "ApplicationContainer",
        lambda: container,
    )

    with pytest.raises(SystemExit) as error:
        app.main(
            [
                "add-expense",
                "--amount",
                "50",
                "--category",
                "FOOD",
                "--description",
                "Test",
                "--date",
                "fecha-invalida",
            ]
        )

    assert error.value.code == 2
    container.close.assert_called_once()


def test_main_handles_invalid_decimal(monkeypatch):
    container = Mock()

    monkeypatch.setattr(
        app,
        "ApplicationContainer",
        lambda: container,
    )

    with pytest.raises(SystemExit) as error:
        app.main(
            [
                "add-expense",
                "--amount",
                "abc",
                "--category",
                "FOOD",
                "--description",
                "Test",
                "--date",
                "2026-12-02",
            ]
        )

    assert error.value.code == 2
    container.close.assert_called_once()


def test_main_handles_database_error(monkeypatch):
    container = Mock()
    container.expense_controller.get_all_expenses.side_effect = OSError(
        "Database unavailable"
    )

    monkeypatch.setattr(
        app,
        "ApplicationContainer",
        lambda: container,
    )

    with pytest.raises(SystemExit) as error:
        app.main(["list-expenses"])

    assert error.value.code == 2
    container.close.assert_called_once()
