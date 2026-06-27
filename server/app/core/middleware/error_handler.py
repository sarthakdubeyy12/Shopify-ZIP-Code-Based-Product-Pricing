"""
Global error handler middleware.
"""

from typing import Callable

from fastapi import Request, Response, status
from fastapi.responses import JSONResponse

from app.core.exceptions.base import AppException
from app.utils.helpers import create_response
from app.utils.logger import logger


async def error_handler_middleware(request: Request, call_next: Callable) -> Response:
    """
    Middleware to handle all exceptions globally.
    
    Args:
        request: FastAPI request object
        call_next: Next middleware/route handler
    
    Returns:
        Response object
    """
    # Skip error handling for OPTIONS requests (let CORS handle them)
    if request.method == "OPTIONS":
        return await call_next(request)
    
    try:
        response = await call_next(request)
        return response
    
    except AppException as exc:
        # Handle custom application exceptions
        logger.warning(
            f"Application exception: {exc.message}",
            extra={
                "error_code": exc.error_code,
                "status_code": exc.status_code,
                "path": request.url.path,
            },
        )
        
        return JSONResponse(
            status_code=exc.status_code,
            content=create_response(
                success=False,
                message=exc.message,
                errors=[exc.error_code],
            ),
        )
    
    except ValueError as exc:
        # Handle value errors
        logger.warning(f"Value error: {str(exc)}", extra={"path": request.url.path})
        
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content=create_response(
                success=False,
                message="Invalid input value",
                errors=[str(exc)],
            ),
        )
    
    except Exception as exc:
        # Handle unexpected exceptions
        logger.error(
            f"Unexpected error: {str(exc)}",
            extra={"path": request.url.path},
            exc_info=True,
        )
        
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=create_response(
                success=False,
                message="An unexpected error occurred",
                errors=["INTERNAL_SERVER_ERROR"],
            ),
        )
