"""
Dependency injection functions
"""
from typing import Generator, Optional
from fastapi import Depends, HTTPException, status, Cookie, Request
from app.core.config import settings
from app.services.auth_service import AuthService
from app.schemas.auth import SessionInfo


def get_settings():
    """Get application settings"""
    from app.core.config import settings
    return settings


def get_current_user(
    request: Request,
    session_id: Optional[str] = Cookie(None, alias=settings.SESSION_COOKIE_NAME)
) -> SessionInfo:
    """
    Dependency to get current authenticated user
    Can be used in route handlers that require authentication
    """
    # First check request state (set by middleware)
    if hasattr(request.state, "user"):
        return request.state.user
    
    # Fallback to cookie check
    if not session_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )
    
    session_info = AuthService.verify_session(session_id)
    if not session_info:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired session"
        )
    
    return session_info


# Example: Database dependency (uncomment when needed)
# def get_db() -> Generator:
#     """Database session dependency"""
#     try:
#         db = SessionLocal()
#         yield db
#     finally:
#         db.close()

