"""
Unit tests for pricing service.
"""

import pytest

from app.core.exceptions.pricing_exceptions import (
    InvalidZipCodeException,
    PricingRuleNotFoundException,
)
from app.schemas.pricing import PricingRequest
from app.services.pricing_service import PricingService


@pytest.fixture
def pricing_service():
    """Create pricing service instance."""
    return PricingService()


class TestPricingService:
    """Test suite for PricingService."""
    
    def test_calculate_price_valid_zip(self, pricing_service):
        """Test price calculation with valid ZIP code."""
        request = PricingRequest(zip_code="75028", product_id="1")
        
        response = pricing_service.calculate_price(request)
        
        assert response.zip_code == "75028"
        assert response.price == 1499.00
        assert response.currency == "USD"
        assert response.display_price == "$1,499.00"
    
    def test_calculate_price_invalid_zip(self, pricing_service):
        """Test price calculation with invalid ZIP code."""
        request = PricingRequest(zip_code="99999", product_id="1")
        
        with pytest.raises(PricingRuleNotFoundException):
            pricing_service.calculate_price(request)
    
    def test_get_supported_zip_codes(self, pricing_service):
        """Test retrieving supported ZIP codes."""
        zip_codes = pricing_service.get_supported_zip_codes()
        
        assert len(zip_codes) == 3
        assert any(z["zip_code"] == "75028" for z in zip_codes)
        assert any(z["zip_code"] == "10001" for z in zip_codes)
        assert any(z["zip_code"] == "90210" for z in zip_codes)
