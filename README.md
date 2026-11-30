# ohtuvarasto

[![GHA status badge](https://github.com/joonapasanen/ohtuvarasto/actions/workflows/main.yml/badge.svg)](https://github.com/joonapasanen/ohtuvarasto/actions)

[![codecov](https://codecov.io/github/joonapasanen/ohtuvarasto/graph/badge.svg?token=ETWNPERCK0)](https://codecov.io/github/joonapasanen/ohtuvarasto)

## Running the app

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run
the following commands from the repository root:

```sh
uv sync
uv run python src/app.py
```

Open <http://127.0.0.1:5000> in your browser. Warehouse data is kept in memory
and is cleared when the app stops.
