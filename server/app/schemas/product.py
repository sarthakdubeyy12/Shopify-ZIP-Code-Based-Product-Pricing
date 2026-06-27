"""
Product-related schemas.
"""

from decimal import Decimal

from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    """Base product schema."""
    
    id: str = Field(..., description="Product identifier")
    title: str = Field(..., description="Product title")
    base_price: Decimal = Field(..., description="Base price")


class Product(ProductBase):
    """Complete product schema."""
    
    description: str | None = Field(None, description="Product description")
    image_url: str | None = Field(None, description="Product image URL")
    available: bool = Field(default=True, description="Product availability")
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "1",
                    "title": "Sample Product",
                    "base_price": 1499.00,
                    "description": "A great product",
                    "image_url": "https://example.com/product.jpg",
                    "available": True,
                }
            ]
        }
    }
