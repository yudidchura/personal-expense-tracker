from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from uuid import UUID, uuid4

from expense_tracker.domain.entities.category import Category
from expense_tracker.domain.rules.expense_rules import validate_expense_amount


@dataclass(frozen=True)
class Expense:
    amount: Decimal
    category: Category
    description: str
    expense_date: date
    id: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        validate_expense_amount(self.amount)

        if not isinstance(self.category, Category):
            raise ValueError("La categoría del gasto no es válida.")

        if not self.description.strip():
            raise ValueError("La descripción del gasto no puede estar vacía.")

        if self.expense_date > date.today():
            raise ValueError("La fecha del gasto no puede ser futura.")
