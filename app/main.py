from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import ORJSONResponse

from app.core.config import settings
from app.core.db import close_db_connections
from app.core.redis import close_redis_connection
from app.modules import build_api_router


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    yield
    await close_redis_connection()
    await close_db_connections()


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version="0.1.0",
        debug=settings.DEBUG,
        default_response_class=ORJSONResponse,
        lifespan=lifespan,
    )

    allowed_origins = (
        ["*"]
        if settings.ALLOWED_ORIGINS.strip() == "*"
        else [origin.strip() for origin in settings.ALLOWED_ORIGINS.split(",")]
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(build_api_router())

    @app.get("/", tags=["System"])
    async def root() -> dict[str, str]:
        return {"service": settings.PROJECT_NAME, "status": "ok"}

    return app


app = create_app()
