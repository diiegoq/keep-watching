# keep-watching

_are you still watching?_

Import your movies watched, get sequels that you can watch.

## How it works

1. Import your watched movies from Letterboxd.
2. Match each movie against [TMDB](https://www.themoviedb.org/).
3. Store movie and collection data locally in SQLite.
4. Identify collections you've already watched.
5. Classify movies in those collections as `seen`, `not seen`, or `upcoming`.
6. Display the results through the CLI.

## Tech stack

* Python using uv
* SQLite
* TMDB API

## Setup

### 1. Install dependencies

```bash
uv sync
```

### 2. Configure environment variables

Create a `.env` file in the project root and add your TMDB Read Access Token:

```env
TMDB_READ_ACCESS_TOKEN=your_tmdb_read_access_token
```

The application loads this token from `.env` when it starts.

### 3. Add your Letterboxd data

Create a `letterboxd-data` directory in the project root and place your exported watched-movies CSV there:

```text
keep-watching/
├── letterboxd-data/
│   └── watched.csv
├── data/
├── src/
├── .env
└── ...
```

The importer expects `watched.csv` to contain:

```text
Name,Year,Date
```

### 4. Import and process movies

Run:

```bash
uv run python -m keep_watching.main
```

The importer will automatically:

1. Initialize the SQLite database from `schema.sql`.
2. Read your Letterboxd watch history.
3. Match movies against TMDB.
4. Fetch collection information.
5. Store the data in `data/watched.db`.

No manual database setup is required. The database and its tables are created automatically when the importer is first run.

### 5. View recommendations

```bash
uv run python -m keep_watching.cli
```

Example:

```text
Mission: Impossible Collection

  seen     Mission: Impossible (1996-05-22)
  seen     Mission: Impossible II (2000-05-24)
  not seen Mission: Impossible III (2006-04-25)
  not seen Mission: Impossible - Ghost Protocol (2011-12-07)
  not seen Mission: Impossible - Rogue Nation (2015-07-28)
  not seen Mission: Impossible - Fallout (2018-07-25)
  not seen Mission: Impossible - Dead Reckoning Part One (2023-07-08)
  not seen Mission: Impossible - The Final Reckoning (2025-05-17)
```

#### Filtering

Show only movies you haven't watched:

```bash
uv run python -m keep_watching.cli --not-seen
```

Show only upcoming movies:

```bash
uv run python -m keep_watching.cli --upcoming
```

Show a specific collection:

```bash
uv run python -m keep_watching.cli --collection "mission"
```

Collection filters are case-insensitive and can match part of the collection name.

## Data

Keep Watching stores its local data in SQLite.

The database contains:

* watched entries
* movies
* movie collections
* movies that could not be matched with TMDB

TMDB data is cached locally and periodically refreshed to avoid repeatedly requesting unchanged data.
