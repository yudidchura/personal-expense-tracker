from decimal import Decimal

import pytest

from expense_tracker.domain.rules.budget_rules import calculate_budget_status
from expense_tracker.domain.rules.budget_status import (
    BudgetStatus,
    get_budget_status,
)


def test_budget_status_is_ok():
    status = calculate_budget_status(
        Decimal("500"),
        Decimal("1000"),
    )

    assert status == "OK"


def test_budget_status_near_limit():
    status = calculate_budget_status(
        Decimal("750"),
        Decimal("1000"),
    )

    assert status == "CERCA DEL LÍMITE"


def test_budget_status_at_100_percent():
    status = calculate_budget_status(
        Decimal("1000"),
        Decimal("1000"),
    )

    assert status == "CERCA DEL LÍMITE"


def test_budget_status_exceeded():
    status = calculate_budget_status(
        Decimal("1050"),
        Decimal("1000"),
    )

    assert status == "EXCEDIDO"


def test_budget_must_be_positive():
    with pytest.raises(ValueError):
        calculate_budget_status(
            Decimal("100"),
            Decimal("0"),
        )


def test_spent_cannot_be_negative():
    with pytest.raises(ValueError):
        calculate_budget_status(
            Decimal("-50"),
            Decimal("1000"),
        )


def test_no_budget_status():
    status = get_budget_status(
        Decimal("150"),
        None,
    )

    assert status == BudgetStatus.NO_BUDGET
