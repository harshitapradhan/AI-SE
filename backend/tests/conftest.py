"""Shared test fixtures."""

import pytest
from httpx import ASGITransport, AsyncClient

from app.core.config import Settings
from app.main import create_app


@pytest.fixture
def test_settings() -> Settings:
    """Override settings for test environment."""
    return Settings(
        app_env="development",
        app_debug=True,
        app_log_level="WARNING",
    )


@pytest.fixture
def app(test_settings: Settings):
    """Create FastAPI app with test settings."""
    return create_app(settings=test_settings)


@pytest.fixture
async def client(app):
    """Async HTTP client for integration tests."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
