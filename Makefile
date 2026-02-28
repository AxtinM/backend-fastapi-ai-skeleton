COMPOSE := docker compose --env-file .env

.PHONY: help check-env up up-cache up-view down logs api-sh api-migrate api-revision api-history api-current

help:
	@echo "make up           Start api + db"
	@echo "make up-cache     Start api + db + redis"
	@echo "make up-view      Start api + db + redis + pgadmin + redisinsight"
	@echo "make down         Stop all services"
	@echo "make logs         Stream logs (optional: SERVICE=api)"
	@echo "make api-sh       Open shell in api container"
	@echo "make api-migrate  Run alembic upgrade head in api container"
	@echo "make api-revision MSG=\"...\"  Create migration in api container"
	@echo "make api-history  Show alembic history in api container"
	@echo "make api-current  Show current alembic revision in api container"

check-env:
	@test -f .env || (echo "Missing .env. Run: cp .env.example .env"; exit 1)

up: check-env
	$(COMPOSE) up --build -d

up-cache: check-env
	$(COMPOSE) --profile cache up --build -d

up-view: check-env
	$(COMPOSE) --profile view up --build -d

down: check-env
	$(COMPOSE) down

logs: check-env
	$(COMPOSE) logs -f --tail=150 $(SERVICE)

api-sh: check-env
	$(COMPOSE) exec api sh

api-migrate: check-env
	$(COMPOSE) exec api uv run alembic upgrade head

api-revision: check-env
	@test -n "$(MSG)" || (echo "Usage: make api-revision MSG=\"create users table\""; exit 1)
	$(COMPOSE) exec api uv run alembic revision --autogenerate -m "$(MSG)"

api-history: check-env
	$(COMPOSE) exec api uv run alembic history

api-current: check-env
	$(COMPOSE) exec api uv run alembic current
