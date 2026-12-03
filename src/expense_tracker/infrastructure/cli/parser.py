import argparse


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="expense-tracker",
        description="Personal Expense Tracker - Manage your expenses and budgets.",
        epilog="Developed by: Yudid Zenaida Chura Caiguara",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    add_expense = subparsers.add_parser(
        "add-expense",
        help="Register a new expense.",
    )
    add_expense.add_argument(
        "--amount",
        required=True,
        help="Expense amount.",
    )
    add_expense.add_argument(
        "--category",
        required=True,
        choices=["FOOD", "TRANS", "EDU", "HEALTH", "ENTER"],
        help="Expense category.",
    )
    add_expense.add_argument(
        "--description",
        required=True,
        help="Expense description.",
    )
    add_expense.add_argument(
        "--date",
        required=True,
        help="Expense date in YYYY-MM-DD format.",
    )
    add_expense.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format.",
    )

    # List all expenses
    list_expenses = subparsers.add_parser(
        "list-expenses",
        help="List all registered expenses.",
    )
    list_expenses.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format.",
    )

    # List expenses by month
    list_month = subparsers.add_parser(
        "list-expenses-month",
        help="List expenses for a specific month.",
    )
    list_month.add_argument(
        "--year",
        type=int,
        required=True,
        help="Year of the expenses.",
    )
    list_month.add_argument(
        "--month",
        type=int,
        required=True,
        choices=range(1, 13),
        help="Month of the expenses (1-12).",
    )
    list_month.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format.",
    )

    # Register a budget
    set_budget = subparsers.add_parser(
        "set-budget",
        help="Register a monthly budget.",
    )
    set_budget.add_argument(
        "--amount",
        required=True,
        help="Budget amount.",
    )
    set_budget.add_argument(
        "--category",
        required=True,
        choices=["FOOD", "TRANS", "EDU", "HEALTH", "ENTER"],
        help="Budget category.",
    )
    set_budget.add_argument(
        "--year",
        type=int,
        required=True,
        help="Budget year.",
    )
    set_budget.add_argument(
        "--month",
        type=int,
        required=True,
        choices=range(1, 13),
        help="Budget month (1-12).",
    )
    set_budget.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format.",
    )

    # Show monthly summary
    summary = subparsers.add_parser(
        "summary",
        help="Show the monthly budget summary.",
    )
    summary.add_argument(
        "--year",
        type=int,
        required=True,
        help="Summary year.",
    )
    summary.add_argument(
        "--month",
        type=int,
        required=True,
        choices=range(1, 13),
        help="Summary month (1-12).",
    )
    summary.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format.",
    )

    return parser
