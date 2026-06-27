"""
Pricing-related schemas for request/response validation.
"""

from datetime import datetime
from decimal import Decimal
from typing import Any, Dict, Optional

from pydantic import BaseModel, Field, field_validator

from app.utils.validators import validate_zip_code


class PricingRequest(BaseModel):
    """
    Schema for pricing calculation request.
    
    This schema validates incoming requests for product pricing calculations
    based on ZIP code and product information.
    """
    
    zip_code: str = Field(
        ...,
        description="5-digit US ZIP code",
        examples=["75028", "10001", "90210"],
        min_length=5,
        max_length=10,
    )
    product_id: str = Field(
        ...,
        description="Product identifier (required)",
        examples=["test-product-1", "gid://shopify/Product/123"],
    )
    variant_id: Optional[str] = Field(
        default=None,
        description="Product variant identifier (optional)",
        examples=["gid://shopify/ProductVariant/456"],
    )
    
    @field_validator("zip_code")
    @classmethod
    def validate_zip_code_format(cls, v: str) -> str:
        """Validate ZIP code format."""
        if not validate_zip_code(v):
            raise ValueError("Invalid ZIP code format. Must be 5 digits or 5+4 format.")
        # Normalize to 5 digits
        return v.strip().replace("-", "")[:5]
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "zip_code": "75028",
                    "product_id": "test-product-1",
                },
                {
                    "zip_code": "10001",
                    "product_id": "gid://shopify/Product/123",
                    "variant_id": "gid://shopify/ProductVariant/456",
                },
            ]
        }
    }


class ZipCodeInfo(BaseModel):
    """Schema for ZIP code location information."""
    
    zip_code: str = Field(..., description="5-digit ZIP code")
    city: str = Field(..., description="City name", examples=["New York"])
    state: str = Field(..., description="State abbreviation", examples=["NY"])


class PricingResponse(BaseModel):
    """
    Schema for pricing calculation response.
    
    Returns the calculated price along with location information
    and metadata about the pricing calculation.
    """
    
    zip_code: str = Field(..., description="Requested ZIP code")
    product_id: str = Field(..., description="Product identifier")
    base_price: Decimal = Field(
        ...,
        description="Base price before location adjustments",
        examples=[1499.00]
    )
    applicable_price: Decimal = Field(
        ...,
        description="Final price after location-based adjustments",
        examples=[1499.00]
    )
    price: Decimal = Field(..., description="Calculated price (alias for applicable_price)", examples=[1499.00])
    display_price: str = Field(..., description="Formatted price for display", examples=["$1,499.00"])
    currency: str = Field(default="USD", description="Currency code")
    location: Optional[ZipCodeInfo] = Field(None, description="Location information")
    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="Response timestamp (ISO-8601)"
    )
    debug_info: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Debug information (only in development mode)"
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "zip_code": "75028",
                    "product_id": "test-product-1",
                    "base_price": 1499.00,
                    "applicable_price": 1499.00,
                    "price": 1499.00,
                    "display_price": "$1,499.00",
                    "currency": "USD",
                    "location": {
                        "zip_code": "75028",
                        "city": "Flower Mound",
                        "state": "TX",
                    },
                    "timestamp": "2024-01-15T12:00:00Z",
                }
            ]
        }
    }


class ZipValidationRequest(BaseModel):
    """Schema for ZIP code validation request."""
    
    zip_code: str = Field(
        ...,
        description="ZIP code to validate",
        examples=["75028", "10001"],
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {"zip_code": "75028"},
                {"zip_code": "99999"},
            ]
        }
    }


class ZipValidationResponse(BaseModel):
    """Schema for ZIP code validation response."""
    
    valid: bool = Field(..., description="Whether the ZIP code is valid")
    zip_code: str = Field(..., description="The ZIP code that was validated")
    message: str = Field(..., description="Validation result message")
    supported: bool = Field(
        default=False,
        description="Whether pricing is available for this ZIP code"
    )
    location: Optional[ZipCodeInfo] = Field(
        default=None,
        description="Location information if ZIP is supported"
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "valid": True,
                    "zip_code": "75028",
                    "message": "Valid ZIP code with pricing available",
                    "supported": True,
                    "location": {
                        "zip_code": "75028",
                        "city": "Flower Mound",
                        "state": "TX",
                    },
                },
                {
                    "valid": True,
                    "zip_code": "12345",
                    "message": "Valid ZIP code format, but no pricing available",
                    "supported": False,
                },
                {
                    "valid": False,
                    "zip_code": "123",
                    "message": "Invalid ZIP code format",
                    "supported": False,
                },
            ]
        }
    }


class ProductPricingInfo(BaseModel):
    """Schema for product pricing information by ZIP code."""
    
    zip_code: str = Field(..., description="ZIP code")
    price: Decimal = Field(..., description="Price for this ZIP code")
    display_price: str = Field(..., description="Formatted price")
    city: Optional[str] = Field(None, description="City name")
    state: Optional[str] = Field(None, description="State abbreviation")


class ProductDetailsResponse(BaseModel):
    """
    Schema for product details with all available ZIP code pricing.
    
    Returns comprehensive product information including pricing
    for all supported ZIP codes.
    """
    
    product_id: str = Field(..., description="Product identifier")
    product_name: str = Field(..., description="Product name")
    base_price: Decimal = Field(..., description="Base price")
    currency: str = Field(default="USD", description="Currency code")
    available_locations: list[ProductPricingInfo] = Field(
        ...,
        description="List of all locations with pricing"
    )
    total_locations: int = Field(..., description="Number of supported locations")
    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="Response timestamp"
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "product_id": "test-product-1",
                    "product_name": "Test Product",
                    "base_price": 1499.00,
                    "currency": "USD",
                    "available_locations": [
                        {
                            "zip_code": "75028",
                            "price": 1499.00,
                            "display_price": "$1,499.00",
                            "city": "Flower Mound",
                            "state": "TX",
                        }
                    ],
                    "total_locations": 3,
                    "timestamp": "2024-01-15T12:00:00Z",
                }
            ]
        }
    }


class ErrorResponse(BaseModel):
    """
    Schema for error responses.
    
    Provides consistent error structure across all endpoints.
    """
    
    error: str = Field(..., description="Error type")
    message: str = Field(..., description="Human-readable error message")
    details: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Additional error details"
    )
    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="Error timestamp"
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "error": "ValidationError",
                    "message": "Invalid ZIP code format",
                    "details": {"zip_code": "123"},
                    "timestamp": "2024-01-15T12:00:00Z",
                },
                {
                    "error": "NotFoundError",
                    "message": "Product not found",
                    "details": {"product_id": "invalid-product"},
                    "timestamp": "2024-01-15T12:00:00Z",
                },
            ]
        }
    }


class HealthResponse(BaseModel):
    """Schema for health check response."""
    
    status: str = Field(..., description="Health status")
    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="Health check timestamp (ISO-8601)"
    )
    version: str = Field(..., description="API version")
    environment: str = Field(..., description="Environment name")
    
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
