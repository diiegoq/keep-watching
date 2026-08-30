import requests
from datetime import datetime, timezone
from keep_watching.config import TMDB_API
from keep_watching.models import Movie, Collection

HEADERS = {
    "accept": "application/json",
    "Authorization": f"Bearer {TMDB_API}",
}

def search_movie_id(title: str, year: int) -> int | None: 
    print(title, year, "----")
    response = requests.get(
        "https://api.themoviedb.org/3/search/movie",
        headers=HEADERS,
        params={
            "query": title,
            "year": year,
            "include_adult": "false",
            "page": 1,
        },
        timeout=10,
    )

    response.raise_for_status()

    results = response.json().get("results", [])
    if not results:
        return None
    
    first_hit = results[0]

    if year - 1 <= int(first_hit["release_date"][:4]) <= year + 1: 
        print(first_hit["id"], first_hit["original_title"], first_hit["release_date"])
        return first_hit["id"]

    print("not found")
    return

def get_movie_details(movie_id: int) -> Movie:
    response = requests.get(
        f"https://api.themoviedb.org/3/movie/{movie_id}",
        headers=HEADERS,
        timeout=10,
    )

    response.raise_for_status()

    result = response.json()

    collection = result["belongs_to_collection"]

    return Movie(
        id=result["id"],
        title=result["original_title"],
        year=int(result["release_date"][:4]) if result.get("release_date") else None,
        release_date=result.get("release_date") or None,
        collection_id=collection["id"] if collection else None,
    )

def get_collection_details(collection_id: int) -> tuple[Collection, list[Movie]]:
    response = requests.get(
        f"https://api.themoviedb.org/3/collection/{collection_id}",
        headers=HEADERS,
        timeout=10,
    )

    response.raise_for_status()

    result = response.json()

    collection = Collection(
        id=result["id"],
        name=result["original_name"],
        fetched_at=datetime.now(timezone.utc).isoformat(),
    )

    movies = []
    for part in result["parts"]:
        movies.append(Movie(
            id=part["id"],
            title=part["title"],
            year=int(part["release_date"][:4]) if part.get("release_date") else None,
            release_date=part.get("release_date") or None,
            collection_id=collection.id,
        ))

    return collection, movies

