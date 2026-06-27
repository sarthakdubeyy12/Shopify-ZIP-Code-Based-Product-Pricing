"""
Validation service for business rule validation.
"""

from app.utils.logger import logger
from app.utils.validators import validate_product_id, validate_zip_code


class ValidationService:
    """
    Service for validating business rules and input data.
    """
    
    @staticmethod
    def validate_pricing_request(zip_code: str, product_id: str) -> tuple[bool, list[str]]:
        """
        Validate pricing request parameters.
        
        Args:
            zip_code: ZIP code to validate
            product_id: Product ID to validate
        
        Returns:
            Tuple of (is_valid, list of error messages)
        """
        errors = []
        
        if not validate_zip_code(zip_code):
            errors.append("Invalid ZIP code format")
            logger.warning(f"ZIP code validation failed: {zip_code}")
        
        if not validate_product_id(product_id):
            errors.append("Invalid product ID")
            logger.warning(f"Product ID validation failed: {product_id}")
        
        is_valid = len(errors) == 0
        
        return is_valid, errors
