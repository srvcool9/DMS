from typing import Any, Optional
from fastapi import status


class AppException(Exception):
    def __init__(
        self,
        message: str,
        *,
        code: str = "APP_ERROR",
        status_code: int = status.HTTP_400_BAD_REQUEST,
        details: Optional[Any] = None,
    ):
        self.message = message
        self.code = code
        self.status_code = status_code
        self.details = details

class UserAlreadyExistsException(AppException):
    def __init__(self):
        super().__init__(
            message="User with this email already exists",
            status_code=400,
            code="USER_ALREADY_EXISTS",
        )

class UnauthorizedException(AppException):
    def __init__(self, message="Unauthorized"):
        super().__init__(
            message=message,
            code="UNAUTHORIZED",
            status_code=401,
        )

