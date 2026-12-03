from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from expense_tracker.domain.entities.category import Category


@dataclass(frozen=True)
class CreateExpenseRequest:
    amount: Decimal
    category: Category
    description: str
    expense_date: date
