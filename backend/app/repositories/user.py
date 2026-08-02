import uuid
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload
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
        Fetch user by unique ID with eager loading of settings relationship.
        This optimizes database access by avoiding N+1 queries and preventing
        async SQLAlchemy 'MissingGreenlet' errors when serializing User schemas.
        """
        query = select(self.model).where(self.model.id == id).options(joinedload(self.model.settings))
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> Optional[User]:
        """
        Fetch user by unique email with eager loading of settings relationship.
        This optimizes database access by avoiding N+1 queries and preventing
        async SQLAlchemy 'MissingGreenlet' errors when serializing User schemas.
        """
        query = select(self.model).where(self.model.email == email).options(joinedload(self.model.settings))
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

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
