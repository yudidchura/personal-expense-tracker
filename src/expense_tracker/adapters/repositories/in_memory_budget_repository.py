from expense_tracker.domain.entities.budget import Budget
from expense_tracker.domain.entities.category import Category


class InMemoryBudgetRepository:
    def __init__(self) -> None:
        self._budgets: dict[tuple[Category, int, int], Budget] = {}

    def save(self, budget: Budget) -> None:
        key = (budget.category, budget.year, budget.month)
        self._budgets[key] = budget

    def get_by_category_and_month(
        self,
        category: Category,
        year: int,
        month: int,
    ) -> Budget | None:
        key = (category, year, month)
        return self._budgets.get(key)

    def list_by_month(self, year: int, month: int) -> list[Budget]:
        return [
            budget
            for budget in self._budgets.values()
            if budget.year == year and budget.month == month
        ]

    def exists_for_category_and_month(
        self,
        category: Category,
        year: int,
        month: int,
    ) -> bool:
        key = (category, year, month)
        return key in self._budgets
