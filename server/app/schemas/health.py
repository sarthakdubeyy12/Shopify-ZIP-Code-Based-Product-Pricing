"""
Health check schemas.
"""

from datetime import datetime

from pydantic import BaseModel, Field


class HealthCheck(BaseModel):
    """Health check response schema with timestamp."""
    
    status: str = Field(..., description="Service status", examples=["healthy"])
    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="Health check timestamp (ISO-8601)"
    )
    version: str = Field(..., description="API version", examples=["1.0.0"])
    environment: str = Field(..., description="Environment name", examples=["development"])
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "status": "healthy",
                    "timestamp": "2024-01-15T12:00:00Z",
                    "version": "1.0.0",
                    "environment": "development",
                }
            ]
        }
    }
