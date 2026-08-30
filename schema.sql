-- keep-watching database schema

CREATE TABLE IF NOT EXISTS collections (
    id INTEGER PRIMARY KEY, -- TMDB collection ID
    name TEXT NOT NULL,
    fetched_at TEXT NOT NULL -- ISO date
);

CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY, -- TMDB movie ID
    title TEXT NOT NULL,
    year INTEGER,
    release_date TEXT, -- ISO date
    collection_id INTEGER REFERENCES collections (id),
    fetched_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    year INTEGER NOT NULL,
    watched_date TEXT,
    movie_id INTEGER REFERENCES movies (id) -- NULL until matched
);

CREATE TABLE IF NOT EXISTS unmatched (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    year INTEGER NOT NULL,
    watched_date TEXT,
    reason TEXT NOT NULL
);
