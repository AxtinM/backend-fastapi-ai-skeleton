from collections.abc import AsyncGenerator

from sqlalchemy import MetaData
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

from app.core.config import settings

NAMING_CONVENTION = {
    "ix": "ix_%(table_name)s_%(column_0_name)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s",
    "pk": "pk_%(table_name)s",
}


class Base(DeclarativeBase):
    metadata = MetaData(schema=settings.DB_SCHEMA, naming_convention=NAMING_CONVENTION)


engine_kwargs = {
    "echo": settings.SQLALCHEMY_ECHO,
    "pool_pre_ping": True,
}

if not settings.DATABASE_URI.startswith("sqlite"):
    engine_kwargs.update(
        {
            "pool_size": settings.SQLALCHEMY_POOL_SIZE,
            "max_overflow": settings.SQLALCHEMY_MAX_OVERFLOW,
            "pool_timeout": settings.SQLALCHEMY_POOL_TIMEOUT,
        }
    )


engine: AsyncEngine = create_async_engine(
    settings.DATABASE_URI,
    **engine_kwargs,
)

SessionLocal: async_sessionmaker[AsyncSession] = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    async with SessionLocal() as session:
        yield session


async def close_db_connections() -> None:
    await engine.dispose()

