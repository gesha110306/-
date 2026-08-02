import pytest
from httpx import AsyncClient
from fastapi import status
from backend.app.core.config import settings

@pytest.mark.anyio
async def test_root_endpoint(client: AsyncClient) -> None:
    """Test the root index route."""
    response = await client.get("/")
    assert response.status_code == status.HTTP_202_ACCEPTED or response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["project"] == "HostPilot AI"
    assert data["status"] == "online"

@pytest.mark.anyio
async def test_health_check_endpoint(client: AsyncClient) -> None:
    """Test health check route."""
    response = await client.get(f"{settings.API_V1_STR}/health")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["status"] in ("healthy", "degraded")
    assert data["database"] in ("healthy", "unhealthy")

@pytest.mark.anyio
async def test_auth_workflow(client: AsyncClient) -> None:
    """Test the complete auth workflow: registration, duplicate restriction, login, and profile access."""
    email = "owner@hostpilot.ai"
    password = "SuperSecurePassword123"

    # 1. Register the owner
    reg_response = await client.post(
        f"{settings.API_V1_STR}/auth/register",
        json={"email": email, "password": password}
    )
    assert reg_response.status_code == status.HTTP_201_CREATED
    reg_data = reg_response.json()
    assert reg_data["email"] == email
    assert reg_data["full_name"] == "HostPilot Owner"
    assert reg_data["is_active"] is True
    assert "id" in reg_data
    assert "settings" in reg_data
    assert reg_data["settings"]["theme_mode"] == "system"

    # 2. Try to register a second user (must fail, single-user system constraint)
    second_response = await client.post(
        f"{settings.API_V1_STR}/auth/register",
        json={"email": "hacker@hostpilot.ai", "password": password}
    )
    assert second_response.status_code == status.HTTP_400_BAD_REQUEST
    sec_data = second_response.json()
    assert sec_data["error_code"] == "ENTITY_ALREADY_EXISTS"

    # 3. Login with correct credentials
    login_response = await client.post(
        f"{settings.API_V1_STR}/auth/login",
        json={"email": email, "password": password}
    )
    assert login_response.status_code == status.HTTP_200_OK
    token_data = login_response.json()
    assert "access_token" in token_data
    assert token_data["token_type"] == "bearer"

    token = token_data["access_token"]

    # 4. Login with incorrect credentials
    bad_login = await client.post(
        f"{settings.API_V1_STR}/auth/login",
        json={"email": email, "password": "WrongPassword"}
    )
    assert bad_login.status_code == status.HTTP_401_UNAUTHORIZED

    # 5. Get current user profile (using correct JWT token)
    profile_response = await client.get(
        f"{settings.API_V1_STR}/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert profile_response.status_code == status.HTTP_200_OK
    profile_data = profile_response.json()
    assert profile_data["email"] == email
    assert profile_data["id"] == reg_data["id"]

    # 6. Get current user profile with invalid token
    bad_profile_response = await client.get(
        f"{settings.API_V1_STR}/auth/me",
        headers={"Authorization": "Bearer InvalidTokenStuff"}
    )
    assert bad_profile_response.status_code == status.HTTP_401_UNAUTHORIZED

@pytest.mark.anyio
async def test_user_repository_joined_load_optimization(db_session) -> None:
    """
    Test that UserRepository correctly preloads User.settings relationship,
    preventing MissingGreenlet exceptions or N+1 queries when session caches are expired.
    """
    from backend.app.repositories.user import UserRepository, SettingsRepository
    from backend.app.models.models import User, SettingsModel

    user_repo = UserRepository(db_session)
    settings_repo = SettingsRepository(db_session)

    # Create new user and settings
    new_user = User(
        email="optimize_test@hostpilot.ai",
        hashed_password="hashed_pwd_here",
        full_name="Optimized User",
        is_active=True
    )
    await user_repo.create(new_user)

    default_settings = SettingsModel(
        user_id=new_user.id,
        theme_mode="dark",
        ai_temperature=0.8,
        push_notifications_enabled=True
    )
    await settings_repo.create(default_settings)

    # Flush session & clear identity cache to simulate a completely new request
    await db_session.flush()
    user_id = new_user.id  # Keep ID as primitive to avoid accessing expired new_user object
    db_session.expire_all()

    # Retrieve user with joinedload optimized UserRepository.get()
    retrieved_user = await user_repo.get(user_id)
    assert retrieved_user is not None

    # Access relationship attribute - this should succeed instantly
    # without raising MissingGreenlet error or making dynamic lazy load SQL calls
    assert retrieved_user.settings is not None
    assert retrieved_user.settings.theme_mode == "dark"

    # Repeat for get_by_email()
    db_session.expire_all()
    retrieved_by_email = await user_repo.get_by_email("optimize_test@hostpilot.ai")
    assert retrieved_by_email is not None
    assert retrieved_by_email.settings is not None
    assert retrieved_by_email.settings.theme_mode == "dark"
