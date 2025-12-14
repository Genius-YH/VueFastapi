"""
Application configuration settings
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Application
    APP_NAME: str = "FastAPI Backend"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # API
    API_V1_PREFIX: str = "/api/v1"
    API_V2_PREFIX: str = "/api/v2"
    
    # Database (optional)
    DATABASE_URL: Optional[str] = None
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"  # Must be set in production
    SESSION_SECRET_KEY: Optional[str] = None  # If not set, uses SECRET_KEY
    SESSION_COOKIE_NAME: str = "session_id"
    SESSION_MAX_AGE: int = 3600 * 24 * 7  # 7 days in seconds
    
    # OAuth2 / AD Authentication
    OAUTH2_AUTHORIZATION_URL: str = "https://login.microsoftonline.com/common/oauth2/v2.0/authorize"
    OAUTH2_TOKEN_URL: str = "https://login.microsoftonline.com/common/oauth2/v2.0/token"
    OAUTH2_CLIENT_ID: Optional[str] = None
    OAUTH2_CLIENT_SECRET: Optional[str] = None
    OAUTH2_REDIRECT_URI: Optional[str] = None  # Should be set to /api/v2/authentication/ad/login
    OAUTH2_SCOPE: str = "openid profile email"
    
    # Frontend
    FRONTEND_URL: str = "http://localhost:3000"
    AUTH_REDIRECT_URL: Optional[str] = None  # OAuth2 authorization URL (will be constructed)
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

