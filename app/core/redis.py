import asyncio
from typing import Any

from redis.asyncio import Redis

from app.core.config import settings


class RedisClientManager:
    """Lazy async Redis singleton for app-wide reuse."""

    def __init__(self) -> None:
        self._client: Redis[Any] | None = None
        self._lock = asyncio.Lock()

    async def get_client(self) -> Redis[Any]:
        if self._client is None:
            async with self._lock:
                if self._client is None:
                    self._client = Redis.from_url(
                        settings.CACHE_REDIS_URI,
                        decode_responses=True,
                        health_check_interval=30,
                    )
        return self._client

    async def close(self) -> None:
        if self._client is None:
            return

        # redis-py async uses aclose(); close() is retained for compatibility.
        if hasattr(self._client, "aclose"):
            await self._client.aclose()
        else:
            await self._client.close()
        self._client = None


redis_manager = RedisClientManager()


async def get_redis_client() -> Redis[Any]:
    return await redis_manager.get_client()


async def close_redis_connection() -> None:
    await redis_manager.close()

