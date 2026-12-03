from dataclasses import dataclass
from decimal import Decimal

from expense_tracker.domain.entities.category import Category


@dataclass(frozen=True)
class CreateBudgetRequest:
    category: Category
    amount: Decimal
    year: int
    month: int
