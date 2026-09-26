import sqlite3
from keep_watching.config import DB_PATH
from keep_watching.recommendations import get_recommendations

def print_recommendations(conn: sqlite3.Connection) -> None:
    recommendations = get_recommendations(conn)

    for collection_name, movies in recommendations.items():
        print(f"\n{collection_name}:")

        for movie, status in movies:
            release_date = movie.release_date or "?"
            print(
                f"  {status}: {movie.title} released {release_date}"
            )

def main() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        print_recommendations(conn)

if __name__ == "__main__":
    main()