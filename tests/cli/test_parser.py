import pytest

from expense_tracker.infrastructure.cli.parser import create_parser


def test_parser_registers_all_commands():
    parser = create_parser()

    args = parser.parse_args(["list-expenses"])

    assert args.command == "list-expenses"


@pytest.mark.parametrize(
    "command, expected",
    [
        (
            [
                "add-expense",
                "--amount",
                "50",
                "--category",
                "FOOD",
                "--description",
                "Lunch",
                "--date",
                "2026-12-02",
            ],
            "add-expense",
        ),
        (["list-expenses"], "list-expenses"),
        (
            ["list-expenses-month", "--year", "2026", "--month", "12"],
            "list-expenses-month",
        ),
        (
            [
                "set-budget",
                "--amount",
                "500",
                "--category",
                "FOOD",
                "--year",
                "2026",
                "--month",
                "12",
            ],
            "set-budget",
        ),
        (["summary", "--year", "2026", "--month", "12"], "summary"),
    ],
)
def test_parser_accepts_all_commands(command, expected):
    parser = create_parser()

    args = parser.parse_args(command)

    assert args.command == expected


def test_parser_uses_text_as_default_format():
    parser = create_parser()

    args = parser.parse_args(["list-expenses"])

    assert args.format == "text"


def test_parser_accepts_json_format():
    parser = create_parser()

    args = parser.parse_args(["list-expenses", "--format", "json"])

    assert args.format == "json"


@pytest.mark.parametrize("month", [0, 13])
def test_parser_rejects_invalid_month(month):
    parser = create_parser()

    with pytest.raises(SystemExit) as error:
        parser.parse_args(["summary", "--year", "2026", "--month", str(month)])

    assert error.value.code == 2


def test_parser_rejects_invalid_category():
    parser = create_parser()

    with pytest.raises(SystemExit) as error:
        parser.parse_args(
            [
                "add-expense",
                "--amount",
                "100",
                "--category",
                "ROPA",
                "--description",
                "Test",
                "--date",
                "2026-12-02",
            ]
        )

    assert error.value.code == 2


def test_parser_rejects_invalid_format():
    parser = create_parser()

    with pytest.raises(SystemExit) as error:
        parser.parse_args(["list-expenses", "--format", "xml"])

    assert error.value.code == 2
