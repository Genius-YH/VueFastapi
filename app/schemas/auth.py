"""
Authentication schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any


class OAuth2LoginRequest(BaseModel):
    """OAuth2 login callback request schema"""
    code: Optional[str] = None
    state: Optional[str] = None
    encrypted_data: Optional[str] = Field(None, description="Encrypted OAuth2 response data")
    # Additional fields that might come from OAuth2 provider
    access_token: Optional[str] = None
    id_token: Optional[str] = None
    token_type: Optional[str] = None
    expires_in: Optional[int] = None


class UserInfo(BaseModel):
    """User information schema"""
    user_id: str
    email: str
    name: Optional[str] = None
    display_name: Optional[str] = None
    department: Optional[str] = None
    job_title: Optional[str] = None
    # Additional AD fields
    upn: Optional[str] = None  # User Principal Name
    oid: Optional[str] = None  # Object ID
    groups: Optional[list[str]] = None


class LoginResponse(BaseModel):
    """Login response schema"""
    success: bool
    message: str
    user: Optional[UserInfo] = None
    session_id: Optional[str] = None


class SessionInfo(BaseModel):
    """Session information schema"""
    user_id: str
    email: str
    name: Optional[str] = None
    authenticated: bool = True


class AuthStatusResponse(BaseModel):
    """Authentication status response"""
    authenticated: bool
    user: Optional[SessionInfo] = None

