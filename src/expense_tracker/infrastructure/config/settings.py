import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[4]

DEFAULT_DATABASE_PATH = BASE_DIR / "data" / "expenses.db"

DATABASE_PATH = Path(os.getenv("EXPENSE_DATABASE_PATH", str(DEFAULT_DATABASE_PATH)))
