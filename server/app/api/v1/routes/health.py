"""
Health check routes.
"""

from fastapi import APIRouter

from app.api.v1.controllers.health_controller import HealthController
from app.schemas.health import HealthCheck

router = APIRouter()
controller = HealthController()


@router.get(
    "",
    response_model=HealthCheck,
    summary="Service health check",
    description="""
    Health check endpoint for monitoring and load balancers.
    
    Returns service status, timestamp, version, and environment information.
    
    **Example Response:**
    ```json
    {
        "status": "healthy",
        "timestamp": "2024-01-15T12:00:00Z",
        "version": "1.0.0",
        "environment": "development"
    }
    ```
    """,
)
async def health_check() -> HealthCheck:
    """
    Health check endpoint for monitoring and load balancers.
    
    Returns:
        HealthCheck response with service status and timestamp
    """
    return await controller.check_health()
