import csv
import sqlite3
import time
from datetime import datetime, timezone
from keep_watching.models import WatchedEntry, Movie
from keep_watching.config import WATCHED_CSV, DB_PATH, MOVIE_REFETCH_AFTER
from keep_watching.db import init_db, find_movie, find_collection, insert_movie, insert_collection, insert_unmatched, insert_entry
from keep_watching.tmdb_client import search_movie_id, get_movie_details, get_collection_details

def is_stale(fetched_at: str) -> bool:
    return datetime.fromisoformat(fetched_at) < datetime.now(timezone.utc) - MOVIE_REFETCH_AFTER

def get_or_refresh_movie(conn: sqlite3.Connection, entry: WatchedEntry) -> Movie | None:
    movie = find_movie(conn, entry.title, entry.year)

    if movie and not is_stale(movie.fetched_at): return movie

    print(f"  fetching: {entry.title} ({entry.year})")
    return process_movie(conn, entry)

def process_movie(conn: sqlite3.Connection, entry: WatchedEntry) -> Movie | None:
    tmdb_movie_id = search_movie_id(entry.title, entry.year)

    if not tmdb_movie_id:
        insert_unmatched(conn, entry, "Movie not found on TMDB.")
        return None

    movie = get_movie_details(tmdb_movie_id)
    ensure_collection(conn, movie)
    insert_movie(conn, movie)
    return movie

def ensure_collection(conn: sqlite3.Connection, movie: Movie) -> None:
    if movie.collection_id is None: return

    collection = find_collection(conn, movie.collection_id)
    if collection and not is_stale(collection.fetched_at): return

    print(f"    fetching collection id={movie.collection_id}")
    tmdb_collection, movie_ids = get_collection_details(movie.collection_id)
    insert_collection(conn, tmdb_collection)
    print(f"    collection: {tmdb_collection.name} ({len(movie_ids)} movies)")
    for movie_id in movie_ids:
        if movie_id != movie.id:
            insert_movie(conn, get_movie_details(movie_id))

def main():
    start = time.perf_counter()
    init_db()

    with open(WATCHED_CSV, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter=",")

        with sqlite3.connect(DB_PATH) as conn:
            for i, row in enumerate(reader):
                entry = WatchedEntry(
                    title=row["Name"],
                    year=int(row["Year"]),
                    watched_date=row["Date"],
                    movie_id=None
                )

                print(f"[{i}] {entry.title} ({entry.year})")
                movie = get_or_refresh_movie(conn, entry)
                entry.movie_id = movie.id if movie else None
                insert_entry(conn, entry)

    elapsed = time.perf_counter() - start
    print(f"\nDone in {elapsed:.1f}s ({elapsed / 60:.1f} min)")

if __name__ == "__main__":
    main()
