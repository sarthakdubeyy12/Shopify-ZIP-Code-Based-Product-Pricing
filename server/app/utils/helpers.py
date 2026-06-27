"""
General helper functions.
"""

from datetime import datetime
from typing import Any, Dict
from uuid import uuid4


def generate_request_id() -> str:
    """
    Generate a unique request ID.
    
    Returns:
        UUID string
    """
    return str(uuid4())


def get_timestamp() -> str:
    """
    Get current timestamp in ISO format.
    
    Returns:
        ISO formatted timestamp string
    """
    return datetime.utcnow().isoformat()


def create_response(
    success: bool,
    data: Any = None,
    message: str = "",
    errors: list[str] | None = None,
) -> Dict[str, Any]:
    """
    Create standardized API response.
    
    Args:
        success: Whether the operation was successful
        data: Response data
        message: Response message
        errors: List of error messages
    
    Returns:
        Standardized response dictionary
    """
    response = {
        "success": success,
        "timestamp": get_timestamp(),
    }
    
    if message:
        response["message"] = message
    
    if data is not None:
        response["data"] = data
    
    if errors:
        response["errors"] = errors
    
    return response
