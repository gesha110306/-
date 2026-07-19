from fastapi import HTTPException, status

class AppException(HTTPException):
    """Base exception for all application-specific exceptions."""
    def __init__(
        self,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail: str = "An internal server error occurred",
        error_code: str = "INTERNAL_SERVER_ERROR"
    ):
        super().__init__(status_code=status_code, detail=detail)
        self.error_code = error_code

class AuthenticationError(AppException):
    """Exception raised when authentication fails."""
    def __init__(self, detail: str = "Could not validate credentials"):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            error_code="UNAUTHORIZED"
        )

from typing import Any

class EntityNotFoundError(AppException):
    """Exception raised when a requested database entity is not found."""
    def __init__(self, entity_name: str, identifier: Any):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{entity_name} with identifier {identifier} not found",
            error_code="ENTITY_NOT_FOUND"
        )

class EntityAlreadyExistsError(AppException):
    """Exception raised when an entity already exists in the database."""
    def __init__(self, entity_name: str, identifier: Any):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"{entity_name} with identifier {identifier} already exists",
            error_code="ENTITY_ALREADY_EXISTS"
        )
