# keep-watching

_are you still watching?_

import your movies watched, get sequels that you can watch.

## How it works

1. Import your watched movies from Letterboxd.
2. Match each movie against [TMDB](https://www.themoviedb.org/).
3. Store the movie and collection data locally in SQLite.
4. Identify movies in collections you've already watched that you haven't seen yet.
5. Separate released movies from upcoming movies.

## Tech stack

* Python using uv
* SQLite
* TMDB API

## Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd keep-watching
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file and add your TMDB API token.

```env
TMDB_API=your_tmdb_api_token
```

### 4. Import watched movies

Place your Letterboxd movie export at the location configured by the application.

The current importer expects a CSV containing:

```text
Name,Year,Date
```

### 5. Import and process movies

```bash
uv run python -m keep_watching.main
```

This resolves the imported movies through TMDB and stores the relevant movie and collection data in SQLite.

### 6. Find unseen movies

```bash
uv run python -m keep_watching.unseen
```

This displays the collections you've started and identifies movies as:

* `seen`
* `not seen`
* `upcoming`

## Data

Keep Watching stores its local data in SQLite.

The database contains:

* watched entries
* movies
* movie collections
* movies that could not be matched with TMDB

TMDB data is cached locally and periodically refreshed to avoid repeatedly requesting unchanged data.

## Roadmap

* [ ] Add a proper recommendation output
* [ ] Add filtering and sorting for unseen movies
* [ ] Add a CLI interface
* [ ] Add a web interface