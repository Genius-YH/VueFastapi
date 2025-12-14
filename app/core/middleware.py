"""
Authentication middleware
"""
from fastapi import Request, HTTPException, status
from fastapi.responses import RedirectResponse
from starlette.middleware.base import BaseHTTPMiddleware
from app.core.config import settings
from app.services.auth_service import AuthService


class AuthMiddleware(BaseHTTPMiddleware):
    """
    Middleware to check authentication for protected routes
    """
    
    # Paths that don't require authentication
    EXCLUDED_PATHS = [
        "/docs",
        "/redoc",
        "/openapi.json",
        "/api/v1/health",
        "/api/v2/authentication",
    ]
    
    async def dispatch(self, request: Request, call_next):
        # Check if path is excluded
        path = request.url.path
        
        # Allow excluded paths
        if any(path.startswith(excluded) for excluded in self.EXCLUDED_PATHS):
            return await call_next(request)
        
        # Allow root path
        if path == "/":
            return await call_next(request)
        
        # Check for session cookie
        session_id = request.cookies.get(settings.SESSION_COOKIE_NAME)
        
        if not session_id:
            # Redirect to OAuth2 authorization
            auth_url = f"{request.base_url}api/v2/authentication/ad/authorize"
            return RedirectResponse(url=auth_url, status_code=status.HTTP_302_FOUND)
        
        # Verify session
        session_info = AuthService.verify_session(session_id)
        if not session_info:
            # Invalid session, redirect to auth
            auth_url = f"{request.base_url}api/v2/authentication/ad/authorize"
            return RedirectResponse(url=auth_url, status_code=status.HTTP_302_FOUND)
        
        # Add user info to request state
        request.state.user = session_info
        
        return await call_next(request)

