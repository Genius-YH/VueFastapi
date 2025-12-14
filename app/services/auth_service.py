"""
Authentication service for AD OAuth2
"""
import httpx
from typing import Optional, Dict, Any
from urllib.parse import urlencode
from app.core.config import settings
from app.core.security import security_service
from app.schemas.auth import UserInfo, LoginResponse, SessionInfo


class AuthService:
    """Service for handling authentication"""
    
    @staticmethod
    def get_oauth2_authorization_url(state: Optional[str] = None) -> str:
        """
        Generate OAuth2 authorization URL
        
        Args:
            state: Optional state parameter for CSRF protection
            
        Returns:
            OAuth2 authorization URL
        """
        params = {
            "client_id": settings.OAUTH2_CLIENT_ID,
            "response_type": "code",
            "redirect_uri": settings.OAUTH2_REDIRECT_URI or f"{settings.FRONTEND_URL}/api/v2/authentication/ad/login",
            "response_mode": "form_post",  # Use form_post for POST response
            "scope": settings.OAUTH2_SCOPE,
        }
        
        if state:
            params["state"] = state
        
        return f"{settings.OAUTH2_AUTHORIZATION_URL}?{urlencode(params)}"
    
    @staticmethod
    async def exchange_code_for_token(code: str) -> Optional[Dict[str, Any]]:
        """
        Exchange authorization code for access token
        
        Args:
            code: Authorization code from OAuth2 callback
            
        Returns:
            Token response dictionary or None if failed
        """
        if not settings.OAUTH2_CLIENT_ID or not settings.OAUTH2_CLIENT_SECRET:
            return None
        
        token_data = {
            "client_id": settings.OAUTH2_CLIENT_ID,
            "client_secret": settings.OAUTH2_CLIENT_SECRET,
            "code": code,
            "grant_type": "authorization_code",
            "redirect_uri": settings.OAUTH2_REDIRECT_URI or f"{settings.FRONTEND_URL}/api/v2/authentication/ad/login",
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    settings.OAUTH2_TOKEN_URL,
                    data=token_data,
                    headers={"Content-Type": "application/x-www-form-urlencoded"}
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            print(f"Token exchange error: {e}")
            return None
    
    @staticmethod
    async def get_user_info_from_token(access_token: str) -> Optional[Dict[str, Any]]:
        """
        Get user information from Microsoft Graph API
        
        Args:
            access_token: OAuth2 access token
            
        Returns:
            User information dictionary or None if failed
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    "https://graph.microsoft.com/v1.0/me",
                    headers={"Authorization": f"Bearer {access_token}"}
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            print(f"User info fetch error: {e}")
            return None
    
    @staticmethod
    def parse_user_info_from_decrypted_data(decrypted_data: Dict[str, Any]) -> UserInfo:
        """
        Parse user information from decrypted OAuth2 response data
        
        Args:
            decrypted_data: Decrypted data from OAuth2 callback
            
        Returns:
            UserInfo object
        """
        # Extract user information from decrypted data
        # This depends on the structure of data returned by OAuth2 provider
        user_id = decrypted_data.get("id") or decrypted_data.get("sub") or decrypted_data.get("oid", "")
        email = decrypted_data.get("email") or decrypted_data.get("mail") or decrypted_data.get("userPrincipalName", "")
        name = decrypted_data.get("name") or decrypted_data.get("displayName") or decrypted_data.get("givenName", "")
        
        return UserInfo(
            user_id=user_id,
            email=email,
            name=name,
            display_name=decrypted_data.get("displayName"),
            department=decrypted_data.get("department"),
            job_title=decrypted_data.get("jobTitle"),
            upn=decrypted_data.get("userPrincipalName"),
            oid=decrypted_data.get("oid"),
            groups=decrypted_data.get("groups", [])
        )
    
    @staticmethod
    async def process_oauth2_login(encrypted_data: Optional[str] = None, 
                                   code: Optional[str] = None,
                                   form_data: Optional[Dict[str, Any]] = None) -> LoginResponse:
        """
        Process OAuth2 login callback
        
        Args:
            encrypted_data: Encrypted data from OAuth2 callback
            code: Authorization code (if not encrypted)
            form_data: Raw form data from POST request
            
        Returns:
            LoginResponse
        """
        try:
            # If encrypted data is provided, decrypt it
            if encrypted_data:
                decrypted = security_service.decrypt(encrypted_data)
                if not decrypted:
                    return LoginResponse(
                        success=False,
                        message="Failed to decrypt authentication data"
                    )
                
                # Extract user info from decrypted data
                user_info = AuthService.parse_user_info_from_decrypted_data(decrypted)
                
            # If code is provided, exchange for token and get user info
            elif code:
                token_response = await AuthService.exchange_code_for_token(code)
                if not token_response:
                    return LoginResponse(
                        success=False,
                        message="Failed to exchange authorization code for token"
                    )
                
                access_token = token_response.get("access_token")
                if not access_token:
                    return LoginResponse(
                        success=False,
                        message="No access token in response"
                    )
                
                # Get user info from Microsoft Graph
                user_data = await AuthService.get_user_info_from_token(access_token)
                if not user_data:
                    return LoginResponse(
                        success=False,
                        message="Failed to retrieve user information"
                    )
                
                user_info = AuthService.parse_user_info_from_decrypted_data(user_data)
            
            # If form_data is provided (from form_post), process it
            elif form_data:
                # OAuth2 form_post response typically contains code or id_token
                code = form_data.get("code")
                if code:
                    token_response = await AuthService.exchange_code_for_token(code)
                    if token_response:
                        access_token = token_response.get("access_token")
                        if access_token:
                            user_data = await AuthService.get_user_info_from_token(access_token)
                            if user_data:
                                user_info = AuthService.parse_user_info_from_decrypted_data(user_data)
                            else:
                                return LoginResponse(
                                    success=False,
                                    message="Failed to retrieve user information"
                                )
                        else:
                            return LoginResponse(
                                success=False,
                                message="No access token in response"
                            )
                    else:
                        return LoginResponse(
                            success=False,
                            message="Failed to exchange authorization code"
                        )
                else:
                    return LoginResponse(
                        success=False,
                        message="No authorization code in response"
                    )
            else:
                return LoginResponse(
                    success=False,
                    message="No authentication data provided"
                )
            
            # Create session
            session_data = {
                "user_id": user_info.user_id,
                "email": user_info.email,
                "name": user_info.name,
                "display_name": user_info.display_name,
            }
            session_token = security_service.create_session_token(session_data)
            
            return LoginResponse(
                success=True,
                message="Login successful",
                user=user_info,
                session_id=session_token
            )
            
        except Exception as e:
            print(f"Login processing error: {e}")
            return LoginResponse(
                success=False,
                message=f"Login processing failed: {str(e)}"
            )
    
    @staticmethod
    def verify_session(session_token: str) -> Optional[SessionInfo]:
        """
        Verify session token and return session info
        
        Args:
            session_token: Session token to verify
            
        Returns:
            SessionInfo or None if invalid
        """
        session_data = security_service.verify_session_token(session_token)
        if not session_data:
            return None
        
        return SessionInfo(
            user_id=session_data.get("user_id", ""),
            email=session_data.get("email", ""),
            name=session_data.get("name"),
            authenticated=True
        )

