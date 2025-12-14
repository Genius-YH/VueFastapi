"""
Health check router
"""
from fastapi import APIRouter, Depends
from app.schemas.common import HealthCheck
from app.core.dependencies import get_settings
from app.core.config import Settings

router = APIRouter()


@router.get("/health", response_model=HealthCheck)
async def health_check(settings: Settings = Depends(get_settings)):
    """Health check endpoint"""
    return HealthCheck(
        status="healthy",
        message="Service is running",
        version=settings.APP_VERSION
    )

