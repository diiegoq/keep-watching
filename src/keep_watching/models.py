from dataclasses import dataclass
from datetime import date

@dataclass
class WatchedEntry:
    title: str
    year: int | None
    watched_date: date | None