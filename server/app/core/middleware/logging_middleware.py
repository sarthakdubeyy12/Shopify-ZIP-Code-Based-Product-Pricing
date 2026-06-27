"""
Request/response logging middleware.
"""

import time
from typing import Callable

from fastapi import Request, Response

from app.utils.helpers import generate_request_id
from app.utils.logger import logger


async def logging_middleware(request: Request, call_next: Callable) -> Response:
    """
    Middleware to log all incoming requests and outgoing responses.
    
    Args:
        request: FastAPI request object
        call_next: Next middleware/route handler
    
    Returns:
        Response object
    """
    # Generate unique request ID
    request_id = generate_request_id()
    
    # Start timer
    start_time = time.time()
    
    # Log incoming request
    logger.info(
        "Incoming request",
        extra={
            "request_id": request_id,
            "method": request.method,
            "path": request.url.path,
            "query_params": str(request.query_params),
            "client_host": request.client.host if request.client else None,
        },
    )
    
    # Add request ID to state for access in route handlers
    request.state.request_id = request_id
    
    # Process request
    response = await call_next(request)
    
    # Calculate duration
    duration = time.time() - start_time
    
    # Log outgoing response
    logger.info(
        "Outgoing response",
        extra={
            "request_id": request_id,
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "duration_seconds": round(duration, 3),
        },
    )
    
    # Add custom headers
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Response-Time"] = f"{duration:.3f}s"
    
    return response
