"""
ZIP code constants and test data.
"""

from decimal import Decimal

# Test ZIP codes with pricing data
TEST_ZIP_CODES = {
    "75028": {
        "zip_code": "75028",
        "city": "Flower Mound",
        "state": "TX",
        "price": Decimal("1499.00"),
        "display_price": "$1,499",
    },
    "10001": {
        "zip_code": "10001",
        "city": "New York",
        "state": "NY",
        "price": Decimal("1699.00"),
        "display_price": "$1,699",
    },
    "90210": {
        "zip_code": "90210",
        "city": "Beverly Hills",
        "state": "CA",
        "price": Decimal("1799.00"),
        "display_price": "$1,799",
    },
}

# Supported ZIP codes list
SUPPORTED_ZIP_CODES = list(TEST_ZIP_CODES.keys())
