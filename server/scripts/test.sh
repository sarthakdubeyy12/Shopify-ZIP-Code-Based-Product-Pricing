#!/bin/bash
# Test runner script

echo "🧪 Running tests..."

# Run pytest with coverage
pytest --cov=app --cov-report=term-missing --cov-report=html tests/

echo ""
echo "✅ Tests complete!"
echo "📊 Coverage report available at: htmlcov/index.html"
