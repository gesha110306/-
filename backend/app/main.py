from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.core.config import settings
from backend.app.core.error_handlers import setup_exception_handlers
from backend.app.core.logging import setup_logging, get_logger
from backend.app.api.router import api_router

# Setup structured/standard logging
setup_logging()
logger = get_logger(__name__)

# Initialize FastAPI App
app = FastAPI(
    title="HostPilot AI API",
    description="Production-quality foundation for Android AI application (HostPilot AI).",
    version="1.0.0",
    docs_url="/docs" if settings.DEBUG else None,
    redoc_url="/redoc" if settings.DEBUG else None,
    openapi_url=f"{settings.API_V1_STR}/openapi.json" if settings.DEBUG else None
)

# Configure CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust as needed for Flutter mobile app requests
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Set up global custom exceptions and unhandled exceptions handling
setup_exception_handlers(app)

# Include main api router
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
async def root() -> dict:
    """
    Root endpoint redirect or welcome metadata.
    """
    return {
        "project": "HostPilot AI",
        "api_version": "1.0.0",
        "status": "online",
        "documentation": "/docs" if settings.DEBUG else "disabled"
    }
