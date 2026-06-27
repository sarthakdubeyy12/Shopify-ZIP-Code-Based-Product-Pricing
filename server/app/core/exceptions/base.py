"""
Base exception classes for the application.
"""

from fastapi import status


class AppException(Exception):
    """
    Base exception class for all application exceptions.
    """
    
    def __init__(
        self,
        message: str = "An error occurred",
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        error_code: str = "INTERNAL_ERROR",
    ):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(self.message)
