"""
Unit tests for validation service.
"""

from app.services.validation_service import ValidationService


class TestValidationService:
    """Test suite for ValidationService."""
    
    def test_validate_pricing_request_valid(self):
        """Test validation with valid inputs."""
        is_valid, errors = ValidationService.validate_pricing_request("12345", "1")
        
        assert is_valid is True
        assert len(errors) == 0
    
    def test_validate_pricing_request_invalid_zip(self):
        """Test validation with invalid ZIP code."""
        is_valid, errors = ValidationService.validate_pricing_request("123", "1")
        
        assert is_valid is False
        assert "Invalid ZIP code format" in errors
    
    def test_validate_pricing_request_invalid_product(self):
        """Test validation with invalid product ID."""
        is_valid, errors = ValidationService.validate_pricing_request("12345", "0")
        
        assert is_valid is False
        assert "Invalid product ID" in errors
    
    def test_validate_pricing_request_both_invalid(self):
        """Test validation with both inputs invalid."""
        is_valid, errors = ValidationService.validate_pricing_request("123", "0")
        
        assert is_valid is False
        assert len(errors) == 2
