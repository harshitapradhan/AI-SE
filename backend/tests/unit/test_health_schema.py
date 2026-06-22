"""Unit tests for health check schema."""

from datetime import UTC, datetime

from app.schemas.health import HealthResponse


def test_health_response_schema_validates():
    """HealthResponse should accept valid data."""
    response = HealthResponse(
        status="healthy",
        app_name="Test App",
        environment="development",
        timestamp=datetime.now(UTC),
    )
    assert response.status == "healthy"
    assert response.app_name == "Test App"


def test_health_response_serializes_to_json():
    """HealthResponse should serialize to JSON-compatible dict."""
    ts = datetime(2026, 6, 22, 12, 0, 0, tzinfo=UTC)
    response = HealthResponse(
        status="healthy",
        app_name="Test App",
        environment="development",
        timestamp=ts,
    )
    data = response.model_dump(mode="json")
    assert data["status"] == "healthy"
    assert "timestamp" in data
