from fastapi import APIRouter
from backend.app.api.endpoints import health, auth

api_router = APIRouter()

# Include health router
api_router.include_router(health.router, prefix="/health", tags=["Health"])

# Include auth router
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
