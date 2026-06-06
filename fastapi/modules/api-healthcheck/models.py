"""
Healthcheck response model for api-healthcheck module.

Part of vibe-foundry
"""

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Default healthcheck response model. Can be customized by overriding in your project."""

    status: str = "ok"
    version: str = "1.0.0"
