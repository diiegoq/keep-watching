from pathlib import Path
import os
from dotenv import load_dotenv
from datetime import timedelta

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# letterboxd data
LETTERBOXD_DATA_DIR = PROJECT_ROOT / "letterboxd-data"
WATCHED_CSV = LETTERBOXD_DATA_DIR / "watched.csv"

# sqlite database
DB_PATH = PROJECT_ROOT / "data" / "watched.db"
SCHEMA_PATH = PROJECT_ROOT / "schema.sql"

# tmdb api
load_dotenv(PROJECT_ROOT / ".env")
TMDB_API = os.environ["TMDB_READ_ACCESS_TOKEN"]

# refetch config
COLLECTION_REFRESH_AFTER = timedelta(days=180)
