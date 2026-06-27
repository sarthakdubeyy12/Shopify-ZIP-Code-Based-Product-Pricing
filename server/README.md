# Shopify Pricing Engine - Backend API

Production-grade FastAPI backend service for ZIP code-based product pricing.

## 🏗️ Architecture

This backend follows **Clean Architecture** principles:

```
Routes (HTTP) → Controllers (Validation) → Services (Business Logic) → Repositories (Data) → Models
```

### Layers:

1. **Routes Layer** (`app/api/v1/routes/`): HTTP request routing and endpoint definitions
2. **Controller Layer** (`app/api/v1/controllers/`): Request/response validation using Pydantic
3. **Service Layer** (`app/services/`): All business logic and pricing calculations
4. **Repository Layer** (`app/repositories/`): Data access abstraction (ready for database)
5. **Model Layer** (`app/models/`): Data structures and domain models

## 📁 Folder Structure

```
server/
├── app/
│   ├── __init__.py
│   ├── main.py                    # Application entry point
│   ├── config.py                  # Configuration management
│   │
│   ├── api/                       # API layer
│   │   ├── __init__.py
│   │   └── v1/                    # API version 1
│   │       ├── __init__.py
│   │       ├── router.py          # Main API router
│   │       ├── controllers/       # Request/Response handling
│   │       │   ├── __init__.py
│   │       │   ├── pricing_controller.py
│   │       │   └── health_controller.py
│   │       └── routes/            # Route definitions
│   │           ├── __init__.py
│   │           ├── pricing.py
│   │           └── health.py
│   │
│   ├── core/                      # Core functionality
│   │   ├── __init__.py
│   │   ├── middleware/            # Custom middleware
│   │   │   ├── __init__.py
│   │   │   ├── cors.py
│   │   │   ├── error_handler.py
│   │   │   ├── logging_middleware.py
│   │   │   └── rate_limiter.py
│   │   ├── security/              # Security utilities
│   │   │   ├── __init__.py
│   │   │   └── auth.py
│   │   └── exceptions/            # Custom exceptions
│   │       ├── __init__.py
│   │       ├── base.py
│   │       └── pricing_exceptions.py
│   │
│   ├── services/                  # Business logic layer
│   │   ├── __init__.py
│   │   ├── pricing_service.py     # Core pricing logic
│   │   ├── validation_service.py  # Input validation
│   │   └── shopify_service.py     # Shopify API integration
│   │
│   ├── repositories/              # Data access layer
│   │   ├── __init__.py
│   │   ├── base_repository.py     # Abstract base repository
│   │   ├── pricing_repository.py  # Pricing data access
│   │   └── product_repository.py  # Product data access
│   │
│   ├── models/                    # Data models
│   │   ├── __init__.py
│   │   ├── domain/                # Domain models
│   │   │   ├── __init__.py
│   │   │   ├── product.py
│   │   │   ├── pricing_rule.py
│   │   │   └── location.py
│   │   └── database/              # Database models (future)
│   │       ├── __init__.py
│   │       └── models.py
│   │
│   ├── schemas/                   # Pydantic schemas
│   │   ├── __init__.py
│   │   ├── pricing.py             # Pricing request/response
│   │   ├── product.py             # Product schemas
│   │   ├── health.py              # Health check schemas
│   │   └── common.py              # Common/shared schemas
│   │
│   ├── utils/                     # Utility functions
│   │   ├── __init__.py
│   │   ├── logger.py              # Logging configuration
│   │   ├── validators.py          # Custom validators
│   │   ├── formatters.py          # Data formatters
│   │   └── helpers.py             # Helper functions
│   │
│   └── constants/                 # Constants and enums
│       ├── __init__.py
│       ├── pricing_constants.py
│       ├── zip_codes.py
│       └── error_messages.py
│
├── tests/                         # Test suite
│   ├── __init__.py
│   ├── conftest.py                # Pytest configuration
│   ├── unit/                      # Unit tests
│   │   ├── __init__.py
│   │   ├── test_pricing_service.py
│   │   ├── test_validation_service.py
│   │   └── test_validators.py
│   ├── integration/               # Integration tests
│   │   ├── __init__.py
│   │   └── test_pricing_api.py
│   └── fixtures/                  # Test fixtures
│       ├── __init__.py
│       └── pricing_fixtures.py
│
├── logs/                          # Application logs
│   └── .gitkeep
│
├── scripts/                       # Utility scripts
│   ├── setup.sh                   # Setup script
│   ├── test.sh                    # Test runner
│   └── deploy.sh                  # Deployment script
│
├── docs/                          # Backend-specific docs
│   ├── API.md
│   └── DEVELOPMENT.md
│
├── Dockerfile                     # Docker configuration
├── requirements.txt               # Production dependencies
├── requirements-dev.txt           # Development dependencies
├── .env.example                   # Environment template
├── pytest.ini                     # Pytest configuration
├── .flake8                        # Flake8 configuration
├── pyproject.toml                 # Black/isort configuration
└── README.md                      # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- pip or poetry

### Installation

1. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # For development
```

3. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. **Run the application**
```bash
uvicorn app.main:app --reload --port 8000
```

### Using Docker

```bash
docker build -t shopify-pricing-backend .
docker run -p 8000:8000 --env-file .env shopify-pricing-backend
```

## 📊 API Endpoints

### Health Check
- `GET /health` - Service health status
- `GET /api/v1/health` - Detailed health check

### Pricing
- `POST /api/v1/pricing/calculate` - Calculate price for ZIP code
- `GET /api/v1/pricing/zip-codes` - List supported ZIP codes

### Documentation
- `GET /docs` - Swagger UI (Interactive API docs)
- `GET /redoc` - ReDoc (Alternative API docs)
- `GET /openapi.json` - OpenAPI schema

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app tests/

# Run specific test file
pytest tests/unit/test_pricing_service.py

# Run with verbose output
pytest -v

# Generate HTML coverage report
pytest --cov=app --cov-report=html tests/
```

## 📝 Code Quality

```bash
# Format code
black app tests

# Sort imports
isort app tests

# Lint code
flake8 app tests

# Type checking
mypy app

# Run all checks
black app tests && isort app tests && flake8 app tests && mypy app
```

## 📚 Key Design Patterns

### 1. Dependency Injection
Services and repositories use dependency injection for testability.

### 2. Repository Pattern
Data access is abstracted through repositories, making it easy to swap implementations.

### 3. Service Layer Pattern
All business logic is contained in service classes.

### 4. DTO Pattern
Pydantic schemas act as Data Transfer Objects for type-safe API communication.

### 5. Factory Pattern
Used for creating complex objects and configurations.

## 🔧 Configuration

Configuration is managed through environment variables and `config.py`:

- **Development**: Uses `.env` file
- **Production**: Uses environment variables from hosting platform
- **Testing**: Uses test-specific configuration

## 📈 Performance Considerations

- **Async/Await**: All I/O operations are async
- **Connection Pooling**: Ready for database connection pooling
- **Caching**: Structure supports Redis caching integration
- **Rate Limiting**: Built-in rate limiting middleware

## 🔒 Security Features

- **Input Validation**: Pydantic schemas validate all inputs
- **CORS Configuration**: Properly configured CORS for Shopify
- **Error Handling**: No sensitive information in error responses
- **Logging**: Structured logging without sensitive data

## 📦 Future Enhancements

- [ ] PostgreSQL database integration
- [ ] Redis caching layer
- [ ] GraphQL API support
- [ ] Webhooks for real-time updates
- [ ] Advanced pricing rules engine
- [ ] Multi-currency support
- [ ] A/B testing framework

## 🤝 Development Guidelines

1. **Always write tests** for new features
2. **Follow type hints** for all functions
3. **Use async/await** for I/O operations
4. **Document complex logic** with docstrings
5. **Keep functions small** and focused
6. **Follow SOLID principles**

## 📄 License

MIT License
