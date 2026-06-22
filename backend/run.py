"""Uvicorn entry point for local development."""

import uvicorn

from app.core.config import get_settings


def main() -> None:
    """Run the development server."""
    settings = get_settings()
    uvicorn.run(
        "app.main:create_app",
        factory=True,
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.app_debug,
        log_level=settings.app_log_level.lower(),
    )


if __name__ == "__main__":
    main()
