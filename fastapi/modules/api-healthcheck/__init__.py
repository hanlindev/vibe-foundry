"""
api-healthcheck - Healthcheck endpoint for FastAPI

Part of vibe-foundry
"""

from .router import router as api_healthcheck_router
from .models import HealthResponse

__all__ = ["api_healthcheck_router", "HealthResponse"]


def register(app):
    """Auto-register this module with a FastAPI app."""
    app.include_router(api_healthcheck_router)
