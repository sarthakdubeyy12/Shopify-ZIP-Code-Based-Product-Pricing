"""
Pricing controller for handling pricing-related requests.
"""

from typing import Any

from app.config import settings
from app.schemas.pricing import (
    PricingRequest,
    PricingResponse,
    ProductDetailsResponse,
    ZipValidationRequest,
    ZipValidationResponse,
)
from app.services.pricing_service import PricingService
from app.utils.logger import logger


class PricingController:
    """
    Controller for pricing calculation endpoints.
    
    Handles all incoming pricing-related requests and coordinates
    with the service layer to process them.
    """
    
    def __init__(self):
        """Initialize controller with pricing service."""
        self.pricing_service = PricingService()
    
    async def calculate_price(self, request: PricingRequest) -> PricingResponse:
        """
        Calculate price for given ZIP code and product.
        
        Args:
            request: Pricing request with ZIP code and product details
        
        Returns:
            PricingResponse with calculated price
        """
        logger.info(
            f"Price calculation request: ZIP {request.zip_code}, Product {request.product_id}"
        )
        
        # Include debug info in development mode
        include_debug = settings.DEBUG and settings.ENVIRONMENT == "development"
        
        # Delegate to service layer
        response = self.pricing_service.calculate_price(request, include_debug=include_debug)
        
        logger.info(f"Price calculation completed: {response.display_price}")
        
        return response
    
    async def get_product_details(self, product_id: str) -> ProductDetailsResponse:
        """
        Get product details with all available ZIP code pricing.
        
        Args:
            product_id: Product identifier
        
        Returns:
            ProductDetailsResponse with pricing for all locations
        """
        logger.info(f"Product details request: {product_id}")
        
        # Get details from service
        details = self.pricing_service.get_product_details(product_id)
        
        logger.info(f"Product details retrieved: {details['total_locations']} locations")
        
        return ProductDetailsResponse(**details)
    
    async def validate_zip_code(self, request: ZipValidationRequest) -> ZipValidationResponse:
        """
        Validate ZIP code and check if pricing is available.
        
        Args:
            request: ZIP validation request
        
        Returns:
            ZipValidationResponse with validation results
        """
        logger.info(f"ZIP validation request: {request.zip_code}")
        
        # Validate ZIP code
        result = self.pricing_service.validate_zip_code_detailed(request.zip_code)
        
        logger.info(f"ZIP validation completed: valid={result['valid']}, supported={result['supported']}")
        
        return ZipValidationResponse(**result)
    
    async def get_supported_zip_codes(self) -> list[dict[str, Any]]:
        """
        Get list of all supported ZIP codes.
        
        Returns:
            List of ZIP codes with pricing information
        """
        logger.info("Supported ZIP codes requested")
        
        zip_codes = self.pricing_service.get_supported_zip_codes()
        
        logger.info(f"Returned {len(zip_codes)} supported ZIP codes")
        
        return zip_codes
