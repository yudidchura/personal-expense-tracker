from decimal import Decimal

from expense_tracker.domain.rules.constants import MAX_EXPENSE_AMOUNT


def validate_expense_amount(amount: Decimal) -> None:
    if amount <= Decimal("0"):
        raise ValueError("El monto del gasto debe ser mayor que cero.")

    if amount > MAX_EXPENSE_AMOUNT:
        raise ValueError(
            f"El monto máximo permitido por gasto es Bs {MAX_EXPENSE_AMOUNT}."
        )
