import sqlite3
from keep_watching.config import DB_PATH, SCHEMA_PATH
from keep_watching.models import Collection, Movie, WatchedEntry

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

def find_collection(conn: sqlite3.Connection, collection_id: int) -> Collection | None:
    row = conn.execute(
        "SELECT * FROM collections WHERE id = ?",
        (collection_id,),
    ).fetchone()

    if not row: return

    return Collection(
        id=row[0], 
        name=row[1], 
        fetched_at=row[2]
    )

def insert_collection(conn: sqlite3.Connection, collection: Collection) -> None:
    conn.execute(
        """
        INSERT OR REPLACE INTO collections (id, name, fetched_at)
        VALUES (?, ?, ?)
        """,
        (collection.id, collection.name, collection.fetched_at),
    )

def insert_movie(conn: sqlite3.Connection, movie: Movie) -> None:
    conn.execute(
        """
        INSERT OR REPLACE INTO movies (id, title, year, release_date, collection_id)
        VALUES (?, ?, ?, ?, ?)
        """,
        (movie.id, movie.title, movie.year, movie.release_date, movie.collection_id),
    )

def insert_unmatched(conn: sqlite3.Connection, entry: WatchedEntry, reason: str) -> None:
    conn.execute(
        """
        INSERT INTO unmatched (title, year, watched_date, reason)
        VALUES (?, ?, ?, ?)
        """,
        (entry.title, entry.year, entry.watched_date.isoformat() if entry.watched_date else None, reason),
    )

def insert_entry(conn: sqlite3.Connection, entry: WatchedEntry) -> None:
    conn.execute(
        """
        INSERT INTO entries (title, year, watched_date, movie_id)
        VALUES (?, ?, ?, ?)
        """,
        (entry.title, entry.year, entry.watched_date.isoformat() if entry.watched_date else None, entry.movie_id),
    )

if __name__ == "__main__":
    init_db()