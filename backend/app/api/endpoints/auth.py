import uuid
from datetime import datetime
from fastapi import APIRouter, Depends, status, Header
from fastapi.security import OAuth2PasswordBearer
import jwt
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.core.config import settings
from backend.app.core.database import get_db
from backend.app.core.exceptions import AuthenticationError, EntityAlreadyExistsError, EntityNotFoundError
from backend.app.core.security import verify_password, get_password_hash, create_access_token
from backend.app.models.models import User, SettingsModel
from backend.app.repositories.user import UserRepository, SettingsRepository
from backend.app.schemas.schemas import LoginRequest, Token, UserSchema

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/login", auto_error=False)

async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db)
) -> User:
    """
    Dependency to validate the JWT access token and return the current authenticated User.
    """
    if not token:
        raise AuthenticationError(detail="Missing authorization token")

    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise AuthenticationError()
    except jwt.PyJWTError:
        raise AuthenticationError()

    user_repo = UserRepository(db)
    user = await user_repo.get(uuid.UUID(user_id))
    if not user:
        raise AuthenticationError(detail="Authenticated user no longer exists")
    return user

@router.post("/register", response_model=UserSchema, status_code=status.HTTP_201_CREATED)
async def register(request: LoginRequest, db: AsyncSession = Depends(get_db)) -> User:
    """
    Skeleton registration to create the application owner.
    In a private, single-owner system, we prevent creating multiple users if a user already exists.
    """
    user_repo = UserRepository(db)

    # Restrict to a single owner: check if any users exist
    all_users = await user_repo.get_all(limit=1)
    if all_users:
        raise EntityAlreadyExistsError(
            entity_name="User",
            identifier="System already has an owner registered. Multiple accounts are not allowed."
        )

    # Check if the email is already in use (just in case)
    existing_user = await user_repo.get_by_email(request.email)
    if existing_user:
        raise EntityAlreadyExistsError(entity_name="User", identifier=request.email)

    # Create new user
    new_user = User(
        email=request.email,
        hashed_password=get_password_hash(request.password),
        full_name="HostPilot Owner",
        is_active=True
    )
    await user_repo.create(new_user)

    # Create default settings for this user
    settings_repo = SettingsRepository(db)
    default_settings = SettingsModel(
        user_id=new_user.id,
        theme_mode="system",
        ai_temperature=0.7,
        push_notifications_enabled=True
    )
    await settings_repo.create(default_settings)

    # Associate settings on the model for response schema serialization
    new_user.settings = default_settings
    return new_user

@router.post("/login", response_model=Token)
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)) -> dict:
    """
    Verify user credentials and return a secure JWT access token.
    """
    user_repo = UserRepository(db)
    user = await user_repo.get_by_email(request.email)
    if not user or not verify_password(request.password, user.hashed_password):
        raise AuthenticationError(detail="Incorrect email or password")

    access_token = create_access_token(subject=user.id)
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.get("/me", response_model=UserSchema)
async def read_current_user(current_user: User = Depends(get_current_user)) -> User:
    """
    Retrieve current authenticated user and settings.
    """
    return current_user
