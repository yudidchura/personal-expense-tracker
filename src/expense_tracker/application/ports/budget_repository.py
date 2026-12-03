from typing import Protocol

from expense_tracker.domain.entities.budget import Budget
from expense_tracker.domain.entities.category import Category


class BudgetRepository(Protocol):
    def save(self, budget: Budget) -> None: ...

    def get_by_category_and_month(
        self,
        category: Category,
        year: int,
        month: int,
    ) -> Budget | None: ...

    def list_by_month(self, year: int, month: int) -> list[Budget]: ...

    def exists_for_category_and_month(
        self,
        category: Category,
        year: int,
        month: int,
    ) -> bool: ...
