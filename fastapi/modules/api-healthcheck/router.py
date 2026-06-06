"""
Healthcheck router for api-healthcheck module.

Part of vibe-foundry
"""

from fastapi import APIRouter

from .models import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def healthcheck():
    """
    Healthcheck endpoint.
    
    Returns a customizable JSON response. Override HealthResponse model
    in your project to customize the response structure.
    """
    return HealthResponse()
