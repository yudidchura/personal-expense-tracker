from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class BudgetSummaryResponse:
    category: str
    budget: Decimal | None
    spent: Decimal
    remaining: Decimal | None
    status: str
