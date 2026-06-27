"""
Main API router aggregating all v1 routes.
"""

from fastapi import APIRouter

from app.api.v1.routes import health, pricing

# Create API router
api_router = APIRouter()

# Include sub-routers
api_router.include_router(health.router, prefix="/health", tags=["Health"])
api_router.include_router(pricing.router, prefix="/pricing", tags=["Pricing"])
