from typing import Generic, Type, TypeVar, List, Optional, Any
import uuid
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.core.database import Base

ModelType = TypeVar("ModelType", bound=Base)

class BaseRepository(Generic[ModelType]):
    """
    Abstract generic class implementing standard CRUD repository pattern.
    """
    def __init__(self, model: Type[ModelType], session: AsyncSession):
        self.model = model
        self.session = session

    async def get(self, id: uuid.UUID) -> Optional[ModelType]:
        """Fetch entity by its unique ID."""
        query = select(self.model).where(self.model.id == id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[ModelType]:
        """Fetch list of entities with pagination."""
        query = select(self.model).offset(skip).limit(limit)
        result = await self.session.execute(query)
        return list(result.scalars().all())

    async def create(self, entity: ModelType) -> ModelType:
        """Create and add a new entity to session."""
        self.session.add(entity)
        await self.session.flush() # flush to get primary keys
        return entity

    async def update(self, entity: ModelType) -> ModelType:
        """Update an existing entity."""
        self.session.add(entity)
        await self.session.flush()
        return entity

    async def delete(self, id: uuid.UUID) -> bool:
        """Delete an entity by its ID."""
        entity = await self.get(id)
        if entity:
            await self.session.delete(entity)
            await self.session.flush()
            return True
        return False
