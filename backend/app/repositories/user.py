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
        Fetch user by unique ID, eagerly loading settings.

        ⚡ OPTIMIZATION:
        Uses `joinedload(User.settings)` to eagerly fetch the 1:1 settings relation.
        This prevents an N+1 query pattern when UserSchema is serialized (e.g., in /me)
        and prevents potential async SQLAlchemy MissingGreenlet errors.
        """
        query = select(self.model).options(joinedload(self.model.settings)).where(self.model.id == id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> Optional[User]:
        """
        Fetch user by unique email, eagerly loading settings.

        ⚡ OPTIMIZATION:
        Uses `joinedload(User.settings)` to eagerly fetch the 1:1 settings relation,
        eliminating performance-degrading extra database queries when checking user profile.
        """
        query = select(self.model).options(joinedload(self.model.settings)).where(self.model.email == email)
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
