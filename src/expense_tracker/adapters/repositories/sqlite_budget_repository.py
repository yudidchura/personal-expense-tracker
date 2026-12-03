import sqlite3
from decimal import Decimal
from uuid import UUID

from expense_tracker.domain.entities.budget import Budget
from expense_tracker.domain.entities.category import Category


class SQLiteBudgetRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self.connection = connection

    def save(self, budget: Budget) -> None:
        self.connection.execute(
            """
            INSERT INTO budgets (
                id, category, amount, year, month
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                str(budget.id),
                budget.category.name,
                str(budget.amount),
                budget.year,
                budget.month,
            ),
        )
        self.connection.commit()

    def get_by_category_and_month(
        self,
        category: Category,
        year: int,
        month: int,
    ) -> Budget | None:
        row = self.connection.execute(
            """
            SELECT * FROM budgets
            WHERE category = ? AND year = ? AND month = ?
            """,
            (category.name, year, month),
        ).fetchone()

        return self._to_entity(row) if row else None

    def list_by_month(self, year: int, month: int) -> list[Budget]:
        rows = self.connection.execute(
            """
            SELECT * FROM budgets
            WHERE year = ? AND month = ?
            ORDER BY category
            """,
            (year, month),
        ).fetchall()

        return [self._to_entity(row) for row in rows]

    def exists_for_category_and_month(
        self,
        category: Category,
        year: int,
        month: int,
    ) -> bool:
        row = self.connection.execute(
            """
            SELECT 1 FROM budgets
            WHERE category = ? AND year = ? AND month = ?
            """,
            (category.name, year, month),
        ).fetchone()

        return row is not None

    @staticmethod
    def _to_entity(row: sqlite3.Row) -> Budget:
        return Budget(
            id=UUID(row["id"]),
            category=Category[row["category"]],
            amount=Decimal(row["amount"]),
            year=row["year"],
            month=row["month"],
        )
