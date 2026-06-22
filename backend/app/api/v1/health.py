"""Health check endpoints for load balancers and orchestrators."""

from datetime import UTC, datetime

from fastapi import APIRouter, Depends

from app.core.config import Settings, get_settings
from app.schemas.health import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
async def health_check(
    settings: Settings = Depends(get_settings),
) -> HealthResponse:
    """Return application health status.

    Used by:
    - Kubernetes liveness/readiness probes
    - Load balancers (ALB, NGINX)
    - Monitoring systems (Datadog, Prometheus blackbox)
    """
    return HealthResponse(
        status="healthy",
        app_name=settings.app_name,
        environment=settings.app_env,
        timestamp=datetime.now(UTC),
    )
