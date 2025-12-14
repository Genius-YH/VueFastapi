"""
API routers
"""

from fastapi import APIRouter
from app.routers import health, example

api_router = APIRouter()

# Include routers
api_router.include_router(health.router, tags=["Health"])
api_router.include_router(example.router, prefix="/examples", tags=["Examples"])

