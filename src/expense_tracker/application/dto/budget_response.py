from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID


@dataclass(frozen=True)
class BudgetResponse:
    id: UUID
    category: str
    amount: Decimal
    year: int
    month: int
