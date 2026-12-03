from decimal import Decimal
from enum import Enum

from expense_tracker.domain.rules.budget_rules import calculate_budget_status


class BudgetStatus(Enum):
    OK = "OK"
    NEAR_LIMIT = "CERCA DEL LÍMITE"
    EXCEEDED = "EXCEDIDO"
    NO_BUDGET = "SIN PRESUPUESTO"


def get_budget_status(
    spent: Decimal,
    budget: Decimal | None,
) -> BudgetStatus:
    if budget is None:
        return BudgetStatus.NO_BUDGET

    status = calculate_budget_status(spent, budget)

    return BudgetStatus(status)
