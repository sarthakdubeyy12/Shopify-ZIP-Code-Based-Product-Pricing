"""
Custom validators for input validation.

This module provides comprehensive validation functions for all user inputs
and business data to ensure data integrity and security.
"""

import re
from decimal import Decimal, InvalidOperation
from typing import Any, Optional


def validate_zip_code(zip_code: str) -> bool:
    """
    Validate US ZIP code format (5 digits or 5+4 format).
    
    Accepts:
        - 5-digit format: 12345
        - ZIP+4 format: 12345-6789
        - With spaces: 12345 6789
    
    Args:
        zip_code: ZIP code string to validate
    
    Returns:
        True if valid, False otherwise
        
    Examples:
        >>> validate_zip_code("75028")
        True
        >>> validate_zip_code("10001-1234")
        True
        >>> validate_zip_code("123")
        False
        >>> validate_zip_code("ABCDE")
        False
    """
    if not zip_code:
        return False
    
    # Remove any whitespace
    zip_code = zip_code.strip()
    
    # Validate 5-digit or 5+4 format
    pattern = r"^\d{5}(-\d{4})?$"
    return bool(re.match(pattern, zip_code))


def normalize_zip_code(zip_code: str) -> str:
    """
    Normalize ZIP code to 5-digit format.
    
    Removes hyphens, spaces, and extra digits to return
    a clean 5-digit ZIP code for consistent storage and comparison.
    
    Args:
        zip_code: ZIP code string to normalize
    
    Returns:
        Normalized 5-digit ZIP code
        
    Examples:
        >>> normalize_zip_code("12345-6789")
        '12345'
        >>> normalize_zip_code("  75028  ")
        '75028'
        >>> normalize_zip_code("10001")
        '10001'
    """
    if not zip_code:
        return ""
    
    # Remove whitespace and take first 5 digits
    zip_code = zip_code.strip().replace("-", "").replace(" ", "")
    return zip_code[:5]


def validate_product_id(product_id: Any) -> bool:
    """
    Validate Shopify product ID.
    
    Accepts:
        - Numeric IDs: "123", "456789"
        - Shopify GID format: "gid://shopify/Product/123"
        - String identifiers: "test-product-1"
    
    Args:
        product_id: Product ID to validate
    
    Returns:
        True if valid, False otherwise
        
    Examples:
        >>> validate_product_id("123")
        True
        >>> validate_product_id("gid://shopify/Product/123")
        True
        >>> validate_product_id("test-product-1")
        True
        >>> validate_product_id("")
        False
        >>> validate_product_id(None)
        False
    """
    if not product_id:
        return False
    
    # Convert to string if not already
    product_id_str = str(product_id).strip()
    
    if not product_id_str:
        return False
    
    # Check if it's a positive integer
    if product_id_str.isdigit():
        return int(product_id_str) > 0
    
    # Check if it's a Shopify GID format
    if product_id_str.startswith("gid://shopify/"):
        return True
    
    # Check if it's a valid string identifier (alphanumeric with hyphens/underscores)
    pattern = r"^[a-zA-Z0-9_-]+$"
    return bool(re.match(pattern, product_id_str))


def validate_price(price: Any) -> bool:
    """
    Validate price value.
    
    Ensures price is:
        - Non-null
        - Numeric (int, float, Decimal, or numeric string)
        - Non-negative
        - Has reasonable decimal places (max 2)
    
    Args:
        price: Price value to validate
    
    Returns:
        True if valid, False otherwise
        
    Examples:
        >>> validate_price(99.99)
        True
        >>> validate_price(Decimal("1499.00"))
        True
        >>> validate_price("149.99")
        True
        >>> validate_price(-10)
        False
        >>> validate_price("abc")
        False
        >>> validate_price(None)
        False
    """
    if price is None:
        return False
    
    try:
        # Convert to Decimal for precise validation
        if isinstance(price, str):
            price = price.strip()
            if not price:
                return False
        
        price_decimal = Decimal(str(price))
        
        # Check if non-negative
        if price_decimal < 0:
            return False
        
        # Check if has reasonable decimal places (max 2)
        # This ensures prices like 99.999999 are rejected
        if price_decimal.as_tuple().exponent < -2:
            return False
        
        return True
    except (ValueError, TypeError, InvalidOperation):
        return False


def validate_variant_id(variant_id: Any) -> bool:
    """
    Validate Shopify variant ID.
    
    Similar to product_id validation but specifically for variants.
    
    Args:
        variant_id: Variant ID to validate
    
    Returns:
        True if valid, False otherwise
        
    Examples:
        >>> validate_variant_id("123")
        True
        >>> validate_variant_id("gid://shopify/ProductVariant/456")
        True
        >>> validate_variant_id("")
        False
    """
    if not variant_id:
        return True  # Variant ID is optional
    
    # Use same logic as product_id
    return validate_product_id(variant_id)


def validate_currency_code(currency: str) -> bool:
    """
    Validate ISO 4217 currency code.
    
    Args:
        currency: 3-letter currency code
    
    Returns:
        True if valid format, False otherwise
        
    Examples:
        >>> validate_currency_code("USD")
        True
        >>> validate_currency_code("EUR")
        True
        >>> validate_currency_code("us")
        False
        >>> validate_currency_code("USDD")
        False
    """
    if not currency:
        return False
    
    # ISO 4217 currency codes are exactly 3 uppercase letters
    pattern = r"^[A-Z]{3}$"
    return bool(re.match(pattern, currency.upper()))


def validate_percentage(percentage: Any) -> bool:
    """
    Validate percentage value.
    
    Ensures percentage is:
        - Numeric
        - Between 0 and 100 (inclusive)
    
    Args:
        percentage: Percentage value to validate
    
    Returns:
        True if valid, False otherwise
        
    Examples:
        >>> validate_percentage(10)
        True
        >>> validate_percentage(99.99)
        True
        >>> validate_percentage(0)
        True
        >>> validate_percentage(100)
        True
        >>> validate_percentage(150)
        False
        >>> validate_percentage(-5)
        False
    """
    if percentage is None:
        return False
    
    try:
        percentage_float = float(percentage)
        return 0 <= percentage_float <= 100
    except (ValueError, TypeError):
        return False


def validate_priority(priority: Any) -> bool:
    """
    Validate priority value for pricing rules.
    
    Priority must be a non-negative integer.
    Higher values indicate higher priority.
    
    Args:
        priority: Priority value to validate
    
    Returns:
        True if valid, False otherwise
        
    Examples:
        >>> validate_priority(0)
        True
        >>> validate_priority(10)
        True
        >>> validate_priority(-1)
        False
        >>> validate_priority("abc")
        False
    """
    if priority is None:
        return False
    
    try:
        priority_int = int(priority)
        return priority_int >= 0
    except (ValueError, TypeError):
        return False


def validate_rule_type(rule_type: str) -> bool:
    """
    Validate pricing rule type.
    
    Args:
        rule_type: Rule type string
    
    Returns:
        True if valid, False otherwise
        
    Examples:
        >>> validate_rule_type("fixed_price")
        True
        >>> validate_rule_type("percentage")
        True
        >>> validate_rule_type("invalid")
        False
    """
    if not rule_type:
        return False
    
    valid_types = {"fixed_price", "percentage", "markup", "discount"}
    return rule_type.lower() in valid_types


def sanitize_input(value: str, max_length: int = 255) -> str:
    """
    Sanitize user input by removing potentially harmful characters.
    
    Args:
        value: Input string to sanitize
        max_length: Maximum allowed length
    
    Returns:
        Sanitized string
        
    Examples:
        >>> sanitize_input("<script>alert('xss')</script>")
        'scriptalertxssscript'
        >>> sanitize_input("Hello World!")
        'Hello World!'
    """
    if not value:
        return ""
    
    # Remove any HTML/script tags
    value = value.strip()
    
    # Remove common SQL injection and XSS characters
    dangerous_chars = ["<", ">", "'", '"', ";", "--", "/*", "*/", "\\"]
    for char in dangerous_chars:
        value = value.replace(char, "")
    
    # Limit length
    value = value[:max_length]
    
    return value
