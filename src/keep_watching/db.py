import sqlite3
from keep_watching.config import DB_PATH, SCHEMA_PATH
from keep_watching.models import Collection, Movie, WatchedEntry

def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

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
        collection_id=row[4],
        fetched_at=row[5]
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
        INSERT INTO collections (id, name, fetched_at)
        VALUES (?, ?, ?)
        ON CONFLICT(id) DO UPDATE SET
            name = excluded.name,
            fetched_at = excluded.fetched_at
        """,
        (collection.id, collection.name, collection.fetched_at),
    )

def insert_movie(conn: sqlite3.Connection, movie: Movie) -> None:
    conn.execute(
        """
        INSERT INTO movies (id, title, year, release_date, collection_id, fetched_at)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(id) DO UPDATE SET
            title = excluded.title,
            year = excluded.year,
            release_date = excluded.release_date,
            collection_id = excluded.collection_id,
            fetched_at = excluded.fetched_at
        """,
        (movie.id, movie.title, movie.year, movie.release_date, movie.collection_id, movie.fetched_at),
    )

def insert_unmatched(conn: sqlite3.Connection, entry: WatchedEntry, reason: str) -> None:
    conn.execute(
        """
        INSERT INTO unmatched (title, year, watched_date, reason)
        VALUES (?, ?, ?, ?)
        """,
        (entry.title, entry.year, entry.watched_date, reason),
    )

def insert_entry(conn: sqlite3.Connection, entry: WatchedEntry) -> None:
    conn.execute(
        """
        INSERT INTO entries (title, year, watched_date, movie_id)
        VALUES (?, ?, ?, ?)
        """,
        (entry.title, entry.year, entry.watched_date, entry.movie_id),
    )

def get_watched_movie_ids(conn: sqlite3.Connection) -> set[int]:
    rows = conn.execute(
        """
        SELECT movie_id
        FROM entries
        WHERE movie_id IS NOT NULL
        """
    ).fetchall()

    return {row[0] for row in rows}

def get_collection_ids(conn: sqlite3.Connection) -> list[int]:
    rows = conn.execute(
        """
        SELECT DISTINCT collection_id
        FROM movies
        WHERE collection_id IS NOT NULL
        """
    ).fetchall()

    return [row[0] for row in rows]

def get_movies_by_collection(conn: sqlite3.Connection, collection_id: int) -> list[Movie]:
    rows = conn.execute(
        """
        SELECT *
        FROM movies
        WHERE collection_id = ?
        """,
        (collection_id,),
    ).fetchall()

    return [Movie(*row) for row in rows]

if __name__ == "__main__":
    init_db()