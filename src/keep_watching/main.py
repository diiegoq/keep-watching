import csv
import sqlite3
from datetime import datetime, timezone
from keep_watching.models import WatchedEntry, Movie
from keep_watching.config import WATCHED_CSV, DB_PATH, COLLECTION_REFRESH_AFTER
from keep_watching.db import init_db, find_movie, find_collection, insert_movie, insert_collection, insert_unmatched, insert_entry
from keep_watching.tmdb_client import search_movie_id, get_movie_details, get_collection_details

def process_movie(conn: sqlite3.Connection, entry: WatchedEntry) -> Movie | None:
    tmdb_movie_id = search_movie_id(entry.title, entry.year)

    if not tmdb_movie_id:
        insert_unmatched(conn, entry, "Movie not found on TMDB.")
        return
    else:
        movie = get_movie_details(tmdb_movie_id)

        if movie.collection_id is not None:
            collection = find_collection(conn, movie.collection_id)
            fetch_collection = collection is None

            if collection:
                fetched_at = datetime.fromisoformat(collection.fetched_at)
                fetch_collection = fetched_at < datetime.now(timezone.utc) - COLLECTION_REFRESH_AFTER

            if fetch_collection:
                tmdb_collection, movie_ids = get_collection_details(movie.collection_id)
                insert_collection(conn, tmdb_collection)
                for movie_id in movie_ids:
                    if movie_id == movie.id: continue
                    insert_movie(conn, get_movie_details(movie_id))
        insert_movie(conn, movie)

        return movie

def main():
    init_db()

    with open(WATCHED_CSV, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter=",")

        with sqlite3.connect(DB_PATH) as conn:
            i = 1
            for row in reader:
                if i > 10: break
                i += 1

                is_unmatched = False
                entry = WatchedEntry(
                    title=row["Name"],
                    year=int(row["Year"]),
                    watched_date=row["Date"],
                    movie_id=None
                )
                movie = find_movie(conn, entry.title, entry.year)

                if movie is None:
                    movie = process_movie(conn, entry)
                    if not movie: is_unmatched = True
                else:
                    fetched_at = datetime.fromisoformat(movie.fetched_at)
                    if fetched_at < datetime.now(timezone.utc) - COLLECTION_REFRESH_AFTER:
                        movie = process_movie(conn, entry)
                        if not movie: is_unmatched = True

                if not is_unmatched:
                    entry.movie_id = movie.id

                insert_entry(conn, entry)

if __name__ == "__main__":
    main()
