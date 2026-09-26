import argparse
import sqlite3

from keep_watching.config import DB_PATH
from keep_watching.models import Movie
from keep_watching.recommendations import get_recommendations


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Show movie recommendations from watched collections."
    )

    parser.add_argument(
        "--not-seen",
        action="store_true",
        help="Show only movies you have not seen.",
    )

    parser.add_argument(
        "--upcoming",
        action="store_true",
        help="Show only upcoming movies.",
    )

    parser.add_argument(
        "--collection",
        help="Show only a specific collection.",
    )

    return parser.parse_args()


def print_movie(movie: Movie, status: str) -> None:
    release_date = movie.release_date or "?"
    print(f"  {status:<8} {movie.title} ({release_date})")


def print_recommendations(
    conn: sqlite3.Connection,
    status_filter: str | None = None,
    collection_filter: str | None = None,
) -> None:
    recommendations = get_recommendations(conn)

    for collection_name in sorted(recommendations):
        movies = recommendations[collection_name]
        if (
            collection_filter
            and collection_filter.lower() not in collection_name.lower()
        ):
            continue

        filtered_movies = [
            (movie, status)
            for movie, status in movies
            if status_filter is None or status == status_filter
        ]

        if not filtered_movies:
            continue

        print(f"\n{collection_name}")

        for movie, status in filtered_movies:
            print_movie(movie, status)


def main() -> None:
    args = parse_args()

    if args.not_seen and args.upcoming:
        raise SystemExit(
            "Use either --not-seen or --upcoming, not both."
        )

    status_filter = None

    if args.not_seen:
        status_filter = "not seen"
    elif args.upcoming:
        status_filter = "upcoming"

    with sqlite3.connect(DB_PATH) as conn:
        print_recommendations(
            conn,
            status_filter=status_filter,
            collection_filter=args.collection,
        )


if __name__ == "__main__":
    main()