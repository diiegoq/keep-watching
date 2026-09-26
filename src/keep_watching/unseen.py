import sqlite3
from datetime import date
from keep_watching.config import DB_PATH
from keep_watching.db import find_collection
from keep_watching.models import Movie

def classify(movie_id: int, release_date: str | None, watched_ids: set[int]) -> str:
    if movie_id in watched_ids:
        return "seen"
    if not release_date:
        return "upcoming"
    if date.fromisoformat(release_date) > date.today():
        return "upcoming"
    return "not seen"

def print_unseen_sequels(conn: sqlite3.Connection) -> None:
    watched_ids = {row[0] for row in conn.execute(
        "SELECT movie_id FROM entries WHERE movie_id IS NOT NULL"
    ).fetchall()}

    collection_ids = conn.execute(
        "SELECT DISTINCT collection_id FROM movies WHERE collection_id IS NOT NULL"
    ).fetchall()

    for (cid,) in collection_ids:
        collection = find_collection(conn, cid)
        movies_in_collection = [
            m for m in (
                Movie(*row) for row in conn.execute(
                    "SELECT * FROM movies WHERE collection_id = ?", (cid,)
                ).fetchall()
            )
        ]

        # only show collections the user has actually touched
        if not any(m.id in watched_ids for m in movies_in_collection):
            continue

        movies_in_collection.sort(key=lambda m: m.release_date or "9999-99-99")

        print(f"\n{collection.name}:")
        for m in movies_in_collection:
            status = classify(m.id, m.release_date, watched_ids)
            date_str = m.release_date or "?"
            print(f"  {status}: {m.title} released {date_str}")


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    print_unseen_sequels(conn)
    conn.close()