import csv
import sqlite3
from keep_watching.config import WATCHED_CSV, DB_PATH
from keep_watching.db import init_db, find_movie

def main():
    init_db()

    with open(WATCHED_CSV, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter=",")

        with sqlite3.connect(DB_PATH) as conn:
            for row in reader:
                movie = find_movie(conn, row["Name"], int(row["Year"]))
                if not movie: print("movie not found")
                else: print("movie found") 

if __name__ == "__main__":
    main()
