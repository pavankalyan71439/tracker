"""SQLite helpers for the team availability tracker."""
import sqlite3

DB_PATH = "team.db"

SEED_USERS = ["Asha Rao", "Ravi Kumar", "Meera Iyer", "John Dsouza", "Priya Singh"]


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                available BOOLEAN NOT NULL DEFAULT 0
            )
            """
        )
        count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        if count == 0:
            conn.executemany(
                "INSERT INTO users (name, available) VALUES (?, ?)",
                [(name, i % 2) for i, name in enumerate(SEED_USERS)],
            )


def get_users():
    with get_connection() as conn:
        return conn.execute("SELECT * FROM users ORDER BY id").fetchall()


def set_availability(user_id, available):
    with get_connection() as conn:
        cur = conn.execute(
            "UPDATE users SET available = ? WHERE id = ?",
            (1 if available else 0, user_id),
        )
        return cur.rowcount > 0
