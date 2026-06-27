"""
Repository for product data access.
"""

from decimal import Decimal

from app.models.domain.product import Product
from app.repositories.base_repository import BaseRepository
from app.utils.logger import logger


class ProductRepository(BaseRepository):
    """
    Repository for accessing product data.
    
    Currently uses hardcoded data. In production, this would query a database or Shopify API.
    """
    
    def get_product_by_id(self, product_id: str) -> Product | None:
        """
        Get product by ID.
        
        Args:
            product_id: Product identifier
        
        Returns:
            Product domain model or None if not found
        """
        logger.debug(f"Fetching product: {product_id}")
        
        # Mock product data (replace with actual database/API call)
        if product_id == "1":
            return Product(
                id="1",
                title="Sample Product",
                base_price=Decimal("1499.00"),
                description="A great sample product for testing",
                image_url="https://cdn.shopify.com/sample.jpg",
                available=True,
            )
        
        logger.debug(f"Product not found: {product_id}")
        return None
    
    def get_all_products(self) -> list[Product]:
        """
        Get all products.
        
        Returns:
            List of Product domain models
        """
        logger.debug("Fetching all products")
        
        # Mock product list (replace with actual database/API call)
        return [
            Product(
                id="1",
                title="Sample Product",
                base_price=Decimal("1499.00"),
                description="A great sample product for testing",
                available=True,
            )
        ]
