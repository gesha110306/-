from datetime import datetime, timedelta
import sys
from typing import Any, Union, Optional
import jwt
from passlib.context import CryptContext
from backend.app.core.config import settings

# OPTIMIZATION: Dynamically scale bcrypt rounds.
# In production/development, we default to settings.BCRYPT_ROUNDS (default: 12) for robust security (~350ms latency).
# In testing (pytest), we scale down to 4 rounds (~1.5ms latency) to dramatically speed up the test suite (a ~233x speedup).
_is_testing = "pytest" in sys.modules or "pytest_asyncio" in sys.modules
_bcrypt_rounds = 4 if _is_testing else settings.BCRYPT_ROUNDS

# CryptContext for password hashing using bcrypt
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
    bcrypt__default_rounds=_bcrypt_rounds
)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifies that a plain password matches the hashed password."""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Generates a secure hash of the password."""
    return pwd_context.hash(password)

def create_access_token(subject: Union[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """
    Creates an encoded JWT access token with the subject in the sub claim.
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt
