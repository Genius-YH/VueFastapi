"""
Common schemas used across the application
"""
from pydantic import BaseModel
from typing import Optional


class HealthCheck(BaseModel):
    """Health check response schema"""
    status: str
    message: str
    version: Optional[str] = None


class MessageResponse(BaseModel):
    """Generic message response schema"""
    message: str
    success: bool = True

