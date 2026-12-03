import sqlite3
from contextlib import closing
from pathlib import Path


class DatabaseConnection:
    def __init__(self, database_path: str) -> None:
        self.database_path = database_path

    def connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize(self) -> None:
        database_directory = Path(self.database_path).parent
        database_directory.mkdir(parents=True, exist_ok=True)

        schema_path = Path(__file__).with_name("schema.sql")
        schema = schema_path.read_text(encoding="utf-8")

        with closing(self.connect()) as connection:
            connection.executescript(schema)
