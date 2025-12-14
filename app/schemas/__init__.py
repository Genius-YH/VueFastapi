"""
Pydantic schemas for request/response validation
"""

from app.schemas.common import HealthCheck, MessageResponse
from app.schemas.example import ExampleCreate, ExampleUpdate, ExampleResponse
from app.schemas.auth import (
    OAuth2LoginRequest,
    UserInfo,
    LoginResponse,
    SessionInfo,
    AuthStatusResponse,
)

__all__ = [
    "HealthCheck",
    "MessageResponse",
    "ExampleCreate",
    "ExampleUpdate",
    "ExampleResponse",
    "OAuth2LoginRequest",
    "UserInfo",
    "LoginResponse",
    "SessionInfo",
    "AuthStatusResponse",
]

