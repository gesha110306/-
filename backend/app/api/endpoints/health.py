from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from backend.app.core.database import get_db
from backend.app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()

@router.get("", status_code=status.HTTP_200_OK)
async def health_check(db: AsyncSession = Depends(get_db)) -> dict:
    """
    Health check endpoint that verifies server operational state and database connection health.
    """
    logger.info("Health check endpoint pinged")

    db_status = "unhealthy"
    try:
        # Perform a lightweight raw query to verify database ping
        await db.execute(text("SELECT 1"))
        db_status = "healthy"
    except Exception as e:
        logger.error(f"Health check failed to communicate with database: {str(e)}")

    return {
        "status": "healthy" if db_status == "healthy" else "degraded",
        "database": db_status,
        "service": "HostPilot AI backend",
        "version": "1.0.0-foundation"
    }
