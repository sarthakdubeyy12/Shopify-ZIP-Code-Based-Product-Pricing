"""
Pricing calculation routes.

This module provides RESTful API endpoints for product pricing calculations
based on ZIP codes. All endpoints include comprehensive validation, error
handling, and logging.
"""

from typing import Any

from fastapi import APIRouter, HTTPException, Path, status

from app.api.v1.controllers.pricing_controller import PricingController
from app.core.exceptions.pricing_exceptions import (
    InvalidZipCodeException,
    PricingRuleNotFoundException,
    ProductNotFoundException,
)
from app.schemas.pricing import (
    ErrorResponse,
    PricingRequest,
    PricingResponse,
    ProductDetailsResponse,
    ZipValidationRequest,
    ZipValidationResponse,
)
from app.utils.logger import logger

router = APIRouter()
controller = PricingController()


@router.post(
    "/calculate",
    response_model=PricingResponse,
    status_code=status.HTTP_200_OK,
    summary="Calculate price for ZIP code",
    description="""
    Calculate location-specific product pricing based on ZIP code.
    
    This endpoint returns the calculated price for a product in a specific
    ZIP code, including location information and formatted display price.
    
    **Status Codes:**
    - 200: Success - Price calculated successfully
    - 400: Bad Request - Invalid input (ZIP code or product ID)
    - 404: Not Found - Product or pricing rule not found
    - 500: Internal Server Error - Unexpected error
    
    **Example Request:**
    ```json
    {
        "product_id": "test-product-1",
        "zip_code": "75028",
        "variant_id": "optional-variant-id"
    }
    ```
    
    **Example Response:**
    ```json
    {
        "zip_code": "75028",
        "product_id": "test-product-1",
        "base_price": 1499.00,
        "applicable_price": 1499.00,
        "price": 1499.00,
        "display_price": "$1,499.00",
        "currency": "USD",
        "location": {
            "zip_code": "75028",
            "city": "Flower Mound",
            "state": "TX"
        },
        "timestamp": "2024-01-15T12:00:00Z"
    }
    ```
    """,
    responses={
        200: {
            "description": "Successfully calculated price",
            "model": PricingResponse,
        },
        400: {
            "description": "Invalid input",
            "model": ErrorResponse,
        },
        404: {
            "description": "Product or pricing rule not found",
            "model": ErrorResponse,
        },
        500: {
            "description": "Internal server error",
            "model": ErrorResponse,
        },
    },
)
async def calculate_price(request: PricingRequest) -> PricingResponse:
    """
    Calculate product price based on destination ZIP code.
    
    Args:
        request: Pricing request with ZIP code and product information
    
    Returns:
        PricingResponse with calculated price and location details
    
    Raises:
        HTTPException: If ZIP code is invalid or pricing rule not found
    
    Example:
        >>> # POST /api/v1/pricing/calculate
        >>> {
        ...     "product_id": "test-product-1",
        ...     "zip_code": "75028"
        ... }
        >>> # Response: {"price": 1499.00, "display_price": "$1,499.00", ...}
    """
    try:
        return await controller.calculate_price(request)
    except InvalidZipCodeException as e:
        logger.warning(f"Invalid ZIP code: {e.zip_code}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "error": "InvalidZipCode",
                "message": str(e),
                "details": {"zip_code": e.zip_code},
            },
        )
    except ProductNotFoundException as e:
        logger.warning(f"Product not found: {e.product_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "ProductNotFound",
                "message": str(e),
                "details": {"product_id": e.product_id},
            },
        )
    except PricingRuleNotFoundException as e:
        logger.warning(f"Pricing rule not found for ZIP: {e.zip_code}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "PricingRuleNotFound",
                "message": str(e),
                "details": {"zip_code": e.zip_code},
            },
        )
    except Exception as e:
        logger.error(f"Unexpected error calculating price: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "error": "InternalServerError",
                "message": "An unexpected error occurred while calculating price",
            },
        )


@router.get(
    "/products/{product_id}",
    response_model=ProductDetailsResponse,
    status_code=status.HTTP_200_OK,
    summary="Get product pricing details",
    description="""
    Get comprehensive product details with pricing for all available ZIP codes.
    
    This endpoint returns product information along with pricing for every
    supported ZIP code, allowing clients to display all available options.
    
    **Status Codes:**
    - 200: Success - Product details retrieved
    - 404: Not Found - Product doesn't exist
    - 500: Internal Server Error - Unexpected error
    
    **Example Response:**
    ```json
    {
        "product_id": "test-product-1",
        "product_name": "Test Product",
        "base_price": 1499.00,
        "currency": "USD",
        "available_locations": [
            {
                "zip_code": "75028",
                "price": 1499.00,
                "display_price": "$1,499.00",
                "city": "Flower Mound",
                "state": "TX"
            }
        ],
        "total_locations": 3,
        "timestamp": "2024-01-15T12:00:00Z"
    }
    ```
    """,
    responses={
        200: {
            "description": "Successfully retrieved product details",
            "model": ProductDetailsResponse,
        },
        404: {
            "description": "Product not found",
            "model": ErrorResponse,
        },
    },
)
async def get_product_details(
    product_id: str = Path(
        ...,
        description="Product identifier (Shopify product ID or custom ID)",
        examples=["test-product-1", "gid://shopify/Product/123"],
    )
) -> ProductDetailsResponse:
    """
    Get product details with all available ZIP code pricing.
    
    Args:
        product_id: Product identifier from URL path
    
    Returns:
        ProductDetailsResponse with pricing for all locations
    
    Raises:
        HTTPException: If product is not found
    
    Example:
        >>> # GET /api/v1/pricing/products/test-product-1
        >>> # Response: {"product_id": "test-product-1", "available_locations": [...]}
    """
    try:
        return await controller.get_product_details(product_id)
    except ProductNotFoundException as e:
        logger.warning(f"Product not found: {product_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "ProductNotFound",
                "message": str(e),
                "details": {"product_id": product_id},
            },
        )
    except Exception as e:
        logger.error(f"Unexpected error getting product details: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "error": "InternalServerError",
                "message": "An unexpected error occurred while retrieving product details",
            },
        )


@router.post(
    "/validate-zip",
    response_model=ZipValidationResponse,
    status_code=status.HTTP_200_OK,
    summary="Validate ZIP code",
    description="""
    Validate a ZIP code and check if pricing is available.
    
    This endpoint validates the ZIP code format and checks whether
    location-specific pricing is available for the given ZIP code.
    
    **Status Codes:**
    - 200: Success - Validation completed (check 'valid' and 'supported' fields)
    
    **Example Request:**
    ```json
    {
        "zip_code": "75028"
    }
    ```
    
    **Example Response (Valid & Supported):**
    ```json
    {
        "valid": true,
        "zip_code": "75028",
        "message": "Valid ZIP code with pricing available",
        "supported": true,
        "location": {
            "zip_code": "75028",
            "city": "Flower Mound",
            "state": "TX"
        }
    }
    ```
    
    **Example Response (Valid but Not Supported):**
    ```json
    {
        "valid": true,
        "zip_code": "12345",
        "message": "Valid ZIP code format, but no pricing available",
        "supported": false
    }
    ```
    
    **Example Response (Invalid):**
    ```json
    {
        "valid": false,
        "zip_code": "123",
        "message": "Invalid ZIP code format",
        "supported": false
    }
    ```
    """,
    responses={
        200: {
            "description": "Validation completed",
            "model": ZipValidationResponse,
        },
    },
)
async def validate_zip_code(request: ZipValidationRequest) -> ZipValidationResponse:
    """
    Validate ZIP code and check if pricing is available.
    
    Args:
        request: ZIP validation request with ZIP code
    
    Returns:
        ZipValidationResponse with validation results
    
    Example:
        >>> # POST /api/v1/pricing/validate-zip
        >>> {"zip_code": "75028"}
        >>> # Response: {"valid": true, "supported": true, ...}
    """
    try:
        return await controller.validate_zip_code(request)
    except Exception as e:
        logger.error(f"Unexpected error validating ZIP code: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "error": "InternalServerError",
                "message": "An unexpected error occurred while validating ZIP code",
            },
        )


@router.get(
    "/zip-codes",
    response_model=list[dict[str, Any]],
    status_code=status.HTTP_200_OK,
    summary="Get supported ZIP codes",
    description="""
    Retrieve list of all supported ZIP codes with pricing information.
    
    This endpoint returns all ZIP codes for which location-specific
    pricing is currently available, including city, state, and price.
    
    **Status Codes:**
    - 200: Success - ZIP codes retrieved
    
    **Example Response:**
    ```json
    [
        {
            "zip_code": "75028",
            "city": "Flower Mound",
            "state": "TX",
            "price": 1499.00,
            "display_price": "$1,499.00"
        },
        {
            "zip_code": "10001",
            "city": "New York",
            "state": "NY",
            "price": 1699.00,
            "display_price": "$1,699.00"
        }
    ]
    ```
    """,
    responses={
        200: {
            "description": "Successfully retrieved ZIP codes",
        },
    },
)
async def get_supported_zip_codes() -> list[dict[str, Any]]:
    """
    Get list of all supported ZIP codes with pricing information.
    
    Returns:
        List of dictionaries containing ZIP code details
    
    Example:
        >>> # GET /api/v1/pricing/zip-codes
        >>> # Response: [{"zip_code": "75028", "city": "Flower Mound", ...}]
    """
    try:
        return await controller.get_supported_zip_codes()
    except Exception as e:
        logger.error(f"Unexpected error getting ZIP codes: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "error": "InternalServerError",
                "message": "An unexpected error occurred while retrieving ZIP codes",
            },
        )
