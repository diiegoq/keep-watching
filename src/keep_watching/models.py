from dataclasses import dataclass
from datetime import date

@dataclass
class WatchedEntry:
    title: str
    year: int | None
    watched_date: str | None
    movie_id: int | None

@dataclass
class Movie:
    id: int
    title: str
    year: int | None
    release_date: str | None
    collection_id: int | None
    fetched_at: str

@dataclass
class Collection:
    id: int
    name: str
    fetched_at: str