import sqlite3

from flask import current_app, g


def get_db(database_path):
    if database_path == ":memory:":
        return current_app.config["DB_CONN"]

    if "db" not in g:
        g.db = sqlite3.connect(database_path)
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(e=None):
    # Only ever closes per-request file-based connections stored on g.
    # The shared :memory: connection lives on app.config and is never
    # closed here — it needs to survive for the whole app's lifetime.
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(database_path):
    db = sqlite3.connect(database_path, check_same_thread=False)
    db.row_factory = sqlite3.Row
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS recipes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            ingredients TEXT NOT NULL,
            steps TEXT NOT NULL
        )
        """
    )
    db.commit()
    return db
