import sqlite3
from keep_watching.config import DB_PATH, SCHEMA_PATH

def init_db():
    schema = SCHEMA_PATH.read_text(encoding="utf-8")

    conn = sqlite3.connect(DB_PATH)

    conn.executescript(schema)

    conn.commit()
    conn.close()

def find_movie(conn: sqlite3.Connection, title: str, year: int) -> sqlite3.Row | None:
    return conn.execute(
        "SELECT * FROM movies WHERE title = ? AND year = ?",
        (title, year),
    ).fetchone()

if __name__ == "__main__":
    init_db()