"""
Health check controller.
"""

from datetime import datetime

from fastapi.responses import JSONResponse

from app.config import settings
from app.schemas.health import HealthCheck
from app.utils.logger import logger


class HealthController:
    """Controller for health check endpoints."""
    
    async def check_health(self) -> HealthCheck:
        """
        Perform health check and return service status.
        
        Returns:
            HealthCheck response with status and timestamp
        """
        logger.debug("Health check requested")
        
        return HealthCheck(
            status="healthy",
            timestamp=datetime.utcnow(),
            version=settings.API_VERSION,
            environment=settings.ENVIRONMENT,
        )
