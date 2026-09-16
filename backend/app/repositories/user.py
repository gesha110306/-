import uuid
from typing import Optional
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.models.models import User, SettingsModel
from backend.app.repositories.base import BaseRepository

class UserRepository(BaseRepository[User]):
    """
    User repository handling user specific data access.
    """
    def __init__(self, session: AsyncSession):
        super().__init__(User, session)

    async def get(self, id: uuid.UUID) -> Optional[User]:
        """
        Fetch user by unique ID, eagerly loading the settings relationship
        to prevent N+1 lazy loading queries and async greenlet missing errors.
        """
        query = select(self.model).options(joinedload(User.settings)).where(self.model.id == id)
        result = await self.session.execute(query)
        return result.unique().scalar_one_or_none()

    async def get_by_email(self, email: str) -> Optional[User]:
        """
        Fetch user by unique email, eagerly loading the settings relationship
        to prevent N+1 lazy loading queries and async greenlet missing errors.
        """
        query = select(self.model).options(joinedload(User.settings)).where(self.model.email == email)
        result = await self.session.execute(query)
        return result.unique().scalar_one_or_none()

class SettingsRepository(BaseRepository[SettingsModel]):
    """
    Settings repository handling user preferences.
    """
    def __init__(self, session: AsyncSession):
        super().__init__(SettingsModel, session)

    async def get_by_user_id(self, user_id: str) -> Optional[SettingsModel]:
        """Fetch user settings."""
        query = select(self.model).where(self.model.user_id == user_id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
