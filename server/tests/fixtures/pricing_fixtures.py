"""
Pricing-related test fixtures.
"""

import pytest
from decimal import Decimal

from app.schemas.pricing import PricingRequest, PricingResponse, ZipCodeInfo


@pytest.fixture
def sample_pricing_request():
    """Sample pricing request fixture."""
    return PricingRequest(
        zip_code="75028",
        product_id="1",
    )


@pytest.fixture
def sample_pricing_response():
    """Sample pricing response fixture."""
    return PricingResponse(
        zip_code="75028",
        product_id="1",
        price=Decimal("1499.00"),
        display_price="$1,499.00",
        currency="USD",
        location=ZipCodeInfo(
            zip_code="75028",
            city="Flower Mound",
            state="TX",
        ),
    )


@pytest.fixture
def multiple_zip_codes():
    """Multiple ZIP codes for testing."""
    return [
        {"zip_code": "75028", "expected_price": Decimal("1499.00")},
        {"zip_code": "10001", "expected_price": Decimal("1699.00")},
        {"zip_code": "90210", "expected_price": Decimal("1799.00")},
    ]
