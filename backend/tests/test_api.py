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
    # Verify that settings relation is correctly and eagerly loaded
    assert profile_data["settings"] is not None
    assert profile_data["settings"]["theme_mode"] == "system"

    # 6. Get current user profile with invalid token
    bad_profile_response = await client.get(
        f"{settings.API_V1_STR}/auth/me",
        headers={"Authorization": "Bearer InvalidTokenStuff"}
    )
    assert bad_profile_response.status_code == status.HTTP_401_UNAUTHORIZED
