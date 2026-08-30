import sqlite3
from keep_watching.config import DB_PATH, SCHEMA_PATH
from keep_watching.models import Collection, Movie

def init_db():
    schema = SCHEMA_PATH.read_text(encoding="utf-8")

    conn = sqlite3.connect(DB_PATH)

    conn.executescript(schema)

    conn.commit()
    conn.close()

def find_movie(conn: sqlite3.Connection, title: str, year: int) -> Movie | None:
    row = conn.execute(
        "SELECT * FROM movies WHERE title = ? AND year = ?",
        (title, year),
    ).fetchone()

    if not row: return 

    return Movie(
        id=row[0],
        title=row[1],
        year=row[2],
        release_date=row[3],
        collection_id=row[4]
    )

def find_collection(conn: sqlite3.Connection, collection_id: int) -> sqlite3.Row | None:
    return conn.execute(
        "SELECT * FROM collections WHERE id = ?",
        (collection_id,),
    ).fetchone()
if __name__ == "__main__":
    init_db()