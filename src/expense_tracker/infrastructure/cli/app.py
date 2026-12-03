import argparse
from datetime import date
from decimal import Decimal, InvalidOperation

from expense_tracker.application.dto.create_budget_request import (
    CreateBudgetRequest,
)
from expense_tracker.application.dto.create_expense_request import (
    CreateExpenseRequest,
)
from expense_tracker.domain.entities.category import Category
from expense_tracker.infrastructure.cli.parser import create_parser
from expense_tracker.infrastructure.container import ApplicationContainer


def run_command(
    args: argparse.Namespace,
    container: ApplicationContainer,
) -> str:
    if args.command == "add-expense":
        request = CreateExpenseRequest(
            amount=Decimal(args.amount),
            category=Category[args.category],
            description=args.description,
            expense_date=date.fromisoformat(args.date),
        )
        return container.expense_controller.register_expense(
            request,
            args.format,
        )

    if args.command == "list-expenses":
        return container.expense_controller.get_all_expenses(args.format)

    if args.command == "list-expenses-month":
        return container.expense_controller.get_expenses_by_month(
            args.year,
            args.month,
            args.format,
        )

    if args.command == "set-budget":
        request = CreateBudgetRequest(
            category=Category[args.category],
            amount=Decimal(args.amount),
            year=args.year,
            month=args.month,
        )
        return container.budget_controller.register_budget(
            request,
            args.format,
        )

    if args.command == "summary":
        return container.budget_controller.get_monthly_summary(
            args.year,
            args.month,
            args.format,
        )

    raise ValueError("Comando no reconocido.")


def main(argv: list[str] | None = None) -> int:
    parser = create_parser()
    args = parser.parse_args(argv)

    try:
        container = ApplicationContainer()
        try:
            result = run_command(args, container)
            print(result)
        finally:
            container.close()

    except (ValueError, InvalidOperation) as error:
        parser.error(str(error))
    except OSError as error:
        parser.error(f"Database error: {error}")

    return 0
