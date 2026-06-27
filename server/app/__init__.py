"""
Shopify Pricing Engine API

A production-grade FastAPI application for ZIP code-based product pricing.

Architecture:
    - Clean Architecture with layered design
    - Routes → Controllers → Services → Repositories → Models
    - Dependency injection for testability
    - Configuration-driven behavior

Layers:
    - API Layer (app/api/): HTTP routes and controllers
    - Service Layer (app/services/): Business logic
    - Repository Layer (app/repositories/): Data access
    - Model Layer (app/models/): Domain models
    - Core Layer (app/core/): Middleware, exceptions, utilities
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

# Expose key components for easy imports
from app.config import settings

__all__ = ["settings", "__version__"]
