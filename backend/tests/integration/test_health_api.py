"""Integration tests for health check API."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_health_endpoint_returns_200(client: AsyncClient):
    """GET /api/v1/health should return 200 OK."""
    response = await client.get("/api/v1/health")
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_health_endpoint_response_structure(client: AsyncClient):
    """Health response should contain required fields."""
    response = await client.get("/api/v1/health")
    data = response.json()

    assert data["status"] == "healthy"
    assert "app_name" in data
    assert "environment" in data
    assert "timestamp" in data


@pytest.mark.asyncio
async def test_health_endpoint_content_type(client: AsyncClient):
    """Health response should be JSON."""
    response = await client.get("/api/v1/health")
    assert response.headers["content-type"] == "application/json"
