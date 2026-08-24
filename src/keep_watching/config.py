from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

LETTERBOXD_DATA_DIR = PROJECT_ROOT / "letterboxd-data"
WATCHED_CSV = LETTERBOXD_DATA_DIR / "watched.csv"

DB_PATH = PROJECT_ROOT / "data" / "watched.db"
SCHEMA_PATH = PROJECT_ROOT / "schema.sql"