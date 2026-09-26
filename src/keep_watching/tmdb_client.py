import time
import requests
from datetime import datetime, timezone
from keep_watching.config import TMDB_API
from keep_watching.models import Movie, Collection

HEADERS = {
    "accept": "application/json",
    "Authorization": f"Bearer {TMDB_API}",
}

def tmdb_get(url: str, params: dict | None = None, max_retries: int = 3) -> requests.Response:
    for _ in range(max_retries):
        response = requests.get(url, headers=HEADERS, params=params, timeout=10)

        if response.status_code == 429:
            retry_after = int(response.headers.get("Retry-After", 1))
            time.sleep(retry_after)
            continue

        response.raise_for_status()
        return response

    response.raise_for_status()
    return response

def search_movie_id(title: str, year: int) -> int | None:
    ## exact match
    response = tmdb_get(
        url="https://api.themoviedb.org/3/search/movie",
        params={
            "query": title,
            "primary_release_year": year,
            "include_adult": "false",
            "page": 1
            },
    )

    results = response.json().get("results", [])
    if results: return results[0]["id"]

    ## second try: loose year match
    response = tmdb_get(
        url="https://api.themoviedb.org/3/search/movie",
        params={
            "query": title,
            "year": year,
            "include_adult": "false",
            "page": 1,
        },
    )

    results = response.json().get("results", [])
    if not results: return

    first_hit = results[0]

    if year - 1 <= int(first_hit["release_date"][:4]) <= year + 1: return first_hit["id"]

    return

def get_movie_details(movie_id: int) -> Movie:
    response = tmdb_get(
        url=f"https://api.themoviedb.org/3/movie/{movie_id}"
    )

    result = response.json()

    collection = result["belongs_to_collection"]

    return Movie(
        id=result["id"],
        title=result["title"],
        year=int(result["release_date"][:4]) if result.get("release_date") else None,
        release_date=result.get("release_date") or None,
        collection_id=collection["id"] if collection else None,
        fetched_at=datetime.now(timezone.utc).isoformat(),
    )

def get_collection_details(collection_id: int) -> tuple[Collection, list[int]]:
    response = tmdb_get(
        url=f"https://api.themoviedb.org/3/collection/{collection_id}"
    )

    result = response.json()

    collection = Collection(
        id=result["id"],
        name=result["name"],
        fetched_at=datetime.now(timezone.utc).isoformat(),
    )

    movies = []
    for part in result["parts"]:
        movies.append(part["id"])

    return collection, movies

