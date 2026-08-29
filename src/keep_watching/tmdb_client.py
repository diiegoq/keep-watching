import requests
from keep_watching.config import TMDB_API


def search_movie_id(title: str, year: int) -> int | None: 
    print(title, year, "----")
    response = requests.get(
        "https://api.themoviedb.org/3/search/movie",
        headers={
            "accept": "application/json",
            "Authorization": f"Bearer {TMDB_API}",
        },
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