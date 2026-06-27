"""
Product domain model for Shopify Pricing Engine.

This module defines the Product entity with all necessary attributes
for pricing calculations and Shopify integration.
"""

from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from typing import Optional


@dataclass
class Product:
    """
    Product domain model representing a Shopify product.
    
    This model encapsulates all product information needed for pricing calculations.
    It supports both simple products and products with variants.
    
    Attributes:
        product_id: Unique Shopify product identifier (can be numeric or GID format)
        product_name: Display name of the product
        base_price: Base price before any location-based adjustments
        variant_id: Optional variant identifier for products with variants
        description: Optional product description
        image_url: Optional URL to product image
        sku: Optional SKU (Stock Keeping Unit)
        available: Product availability status
        created_at: Timestamp when product was created
        updated_at: Timestamp when product was last updated
        currency: Price currency code (default: USD)
        tags: Optional list of product tags for categorization
        
    Example:
        >>> product = Product(
        ...     product_id="test-product-1",
        ...     product_name="Premium Widget",
        ...     base_price=Decimal("1499.00")
        ... )
        >>> print(product.product_name)
        Premium Widget
    """
    
    # Required fields
    product_id: str
    product_name: str
    base_price: Decimal
    
    # Optional fields
    variant_id: Optional[str] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    sku: Optional[str] = None
    available: bool = True
    currency: str = "USD"
    tags: list[str] = field(default_factory=list)
    
    # Timestamps (auto-populated if not provided)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    
    def __post_init__(self) -> None:
        """
        Validate product data after initialization.
        
        Raises:
            ValueError: If validation fails
        """
        if self.base_price < 0:
            raise ValueError("Base price cannot be negative")
        
        if not self.product_id or not self.product_id.strip():
            raise ValueError("Product ID cannot be empty")
        
        if not self.product_name or not self.product_name.strip():
            raise ValueError("Product name cannot be empty")
    
    def update_price(self, new_price: Decimal) -> None:
        """
        Update the base price and refresh the updated_at timestamp.
        
        Args:
            new_price: New base price
            
        Raises:
            ValueError: If new price is negative
        """
        if new_price < 0:
            raise ValueError("Price cannot be negative")
        
        self.base_price = new_price
        self.updated_at = datetime.utcnow()
    
    def is_available(self) -> bool:
        """
        Check if product is available for purchase.
        
        Returns:
            True if product is available, False otherwise
        """
        return self.available
    
    def get_display_name(self) -> str:
        """
        Get formatted display name.
        
        Returns:
            Product name with variant if applicable
        """
        if self.variant_id:
            return f"{self.product_name} (Variant: {self.variant_id})"
        return self.product_name
