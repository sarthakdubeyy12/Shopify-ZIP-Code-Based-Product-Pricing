"""
Error message constants.
"""


class ErrorMessages:
    """Standardized error messages."""
    
    # Validation errors
    INVALID_ZIP_CODE = "Invalid ZIP code format. Please provide a 5-digit US ZIP code."
    INVALID_PRODUCT_ID = "Invalid product ID. Please provide a valid product identifier."
    INVALID_PRICE = "Invalid price value. Price must be a positive number."
    
    # Not found errors
    ZIP_CODE_NOT_FOUND = "No pricing information available for this ZIP code."
    PRODUCT_NOT_FOUND = "The requested product was not found."
    PRICING_RULE_NOT_FOUND = "No pricing rule found for the specified criteria."
    
    # Server errors
    INTERNAL_ERROR = "An internal server error occurred. Please try again later."
    SERVICE_UNAVAILABLE = "The service is temporarily unavailable. Please try again later."
    
    # Request errors
    MISSING_REQUIRED_FIELD = "Missing required field: {field}"
    INVALID_REQUEST_FORMAT = "Invalid request format. Please check your request data."
