"""
Data formatting utilities.
"""

from decimal import Decimal
from typing import Union


def format_price(price: Union[int, float, Decimal]) -> str:
    """
    Format price as USD currency string.
    
    Args:
        price: Price value
    
    Returns:
        Formatted price string (e.g., "$1,499.00")
    """
    return f"${price:,.2f}"


def format_zip_code(zip_code: str) -> str:
    """
    Format ZIP code for display.
    
    Args:
        zip_code: ZIP code string
    
    Returns:
        Formatted ZIP code
    """
    if not zip_code:
        return ""
    
    # Remove any existing formatting
    clean_zip = zip_code.replace("-", "").strip()
    
    # Format as 5-digit or 5+4
    if len(clean_zip) == 9:
        return f"{clean_zip[:5]}-{clean_zip[5:]}"
    return clean_zip[:5]


def sanitize_input(value: str) -> str:
    """
    Sanitize user input by removing potentially harmful characters.
    
    Args:
        value: Input string
    
    Returns:
        Sanitized string
    """
    if not value:
        return ""
    
    # Remove any HTML/script tags
    value = value.strip()
    
    # Remove common SQL injection characters (basic protection)
    dangerous_chars = ["<", ">", "'", '"', ";", "--", "/*", "*/"]
    for char in dangerous_chars:
        value = value.replace(char, "")
    
    return value
