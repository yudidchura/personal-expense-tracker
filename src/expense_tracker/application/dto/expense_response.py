from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from uuid import UUID


@dataclass(frozen=True)
class ExpenseResponse:
    id: UUID
    amount: Decimal
    category: str
    description: str
    expense_date: date
    status: str = "SIN PRESUPUESTO"
