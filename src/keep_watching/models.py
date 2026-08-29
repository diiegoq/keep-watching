from dataclasses import dataclass
from datetime import date

@dataclass
class WatchedEntry:
    title: str
    year: int | None
    watched_date: date | None

@dataclass 
class Movie:
    id: int
    title: str
    year: int
    release_date: date
    collection_id: int | None