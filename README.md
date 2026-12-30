# Lab_project_MLOps

FastAPI + PostgreSQL + Redis based MLOps project setup.

## Setup Guide

### 1. Python 3.12 venv create ar activate

```bash
# venv create
python3.12 -m venv .venv

# activate (prottek naya terminal e chalate hobe)
source .venv/bin/activate

# deactivate korte
deactivate
```

### 2. Requirements install

```bash
pip install -r requirement.txt
```

Installed: FastAPI, uvicorn, python-dotenv, SQLAlchemy, psycopg2-binary, pydantic, alembic, pydantic[email]

### 3. .env file

Project root e `.env` file ache — Postgres ar Redis er connection details eikhane.
- `DATABASE_URL` — SQLAlchemy er jonno connection string
- `POSTGRES_USER` / `POSTGRES_PASSWORD` / `POSTGRES_DB` — docker-compose ei value gulo use kore
- Password e **space rakha jabe na** (DATABASE_URL bhangye jay)

### 4. Docker chalu kora (Postgres + Redis)

Docker Desktop chalu ache kina check koro, na thakle open -a Docker chalao.

```bash
# duita container ek sathe chalu (background e)
docker compose up -d

# container er status dekha
docker compose ps

# log dekha
docker compose logs -f db

# bondho kora (data thakbe volume e)
docker compose down
```

### 5. Postgres e connect

```bash
# psql er bhitore dhuka
docker compose exec db psql -U mlops_user -d mlops_db

# psql er bhitore:
#   \l  -> sob database dekha
#   \dt -> table list dekha
#   \q  -> ber howa
```

Table list directly dekhte:

```bash
docker compose exec db psql -U mlops_user -d mlops_db -c "\dt"
```

Expected table: `users` and `alembic_version`.

### 6. Alembic migration

Database container healthy howar por project root theke command gulo chalao:

```bash
# Model change theke migration file create
alembic revision --autogenerate -m "create users table"

# Migration database e apply
alembic upgrade head

# Current migration status
alembic current
```

`--autogenerate` nijer moto shell command na. Eta sobsomoy `alembic revision` er pore dite hobe.

### 7. FastAPI app run

```bash
uvicorn app.main:app --reload
```

App: `http://127.0.0.1:8000`  
Swagger docs: `http://127.0.0.1:8000/docs`

**Note:** user hobe `mlops_user` (`.env` er `POSTGRES_USER` theke),
`postgres` na — nahole "role does not exist" error asbe.

### 8. Redis test

```bash
docker compose exec redis redis-cli ping
# reply: PONG asbe
```

## Common Errors

| Error | Karon | Fix |
|---|---|---|
| `command not found: docker` | Docker binary PATH e nai | Docker Desktop app chalu koro; `~/.local/bin` e symlink ache |
| `role "postgres" does not exist` | Bhul username | `-U mlops_user` use koro |
| `unknown docker command: "compose exact"` | `exec` er jaygay `exact` lekha hoyeche | `docker compose exec db ...` use koro |
| `connection refused on localhost:5432` | PostgreSQL container chalu nai | `docker compose up -d db` chaliye `docker compose ps` diye healthy kina dekho |
| `DATABASE_URL` parse fail | password e space | `.env` e space chhara password din |

## Project Structure

```
Lab_project_MLOps/
├── .venv/              # Python 3.12 virtual environment (git-ignored)
├── .env                # environment variables (git-ignored)
├── .gitignore
├── docker-compose.yml  # Postgres 16 + Redis 7
├── alembic.ini         # Alembic configuration
├── alembic/             # Database migrations
├── app/                 # FastAPI application and SQLAlchemy models
├── requirement.txt     # Python dependencies
└── README.md
```

## Next Steps

- [x] FastAPI CRUD app (`app/main.py`)
- [x] SQLAlchemy database connection and `User` model
- [x] Alembic migration setup and initial `users` migration
- [ ] Redis integration
