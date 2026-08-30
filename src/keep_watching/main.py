import csv
import sqlite3
from datetime import date, datetime, timezone
from keep_watching.models import WatchedEntry
from keep_watching.config import WATCHED_CSV, DB_PATH, COLLECTION_REFRESH_AFTER
from keep_watching.db import init_db, find_movie, find_collection, insert_movie, insert_collection, insert_unmatched, insert_entry
from keep_watching.tmdb_client import search_movie_id, get_movie_details, get_collection_details

def main():
    init_db()

    with open(WATCHED_CSV, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter=",")

        with sqlite3.connect(DB_PATH) as conn:
            unmatched = False
            i = 1
            for row in reader:
                if i > 10: break
                i += 1
                entry = WatchedEntry(
                    title=row["Name"],
                    year=int(row["Year"]),
                    watched_date=row["Date"],
                    movie_id=None
                )
                movie = find_movie(conn, entry.title, entry.year)

                if movie is None:
                    tmdb_movie_id = search_movie_id(entry.title, entry.year)

                    if not tmdb_movie_id:
                        insert_unmatched(conn, entry, "Movie not found on TMDB.")
                        unmatched = True
                    else:
                        tmdb_movie = get_movie_details(tmdb_movie_id)
                        movie = tmdb_movie

                        if tmdb_movie.collection_id is not None:
                            collection = find_collection(conn, tmdb_movie.collection_id)
                            fetch_collection = collection is None

                            if collection:
                                fetched_at = datetime.fromisoformat(collection.fetched_at)
                                if fetched_at < datetime.now(timezone.utc) - COLLECTION_REFRESH_AFTER:
                                    fetch_collection = True

                            if fetch_collection:
                                tmdb_collection, movie_ids = get_collection_details(tmdb_movie.collection_id)
                                insert_collection(conn, tmdb_collection)
                                for movie_id in movie_ids:
                                    collection_movie = get_movie_details(movie_id)
                                    insert_movie(conn, collection_movie)



                if not unmatched:
                    entry.movie_id = movie.id
                    insert_movie(conn, movie)

                insert_entry(conn, entry)

                unmatched = False

if __name__ == "__main__":
    main()
