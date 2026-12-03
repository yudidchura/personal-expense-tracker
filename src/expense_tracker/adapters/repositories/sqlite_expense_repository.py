import sqlite3
from datetime import date
from decimal import Decimal
from uuid import UUID

from expense_tracker.domain.entities.category import Category
from expense_tracker.domain.entities.expense import Expense


class SQLiteExpenseRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self.connection = connection

    def save(self, expense: Expense) -> None:
        self.connection.execute(
            """
            INSERT INTO expenses (
                id, amount, category, description, expense_date
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                str(expense.id),
                str(expense.amount),
                expense.category.name,
                expense.description,
                expense.expense_date.isoformat(),
            ),
        )
        self.connection.commit()

    def get_by_id(self, expense_id: UUID) -> Expense | None:
        row = self.connection.execute(
            "SELECT * FROM expenses WHERE id = ?",
            (str(expense_id),),
        ).fetchone()

        return self._to_entity(row) if row else None

    def list_all(self) -> list[Expense]:
        rows = self.connection.execute(
            "SELECT * FROM expenses ORDER BY expense_date, id"
        ).fetchall()

        return [self._to_entity(row) for row in rows]

    def list_by_month(self, year: int, month: int) -> list[Expense]:
        prefix = f"{year:04d}-{month:02d}"

        rows = self.connection.execute(
            """
            SELECT * FROM expenses
            WHERE substr(expense_date, 1, 7) = ?
            ORDER BY expense_date, id
            """,
            (prefix,),
        ).fetchall()

        return [self._to_entity(row) for row in rows]

    def get_total_by_category_and_month(
        self,
        category: Category,
        year: int,
        month: int,
    ) -> Decimal:
        prefix = f"{year:04d}-{month:02d}"

        row = self.connection.execute(
            """
            SELECT amount FROM expenses
            WHERE category = ?
            AND substr(expense_date, 1, 7) = ?
            """,
            (category.name, prefix),
        ).fetchall()

        return sum(
            (Decimal(item["amount"]) for item in row),
            Decimal("0"),
        )

    def get_total_by_month(self, year: int, month: int) -> Decimal:
        prefix = f"{year:04d}-{month:02d}"

        rows = self.connection.execute(
            """
            SELECT amount FROM expenses
            WHERE substr(expense_date, 1, 7) = ?
            """,
            (prefix,),
        ).fetchall()

        return sum(
            (Decimal(row["amount"]) for row in rows),
            Decimal("0"),
        )

    def exists(self, expense_id: UUID) -> bool:
        row = self.connection.execute(
            "SELECT 1 FROM expenses WHERE id = ?",
            (str(expense_id),),
        ).fetchone()

        return row is not None

    @staticmethod
    def _to_entity(row: sqlite3.Row) -> Expense:
        return Expense(
            id=UUID(row["id"]),
            amount=Decimal(row["amount"]),
            category=Category[row["category"]],
            description=row["description"],
            expense_date=date.fromisoformat(row["expense_date"]),
        )
