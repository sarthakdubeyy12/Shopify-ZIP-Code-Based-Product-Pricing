"""
Pricing-related constants.
"""

from decimal import Decimal


class PricingConstants:
    """Constants for pricing calculations."""
    
    # Default prices
    DEFAULT_BASE_PRICE = Decimal("1499.00")
    
    # Price ranges
    MIN_PRICE = Decimal("0.00")
    MAX_PRICE = Decimal("999999.99")
    
    # Currency
    DEFAULT_CURRENCY = "USD"
    CURRENCY_SYMBOL = "$"
    
    # Decimal precision
    PRICE_DECIMAL_PLACES = 2
    
    # Tax rates (for future use)
    DEFAULT_TAX_RATE = Decimal("0.0")
