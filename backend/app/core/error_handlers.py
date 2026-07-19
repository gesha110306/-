from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from backend.app.core.exceptions import AppException
from backend.app.core.logging import get_logger

logger = get_logger(__name__)

def setup_exception_handlers(app: FastAPI) -> None:
    """
    Sets up custom exception handlers for the FastAPI application.
    This guarantees that all errors (both internal and custom) return a consistent JSON payload.
    """

    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
        logger.warning(f"AppException: {exc.detail} [Code: {exc.error_code}] on path {request.url.path}")
        return JSONResponse(
            status_code=exc.status_code,
            content=jsonable_encoder({
                "status": "error",
                "error_code": exc.error_code,
                "detail": exc.detail
            })
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        logger.error(f"Unhandled Exception: {str(exc)} on path {request.url.path}", exc_info=True)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=jsonable_encoder({
                "status": "error",
                "error_code": "INTERNAL_SERVER_ERROR",
                "detail": "An unexpected error occurred on the server."
            })
        )
