# Victus Club API

The backend for Victus Club, an app that helps a learning institution manage its clubs, their members and their activities. The frontend is a separate React project: [victus-club-web](https://github.com/sam-karis/victus-club-web).

This is a learning project. University students build it in small steps to practise the software development lifecycle: planning, coding, reviewing, and improving. The bigger goal is learning how to learn on your own, so expect to read docs, try things, break things and ask questions.

## What it does today

You can create clubs, list them and look one up. Each club has a unique name and a description.

| Method | Path | What it does |
| --- | --- | --- |
| GET | `/health` | Checks that the API is running |
| GET | `/version` | Shows the API version |
| GET | `/version/db` | Shows the database version, which proves the connection works |
| POST | `/clubs` | Creates a club from a `name` and `description` |
| GET | `/clubs` | Lists all clubs |
| GET | `/clubs/{club_id}` | Gets one club by its ID |

**Planned, not built yet:** membership and activities.

## What you need

- [Git](https://git-scm.com/)
- [uv](https://docs.astral.sh/uv/getting-started/installation/), which installs the Python packages, and Python 3.13 if you don't have it
- [PostgreSQL](https://www.postgresql.org/download/), installed and running

## Set it up

1. Clone the repo and install the packages:

   ```bash
   git clone https://github.com/sam-karis/victus-club-api.git
   cd victus-club-api
   uv sync
   ```

2. Create an empty PostgreSQL database. You can use a tool like pgAdmin, or the command line:

   ```bash
   createdb victus_club
   ```

3. Create a file named `.env` in the project folder with this line, using your own PostgreSQL username and password:

   ```env
   DATABASE_URL=postgresql+psycopg://your_user:your_password@localhost:5432/victus_club
   ```

   Keep `postgresql+psycopg` as it is: it selects the database driver this project uses. Git ignores `.env`, so your password stays on your computer. Never commit it.

4. Create the tables by running the migrations:

   ```bash
   uv run alembic upgrade head
   ```

5. Start the API:

   ```bash
   uv run fastapi dev
   ```

Open <http://localhost:8000/docs> to see every endpoint and try them in your browser. Start with `/version/db`: if it returns a PostgreSQL version, your setup works.

## Change the database

A migration is a small script that changes the database tables. When you change a table in `app/models.py`, add a migration too:

```bash
uv run alembic revision -m "describe your change"
```

This creates a file in `migrations/versions/`. Fill in `upgrade()` and `downgrade()`, using the existing club migration as an example, then run `uv run alembic upgrade head`.

> **Don't use `--autogenerate` yet.** Alembic can write migrations for you, but `migrations/env.py` doesn't import our models, so it thinks the `club` table should be deleted. Working out why, and fixing it, would make a good first PR.

## Check your code

[Ruff](https://docs.astral.sh/ruff/) finds common mistakes and keeps the formatting consistent. Run both commands before you open a PR:

```bash
uv run ruff check .
uv run ruff format .
```

## Project structure

```text
app/
  main.py        the endpoints
  models.py      the database tables
  schema.py      the shape of the data that requests send
  database.py    the database connection
  config.py      reads settings from .env
migrations/      the database migrations
pyproject.toml   the project's packages
```

## How we work

1. Pick an [issue](https://github.com/sam-karis/victus-club-api/issues), or open one describing what you want to do.
2. Create a branch from `main`, for example `feat/list-members`.
3. Make one small change and open a pull request. Say what you tried and what you learned, including what didn't work.
4. Review each other's work. Ask questions, and explain the reasons behind your suggestions.

Stuck? Read the error message, check the docs, and try something small. Then ask, and share what you tried.

## Learn more

- [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/): building the endpoints
- [SQLModel docs](https://sqlmodel.tiangolo.com/): defining tables and querying them
- [Alembic tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html): writing migrations
- [uv docs](https://docs.astral.sh/uv/): managing Python and packages

## Licence

[MIT](LICENSE)
