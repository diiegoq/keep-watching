import sqlite3
from datetime import date

from keep_watching.db import (
    find_collection,
    get_collection_ids,
    get_movies_by_collection,
    get_watched_movie_ids,
)
from keep_watching.models import Movie


def classify(movie: Movie, watched_ids: set[int]) -> str:
    if movie.id in watched_ids:
        return "seen"

    if not movie.release_date:
        return "upcoming"

    if date.fromisoformat(movie.release_date) > date.today():
        return "upcoming"

    return "not seen"


def get_collection_movies(conn: sqlite3.Connection, collection_id: int, watched_ids: set[int]) -> tuple[str, list[tuple[Movie, str]]] | None:
    collection = find_collection(conn, collection_id)

    if not collection: return None

    movies = get_movies_by_collection(conn, collection_id)

    if not any(movie.id in watched_ids for movie in movies): return None

    movies.sort(key=lambda movie: movie.release_date or "9999-99-99")

    classified_movies = [
        (movie, classify(movie, watched_ids))
        for movie in movies
    ]

    return collection.name, classified_movies


def get_recommendations(conn: sqlite3.Connection) -> dict[str, list[tuple[Movie, str]]]:
    watched_ids = get_watched_movie_ids(conn)
    recommendations = {}

    collection_ids = get_collection_ids(conn)

    for collection_id in collection_ids:
        result = get_collection_movies(
            conn,
            collection_id,
            watched_ids,
        )

        if result is None: continue

        collection_name, movies = result
        recommendations[collection_name] = movies

    return recommendations