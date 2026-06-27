"""
Pricing-related exception classes.
"""

from fastapi import status

from app.core.exceptions.base import AppException


class InvalidZipCodeException(AppException):
    """Exception raised when ZIP code is invalid."""
    
    def __init__(self, zip_code: str):
        super().__init__(
            message=f"Invalid ZIP code format: {zip_code}",
            status_code=status.HTTP_400_BAD_REQUEST,
            error_code="INVALID_ZIP_CODE",
        )


class PricingRuleNotFoundException(AppException):
    """Exception raised when no pricing rule is found for a ZIP code."""
    
    def __init__(self, zip_code: str):
        super().__init__(
            message=f"No pricing rule found for ZIP code: {zip_code}",
            status_code=status.HTTP_404_NOT_FOUND,
            error_code="PRICING_RULE_NOT_FOUND",
        )


class ProductNotFoundException(AppException):
    """Exception raised when product is not found."""
    
    def __init__(self, product_id: str):
        super().__init__(
            message=f"Product not found: {product_id}",
            status_code=status.HTTP_404_NOT_FOUND,
            error_code="PRODUCT_NOT_FOUND",
        )
