"""
Application configuration management using Pydantic Settings.
"""

from typing import List
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings with environment variable support.
    
    All settings can be overridden via environment variables.
    """
    
    # Application Environment
    ENVIRONMENT: str = Field(default="development", description="Application environment")
    DEBUG: bool = Field(default=True, description="Debug mode")
    
    # API Configuration
    API_V1_PREFIX: str = Field(default="/api/v1", description="API v1 route prefix")
    API_TITLE: str = Field(default="Shopify Pricing Engine API", description="API title")
    API_VERSION: str = Field(default="1.0.0", description="API version")
    
    # Server Configuration
    HOST: str = Field(default="0.0.0.0", description="Server host")
    PORT: int = Field(default=8000, description="Server port")
    WORKERS: int = Field(default=4, description="Number of worker processes")
    
    # CORS Configuration
    CORS_ORIGINS: str = Field(
        default="http://localhost:3000,http://localhost:3001,https://*.myshopify.com",
        description="Allowed CORS origins (comma-separated)",
    )
    CORS_CREDENTIALS: bool = Field(default=True, description="Allow credentials")
    CORS_METHODS: str = Field(default="*", description="Allowed HTTP methods")
    CORS_HEADERS: str = Field(default="*", description="Allowed HTTP headers")
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Convert CORS_ORIGINS string to list."""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]
    
    @property
    def cors_methods_list(self) -> List[str]:
        """Convert CORS_METHODS string to list."""
        if self.CORS_METHODS == "*":
            return ["*"]
        return [method.strip() for method in self.CORS_METHODS.split(",")]
    
    @property
    def cors_headers_list(self) -> List[str]:
        """Convert CORS_HEADERS string to list."""
        if self.CORS_HEADERS == "*":
            return ["*"]
        return [header.strip() for header in self.CORS_HEADERS.split(",")]
    
    # Logging Configuration
    LOG_LEVEL: str = Field(default="INFO", description="Logging level")
    LOG_FORMAT: str = Field(default="json", description="Log format (json or text)")
    LOG_FILE: str = Field(default="logs/app.log", description="Log file path")
    
    # Shopify Configuration (Optional - for future integration)
    SHOPIFY_API_KEY: str = Field(default="", description="Shopify API key")
    SHOPIFY_API_SECRET: str = Field(default="", description="Shopify API secret")
    SHOPIFY_STORE_DOMAIN: str = Field(default="", description="Shopify store domain")
    SHOPIFY_API_VERSION: str = Field(default="2024-01", description="Shopify API version")
    
    # Database Configuration (Future use)
    DATABASE_URL: str = Field(
        default="sqlite:///./shopify_pricing.db",
        description="Database connection URL",
    )
    DATABASE_ECHO: bool = Field(default=False, description="Echo SQL queries")
    
    # Redis Configuration (Future use for caching)
    REDIS_URL: str = Field(default="redis://localhost:6379/0", description="Redis URL")
    REDIS_TTL: int = Field(default=3600, description="Redis cache TTL in seconds")
    
    # Rate Limiting
    RATE_LIMIT_ENABLED: bool = Field(default=True, description="Enable rate limiting")
    RATE_LIMIT_PER_MINUTE: int = Field(default=60, description="Max requests per minute")
    
    # Security
    SECRET_KEY: str = Field(
        default="your-secret-key-change-in-production",
        description="Secret key for JWT",
    )
    ALGORITHM: str = Field(default="HS256", description="JWT algorithm")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(
        default=30,
        description="Access token expiration",
    )
    
    # Feature Flags
    ENABLE_METRICS: bool = Field(default=True, description="Enable metrics collection")
    ENABLE_PROFILING: bool = Field(default=False, description="Enable profiling")
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )


# Create global settings instance
settings = Settings()
