"""Health check response schema."""

from datetime import datetime

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Standard health check response."""

    status: str = Field(
        ...,
        description="Health status: healthy | degraded | unhealthy",
        examples=["healthy"],
    )
    app_name: str = Field(..., description="Application name")
    environment: str = Field(..., description="Runtime environment")
    timestamp: datetime = Field(..., description="UTC timestamp of the check")

    model_config = {
        "json_schema_extra": {
            "example": {
                "status": "healthy",
                "app_name": "AI Repository Intelligence Platform",
                "environment": "development",
                "timestamp": "2026-06-22T12:00:00Z",
            }
        }
    }
