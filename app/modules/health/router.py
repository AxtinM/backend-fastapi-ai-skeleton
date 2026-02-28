from app.core.router import APIRouter
from app.modules.health.service import get_health_payload

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("", summary="Health check")
async def healthcheck() -> dict[str, str]:
    return await get_health_payload()

