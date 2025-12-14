"""
Authentication router for AD OAuth2
"""
from fastapi import APIRouter, Request, Response, HTTPException, status, Depends, Cookie
from fastapi.responses import RedirectResponse, HTMLResponse
from typing import Optional
from app.services.auth_service import AuthService
from app.schemas.auth import OAuth2LoginRequest, LoginResponse, AuthStatusResponse, SessionInfo
from app.core.config import settings

router = APIRouter()


@router.get("/authentication/ad/authorize")
async def authorize():
    """
    Redirect to OAuth2 authorization URL
    """
    auth_url = AuthService.get_oauth2_authorization_url()
    return RedirectResponse(url=auth_url)


@router.post("/authentication/ad/login")
async def ad_login(
    request: Request,
    response: Response,
):
    """
    OAuth2 callback endpoint for AD authentication
    Handles POST request from OAuth2 provider (form_post response_mode)
    
    The OAuth2 provider will POST data to this endpoint after authentication.
    The POST body may contain encrypted data that needs to be decrypted.
    """
    # Get form data from POST request
    form_data = {}
    try:
        form = await request.form()
        form_data = dict(form)
    except Exception as e:
        print(f"Error parsing form data: {e}")
    
    # Also try to get JSON body if form data is not available
    json_data = {}
    try:
        json_data = await request.json()
    except Exception:
        pass
    
    # Priority: encrypted_data > code > other form fields
    encrypted_data = form_data.get("encrypted_data") or json_data.get("encrypted_data")
    code = form_data.get("code") or json_data.get("code")
    
    # Process login - decrypt encrypted_data if provided
    login_result = await AuthService.process_oauth2_login(
        encrypted_data=encrypted_data,
        code=code,
        form_data=form_data or json_data
    )
    
    if not login_result.success:
        # Return error page or redirect to error
        error_url = f"{settings.FRONTEND_URL}?login=error&message={login_result.message}"
        return RedirectResponse(url=error_url, status_code=status.HTTP_302_FOUND)
    
    # Set session cookie
    if login_result.session_id:
        response.set_cookie(
            key=settings.SESSION_COOKIE_NAME,
            value=login_result.session_id,
            max_age=settings.SESSION_MAX_AGE,
            httponly=True,
            secure=not settings.DEBUG,  # Use secure cookies in production
            samesite="lax"
        )
    
    # Redirect to frontend with success
    redirect_url = f"{settings.FRONTEND_URL}?login=success"
    return RedirectResponse(url=redirect_url, status_code=status.HTTP_302_FOUND)


@router.get("/authentication/status", response_model=AuthStatusResponse)
async def auth_status(session_id: Optional[str] = Cookie(None, alias=settings.SESSION_COOKIE_NAME)):
    """
    Check authentication status
    """
    if not session_id:
        return AuthStatusResponse(authenticated=False)
    
    session_info = AuthService.verify_session(session_id)
    if not session_info:
        return AuthStatusResponse(authenticated=False)
    
    return AuthStatusResponse(authenticated=True, user=session_info)


@router.post("/authentication/logout")
async def logout(response: Response):
    """
    Logout and clear session
    """
    response.delete_cookie(
        key=settings.SESSION_COOKIE_NAME,
        httponly=True,
        secure=not settings.DEBUG,
        samesite="lax"
    )
    return {"success": True, "message": "Logged out successfully"}


@router.get("/authentication/me", response_model=SessionInfo)
async def get_current_user(
    session_id: Optional[str] = Cookie(None, alias=settings.SESSION_COOKIE_NAME)
):
    """
    Get current authenticated user information
    """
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

