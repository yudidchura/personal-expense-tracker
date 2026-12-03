from decimal import Decimal
from typing import Protocol
from uuid import UUID

from expense_tracker.domain.entities.category import Category
from expense_tracker.domain.entities.expense import Expense


class ExpenseRepository(Protocol):
    def save(self, expense: Expense) -> None: ...

    def get_by_id(self, expense_id: UUID) -> Expense | None: ...

    def list_all(self) -> list[Expense]: ...

    def list_by_month(self, year: int, month: int) -> list[Expense]: ...

    def get_total_by_category_and_month(
        self,
        category: Category,
        year: int,
        month: int,
    ) -> Decimal: ...

    def get_total_by_month(self, year: int, month: int) -> Decimal: ...

    def exists(self, expense_id: UUID) -> bool: ...
