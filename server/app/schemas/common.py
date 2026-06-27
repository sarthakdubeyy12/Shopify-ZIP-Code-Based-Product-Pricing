"""
Common schemas used across the application.
"""

from datetime import datetime
from typing import Any, Generic, TypeVar

from pydantic import BaseModel, Field


T = TypeVar("T")


class BaseResponse(BaseModel):
    """Base response model."""
    
    success: bool = Field(..., description="Whether the operation was successful")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Response timestamp")
    message: str | None = Field(None, description="Response message")


class SuccessResponse(BaseResponse, Generic[T]):
    """Success response with data."""
    
    success: bool = Field(default=True, description="Success flag")
    data: T = Field(..., description="Response data")


class ErrorResponse(BaseResponse):
    """Error response model."""
    
    success: bool = Field(default=False, description="Success flag")
    errors: list[str] = Field(default_factory=list, description="List of errors")
