"""
Integration tests for pricing API endpoints.
"""

from fastapi.testclient import TestClient


class TestPricingAPI:
    """Test suite for pricing API endpoints."""
    
    def test_calculate_price_success(self, client: TestClient):
        """Test successful price calculation."""
        payload = {"zip_code": "75028", "product_id": "1"}
        
        response = client.post("/api/v1/pricing/calculate", json=payload)
        
        assert response.status_code == 200
        data = response.json()
        assert data["zip_code"] == "75028"
        assert data["price"] == 1499.00
        assert data["currency"] == "USD"
    
    def test_calculate_price_invalid_zip(self, client: TestClient):
        """Test price calculation with unsupported ZIP code."""
        payload = {"zip_code": "99999", "product_id": "1"}
        
        response = client.post("/api/v1/pricing/calculate", json=payload)
        
        assert response.status_code == 404
    
    def test_calculate_price_invalid_format(self, client: TestClient):
        """Test price calculation with invalid ZIP code format."""
        payload = {"zip_code": "abc", "product_id": "1"}
        
        response = client.post("/api/v1/pricing/calculate", json=payload)
        
        assert response.status_code == 422  # Validation error
    
    def test_get_supported_zip_codes(self, client: TestClient):
        """Test retrieving supported ZIP codes."""
        response = client.get("/api/v1/pricing/zip-codes")
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 3


class TestHealthAPI:
    """Test suite for health check endpoints."""
    
    def test_health_check(self, client: TestClient):
        """Test health check endpoint."""
        response = client.get("/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
    
    def test_api_health_check(self, client: TestClient):
        """Test API v1 health check endpoint."""
        response = client.get("/api/v1/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"


class TestRootAPI:
    """Test suite for root endpoint."""
    
    def test_root_endpoint(self, client: TestClient):
        """Test root endpoint."""
        response = client.get("/")
        
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
