from dataclasses import dataclass
from datetime import date

@dataclass
class WatchedEntry:
    title: str
    year: int | None
    watched_date: date | None

@dataclass 
class Movie:
    id: str
    title: str
    year: int | None
    release_date: date | None
    collection_id: str | None