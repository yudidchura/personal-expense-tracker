from dataclasses import dataclass, field
from decimal import Decimal
from uuid import UUID, uuid4

from expense_tracker.domain.entities.category import Category


@dataclass(frozen=True)
class Budget:
    category: Category
    amount: Decimal
    year: int
    month: int
    id: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        if not isinstance(self.category, Category):
            raise ValueError("La categoría del presupuesto no es válida.")

        if self.amount <= Decimal("0"):
            raise ValueError("El presupuesto debe ser mayor que cero.")

        if self.year < 2000:
            raise ValueError("El año del presupuesto no es válido.")

        if not 1 <= self.month <= 12:
            raise ValueError("El mes debe estar entre 1 y 12.")
