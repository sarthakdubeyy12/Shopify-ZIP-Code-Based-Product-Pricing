"""
Pytest configuration and shared fixtures.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client() -> TestClient:
    """
    Create a test client for the FastAPI application.
    
    Returns:
        TestClient instance for testing
    """
    return TestClient(app)


@pytest.fixture
def sample_zip_codes() -> list[str]:
    """
    Sample ZIP codes for testing.
    
    Returns:
        List of valid test ZIP codes
    """
    return ["75028", "10001", "90210"]


@pytest.fixture
def invalid_zip_codes() -> list[str]:
    """
    Invalid ZIP codes for testing.
    
    Returns:
        List of invalid ZIP codes
    """
    return ["1234", "123456", "abcde", ""]
