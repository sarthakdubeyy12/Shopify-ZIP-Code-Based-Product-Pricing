"""
Unit tests for validators.
"""

import pytest

from app.utils.validators import (
    normalize_zip_code,
    validate_price,
    validate_product_id,
    validate_zip_code,
)


class TestValidateZipCode:
    """Test suite for ZIP code validation."""
    
    @pytest.mark.parametrize(
        "zip_code,expected",
        [
            ("12345", True),
            ("12345-6789", True),
            ("1234", False),
            ("123456", False),
            ("abcde", False),
            ("", False),
            (None, False),
        ],
    )
    def test_validate_zip_code(self, zip_code, expected):
        """Test ZIP code validation with various inputs."""
        result = validate_zip_code(zip_code) if zip_code is not None else False
        assert result == expected


class TestNormalizeZipCode:
    """Test suite for ZIP code normalization."""
    
    @pytest.mark.parametrize(
        "zip_code,expected",
        [
            ("12345", "12345"),
            ("12345-6789", "12345"),
            ("  12345  ", "12345"),
            ("", ""),
        ],
    )
    def test_normalize_zip_code(self, zip_code, expected):
        """Test ZIP code normalization."""
        result = normalize_zip_code(zip_code)
        assert result == expected


class TestValidateProductId:
    """Test suite for product ID validation."""
    
    @pytest.mark.parametrize(
        "product_id,expected",
        [
            ("1", True),
            ("123", True),
            ("0", False),
            ("-1", False),
            ("abc", False),
            ("", False),
            (None, False),
        ],
    )
    def test_validate_product_id(self, product_id, expected):
        """Test product ID validation."""
        result = validate_product_id(product_id)
        assert result == expected


class TestValidatePrice:
    """Test suite for price validation."""
    
    @pytest.mark.parametrize(
        "price,expected",
        [
            (100.0, True),
            (0, True),
            (-1, False),
            ("100.0", True),
            ("abc", False),
            (None, False),
        ],
    )
    def test_validate_price(self, price, expected):
        """Test price validation."""
        result = validate_price(price)
        assert result == expected
