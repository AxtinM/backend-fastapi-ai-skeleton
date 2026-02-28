from datetime import UTC, datetime


async def get_health_payload() -> dict[str, str]:
    return {
        "status": "ok",
        "timestamp": datetime.now(tz=UTC).isoformat(),
    }

