from decimal import Decimal

from expense_tracker.domain.rules.constants import (
    ALERT_THRESHOLD_PERCENT,
    PERCENTAGE_BASE,
)


def calculate_budget_status(
    spent: Decimal,
    budget: Decimal,
) -> str:
    if budget <= Decimal("0"):
        raise ValueError("El presupuesto debe ser mayor que cero.")

    if spent < Decimal("0"):
        raise ValueError("El gasto acumulado no puede ser negativo.")

    percentage = (spent / budget) * PERCENTAGE_BASE

    if percentage > PERCENTAGE_BASE:
        return "EXCEDIDO"

    if percentage >= ALERT_THRESHOLD_PERCENT:
        return "CERCA DEL LÍMITE"

    return "OK"
