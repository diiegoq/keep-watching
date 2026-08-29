import csv
import sqlite3
from keep_watching.config import WATCHED_CSV, DB_PATH
from keep_watching.db import init_db, find_movie
from keep_watching.tmdb_client import search_movie_id, get_movie_details

def main():
    init_db()

    with open(WATCHED_CSV, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter=",")

        with sqlite3.connect(DB_PATH) as conn:
            # WIP: testing fetch tmdb with 3 movies at a time
            i = 0
            for row in reader:
                movie_title = row["Name"]
                release_year = int(row["Year"])
                movie = find_movie(conn, movie_title, release_year)
                i += 1 
                if i > 3: break
                if not movie: 
                    # WIP: query movie on tmdb
                    tmdb_movie_id = search_movie_id(movie_title, release_year)
                    if not tmdb_movie_id: 
                        pass
                        # TO-DO insert movie on unmatched
                    else:
                        pass
                        tmdb_movie = get_movie_details(tmdb_movie_id)
                        # TO-DO query movie details
                        # TO-DO query collection on tmdb
                        # TO-DO insert movie on db
                        # TO-DO insert collection on db
                        # if not success
                else: 
                    print("movie found") 

                # TO-DO insert entry in db  

if __name__ == "__main__":
    main()
