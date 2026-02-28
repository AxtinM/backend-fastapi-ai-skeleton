# Marketing Cortex Server

FastAPI backend skeleton with modular routing, async SQLAlchemy, Alembic migrations, and Redis support.

## Project shape
- `app/main.py`: FastAPI app factory + lifespan
- `app/core/config.py`: strict settings from `.env`
- `app/core/db.py`: SQLAlchemy engine/session/base
- `app/core/redis.py`: lazy Redis singleton manager
- `app/modules/`: feature modules (`router.py`, `service.py`, `models.py`)
- `app/migrations/`: Alembic environment and revisions

## Quick start
```bash
cp .env.example .env
uv sync
uv run python main.py
```

## Docker (via Makefile)
```bash
make up         # api + db
make up-cache   # api + db + redis
make up-view    # api + db + redis + pgadmin + redisinsight
make logs SERVICE=api
make down
```

## Migrations
```bash
make api-revision MSG="init"
make api-migrate
```

## Important note
Settings are strict: all required values must exist in `.env`, or startup fails with validation errors.
