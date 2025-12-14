"""
Security utilities for encryption, decryption, and session management
"""
import base64
import json
from typing import Optional, Dict, Any
from cryptography.fernet import Fernet
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from app.core.config import settings


class SecurityService:
    """Security service for encryption/decryption and session management"""
    
    def __init__(self):
        # Generate or use provided secret key
        secret_key = settings.SECRET_KEY or "default-secret-key-change-in-production"
        session_secret = settings.SESSION_SECRET_KEY or secret_key
        
        # For encryption/decryption
        # Convert secret key to 32-byte key for Fernet
        key = base64.urlsafe_b64encode(secret_key.encode()[:32].ljust(32, b'0'))
        self.cipher = Fernet(key)
        
        # For session signing
        self.serializer = URLSafeTimedSerializer(session_secret)
    
    def encrypt(self, data: Dict[str, Any]) -> str:
        """
        Encrypt data dictionary to string
        
        Args:
            data: Dictionary to encrypt
            
        Returns:
            Encrypted string
        """
        json_data = json.dumps(data)
        encrypted = self.cipher.encrypt(json_data.encode())
        return base64.urlsafe_b64encode(encrypted).decode()
    
    def decrypt(self, encrypted_data: str) -> Optional[Dict[str, Any]]:
        """
        Decrypt string to dictionary
        
        Args:
            encrypted_data: Encrypted string
            
        Returns:
            Decrypted dictionary or None if decryption fails
        """
        try:
            encrypted_bytes = base64.urlsafe_b64decode(encrypted_data.encode())
            decrypted = self.cipher.decrypt(encrypted_bytes)
            return json.loads(decrypted.decode())
        except Exception as e:
            print(f"Decryption error: {e}")
            return None
    
    def create_session_token(self, data: Dict[str, Any], max_age: Optional[int] = None) -> str:
        """
        Create a signed session token
        
        Args:
            data: Data to include in session
            max_age: Maximum age in seconds (defaults to SESSION_MAX_AGE)
            
        Returns:
            Signed session token
        """
        max_age = max_age or settings.SESSION_MAX_AGE
        return self.serializer.dumps(data, max_age=max_age)
    
    def verify_session_token(self, token: str) -> Optional[Dict[str, Any]]:
        """
        Verify and extract data from session token
        
        Args:
            token: Session token to verify
            
        Returns:
            Decoded data or None if invalid/expired
        """
        try:
            return self.serializer.loads(token, max_age=settings.SESSION_MAX_AGE)
        except SignatureExpired:
            return None
        except BadSignature:
            return None
        except Exception as e:
            print(f"Session verification error: {e}")
            return None


# Global instance
security_service = SecurityService()

