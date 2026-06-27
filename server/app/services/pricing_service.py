"""
Pricing service containing all business logic for pricing calculations.

This service encapsulates the core pricing engine logic, including:
- ZIP code-based pricing lookup
- Rule-based price calculations
- Price validation and normalization
- Support for multiple rule types (fixed, percentage, markup, discount)
"""

from decimal import Decimal
from typing import List, Optional

from app.constants.zip_codes import TEST_ZIP_CODES
from app.core.exceptions.pricing_exceptions import (
    InvalidZipCodeException,
    PricingRuleNotFoundException,
    ProductNotFoundException,
)
from app.models.domain.pricing_rule import PricingRule, RuleType
from app.models.domain.product import Product
from app.repositories.pricing_repository import PricingRepository
from app.schemas.pricing import PricingRequest, PricingResponse, ZipCodeInfo
from app.utils.formatters import format_price
from app.utils.logger import logger
from app.utils.validators import normalize_zip_code, validate_zip_code, validate_product_id


class PricingService:
    """
    Service class handling all pricing-related business logic.
    
    This service acts as the central pricing engine, coordinating between
    repositories, applying business rules, and returning calculated prices.
    
    Architecture:
        - Uses dependency injection for repositories
        - Supports hardcoded data (current) and database (future)
        - Implements rule-based pricing with priorities
        - Validates all inputs before processing
    
    Attributes:
        pricing_repository: Repository for accessing pricing data
        
    Example:
        >>> service = PricingService()
        >>> request = PricingRequest(zip_code="75028", product_id="test-product-1")
        >>> response = service.calculate_price(request)
        >>> print(response.price)
        1499.00
    """
    
    # Hardcoded pricing data for MVP (will be replaced with database)
    HARDCODED_PRICES = {
        "test-product-1": {
            "75028": Decimal("1499.00"),  # Flower Mound, TX
            "10001": Decimal("1699.00"),  # New York, NY
            "90210": Decimal("1799.00"),  # Beverly Hills, CA
        }
    }
    
    DEFAULT_PRICE = Decimal("1999.00")  # Default price for unlisted ZIP codes
    
    def __init__(self, pricing_repository: Optional[PricingRepository] = None):
        """
        Initialize pricing service with repository.
        
        Args:
            pricing_repository: Repository for pricing data access.
                              If None, creates a new instance.
        """
        self.pricing_repository = pricing_repository or PricingRepository()
    
    def get_price_for_zipcode(self, product_id: str, zip_code: str) -> float:
        """
        Get price for a product in a specific ZIP code.
        
        This is the primary method for retrieving location-based pricing.
        It handles validation, rule lookup, and price calculation.
        
        Args:
            product_id: Shopify product identifier
            zip_code: 5-digit US ZIP code
        
        Returns:
            Calculated price as float
        
        Raises:
            InvalidZipCodeException: If ZIP code format is invalid
            ProductNotFoundException: If product doesn't exist
        
        Examples:
            >>> service = PricingService()
            >>> price = service.get_price_for_zipcode("test-product-1", "75028")
            >>> print(price)
            1499.0
        """
        # Validate inputs
        if not self.validate_zip_code(zip_code):
            logger.warning(f"Invalid ZIP code: {zip_code}")
            raise InvalidZipCodeException(zip_code)
        
        if not validate_product_id(product_id):
            logger.warning(f"Invalid product ID: {product_id}")
            raise ProductNotFoundException(product_id)
        
        # Normalize ZIP code
        zip_code = normalize_zip_code(zip_code)
        
        logger.info(
            f"Getting price for product '{product_id}' in ZIP '{zip_code}'",
            extra={"product_id": product_id, "zip_code": zip_code}
        )
        
        # Get applicable pricing rules
        rules = self.get_applicable_rules(product_id, zip_code)
        
        # Get base price for the product
        base_price = self._get_base_price(product_id)
        
        # Calculate final price using rules
        if rules:
            final_price = self.calculate_price_with_rules(base_price, rules)
        else:
            # Use hardcoded pricing data
            final_price = self._get_hardcoded_price(product_id, zip_code)
        
        logger.info(
            f"Price calculated: ${final_price}",
            extra={
                "product_id": product_id,
                "zip_code": zip_code,
                "price": float(final_price),
            }
        )
        
        return float(final_price)
    
    def validate_zip_code(self, zip_code: str) -> bool:
        """
        Validate ZIP code format.
        
        Args:
            zip_code: ZIP code string to validate
        
        Returns:
            True if valid, False otherwise
            
        Examples:
            >>> service = PricingService()
            >>> service.validate_zip_code("75028")
            True
            >>> service.validate_zip_code("123")
            False
        """
        return validate_zip_code(zip_code)
    
    def get_applicable_rules(
        self, product_id: str, zip_code: Optional[str] = None
    ) -> List[PricingRule]:
        """
        Get all applicable pricing rules for a product.
        
        Rules are filtered by:
            - Product ID match
            - ZIP code match (if provided)
            - Active status
        
        Rules are sorted by priority (highest first).
        
        Args:
            product_id: Product identifier
            zip_code: Optional ZIP code for filtering
        
        Returns:
            List of applicable PricingRule objects, sorted by priority
            
        Examples:
            >>> service = PricingService()
            >>> rules = service.get_applicable_rules("test-product-1", "75028")
            >>> len(rules)
            0  # No rules in current hardcoded implementation
        """
        logger.debug(
            f"Getting applicable rules for product '{product_id}', ZIP '{zip_code}'"
        )
        
        # Get all pricing rules from repository
        all_rules = self.pricing_repository.get_all_pricing_rules()
        
        # Filter rules
        applicable_rules = []
        for rule in all_rules:
            # Check if rule is active
            if not rule.active:
                continue
            
            # Check if rule applies to this product
            if not rule.is_applicable_to_product(product_id):
                continue
            
            # Check if rule applies to this ZIP code (if provided)
            if zip_code and not rule.is_applicable_to_zip(zip_code):
                continue
            
            applicable_rules.append(rule)
        
        # Sort by priority (highest first)
        applicable_rules.sort(key=lambda r: r.priority, reverse=True)
        
        logger.debug(f"Found {len(applicable_rules)} applicable rules")
        
        return applicable_rules
    
    def calculate_price_with_rules(
        self, base_price: Decimal, applicable_rules: List[PricingRule]
    ) -> Decimal:
        """
        Calculate final price by applying pricing rules.
        
        Rules are applied in priority order. The highest priority rule wins.
        For rules with equal priority, the first rule is applied.
        
        Args:
            base_price: Original product price
            applicable_rules: List of applicable pricing rules (sorted by priority)
        
        Returns:
            Calculated price after applying rules
            
        Raises:
            ValueError: If base_price is negative
            
        Examples:
            >>> service = PricingService()
            >>> base = Decimal("100.00")
            >>> rule = PricingRule(
            ...     rule_id="r1",
            ...     zip_code="75028",
            ...     rule_type=RuleType.PERCENTAGE,
            ...     price_modifier=Decimal("10"),
            ...     priority=1
            ... )
            >>> price = service.calculate_price_with_rules(base, [rule])
            >>> print(price)
            110.00
        """
        if base_price < 0:
            raise ValueError("Base price cannot be negative")
        
        if not applicable_rules:
            logger.debug("No applicable rules, returning base price")
            return base_price
        
        # Apply the highest priority rule
        rule = applicable_rules[0]
        
        logger.debug(
            f"Applying rule '{rule.rule_id}' (type: {rule.rule_type}, "
            f"modifier: {rule.price_modifier}, priority: {rule.priority})"
        )
        
        final_price = rule.apply_rule(base_price)
        
        # Ensure price is non-negative
        final_price = max(final_price, Decimal("0"))
        
        return final_price
    
    def calculate_price(self, request: PricingRequest, include_debug: bool = False) -> PricingResponse:
        """
        Calculate product price based on ZIP code (high-level API method).
        
        This method provides a complete response with formatted price,
        location information, and metadata.
        
        Args:
            request: Pricing request with ZIP code and product information
            include_debug: Include debug information in response (dev mode only)
        
        Returns:
            PricingResponse with calculated price and metadata
        
        Raises:
            InvalidZipCodeException: If ZIP code format is invalid
            PricingRuleNotFoundException: If no pricing rule found for ZIP code
        """
        # Validate and normalize ZIP code
        zip_code = normalize_zip_code(request.zip_code)
        
        if not validate_zip_code(zip_code):
            logger.warning(f"Invalid ZIP code format: {zip_code}")
            raise InvalidZipCodeException(zip_code)
        
        logger.info(
            f"Calculating price for ZIP code: {zip_code}, product: {request.product_id}"
        )
        
        # Get base price
        base_price = self._get_base_price(request.product_id)
        
        # Get price using core method
        try:
            applicable_price = Decimal(str(self.get_price_for_zipcode(request.product_id, zip_code)))
        except ProductNotFoundException:
            # If product not found, try to get pricing rule from repository
            pricing_rule = self.pricing_repository.get_pricing_rule_by_zip(zip_code)
            
            if not pricing_rule:
                logger.warning(f"No pricing rule found for ZIP code: {zip_code}")
                raise PricingRuleNotFoundException(zip_code)
            
            applicable_price = pricing_rule.price
        
        # Get location information
        location = self._get_location_info(zip_code)
        
        # Format price for display
        display_price = format_price(applicable_price)
        
        # Build debug info if requested
        debug_info = None
        if include_debug:
            debug_info = {
                "base_price": float(base_price),
                "rules_applied": 0,  # Will be enhanced when rules are active
                "calculation_method": "hardcoded",
                "request": {
                    "zip_code": request.zip_code,
                    "product_id": request.product_id,
                    "variant_id": request.variant_id,
                }
            }
        
        logger.info(
            f"Price calculated successfully: {display_price} for ZIP {zip_code}",
            extra={"zip_code": zip_code, "price": float(applicable_price)},
        )
        
        return PricingResponse(
            zip_code=zip_code,
            product_id=request.product_id,
            base_price=base_price,
            applicable_price=applicable_price,
            price=applicable_price,  # Alias for backwards compatibility
            display_price=display_price,
            currency="USD",
            location=location,
            debug_info=debug_info,
        )
    
    def get_product_details(self, product_id: str) -> dict:
        """
        Get product details with all available ZIP code pricing.
        
        Args:
            product_id: Product identifier
        
        Returns:
            Dictionary with product details and pricing for all ZIP codes
        
        Raises:
            ProductNotFoundException: If product doesn't exist
        """
        if not validate_product_id(product_id):
            logger.warning(f"Invalid product ID: {product_id}")
            raise ProductNotFoundException(product_id)
        
        logger.info(f"Getting product details for: {product_id}")
        
        # Get base price
        base_price = self._get_base_price(product_id)
        
        # Get pricing for all supported ZIP codes
        available_locations = []
        for zip_code, zip_data in TEST_ZIP_CODES.items():
            try:
                price = self._get_hardcoded_price(product_id, zip_code)
                available_locations.append({
                    "zip_code": zip_code,
                    "price": price,
                    "display_price": format_price(price),
                    "city": zip_data.get("city"),
                    "state": zip_data.get("state"),
                })
            except Exception as e:
                logger.warning(f"Error getting price for ZIP {zip_code}: {e}")
                continue
        
        logger.info(f"Found {len(available_locations)} locations for product {product_id}")
        
        return {
            "product_id": product_id,
            "product_name": f"Product {product_id}",  # Would come from DB in production
            "base_price": base_price,
            "currency": "USD",
            "available_locations": available_locations,
            "total_locations": len(available_locations),
        }
    
    def validate_zip_code_detailed(self, zip_code: str) -> dict:
        """
        Validate ZIP code and check if pricing is available.
        
        Args:
            zip_code: ZIP code to validate
        
        Returns:
            Dictionary with validation results and location info
        """
        # Normalize ZIP code
        try:
            normalized_zip = normalize_zip_code(zip_code)
        except Exception:
            return {
                "valid": False,
                "zip_code": zip_code,
                "message": "Invalid ZIP code format",
                "supported": False,
                "location": None,
            }
        
        # Validate format
        is_valid = validate_zip_code(normalized_zip)
        
        if not is_valid:
            return {
                "valid": False,
                "zip_code": zip_code,
                "message": "Invalid ZIP code format. Must be 5 digits.",
                "supported": False,
                "location": None,
            }
        
        # Check if we have pricing for this ZIP
        location = self._get_location_info(normalized_zip)
        is_supported = location is not None
        
        if is_supported:
            message = "Valid ZIP code with pricing available"
        else:
            message = "Valid ZIP code format, but no pricing available"
        
        logger.info(
            f"ZIP validation: {zip_code} -> valid={is_valid}, supported={is_supported}"
        )
        
        return {
            "valid": is_valid,
            "zip_code": normalized_zip,
            "message": message,
            "supported": is_supported,
            "location": location,
        }
    
    def _get_base_price(self, product_id: str) -> Decimal:
        """
        Get base price for a product.
        
        Args:
            product_id: Product identifier
        
        Returns:
            Base price before any rules applied
        """
        # In production, this would query the product database
        # For now, return a default base price
        return Decimal("1499.00")
    
    def _get_hardcoded_price(self, product_id: str, zip_code: str) -> Decimal:
        """
        Get price from hardcoded pricing data.
        
        This is the MVP implementation. In production, this will be replaced
        with database queries.
        
        Args:
            product_id: Product identifier
            zip_code: 5-digit ZIP code
        
        Returns:
            Price for the product/ZIP combination
        """
        product_prices = self.HARDCODED_PRICES.get(product_id, {})
        price = product_prices.get(zip_code, self.DEFAULT_PRICE)
        
        logger.debug(
            f"Hardcoded price lookup: product={product_id}, zip={zip_code}, price={price}"
        )
        
        return price
    
    def _get_location_info(self, zip_code: str) -> Optional[ZipCodeInfo]:
        """
        Get location information for ZIP code.
        
        Args:
            zip_code: 5-digit ZIP code
        
        Returns:
            ZipCodeInfo or None if not found
        """
        # Get location data from test data (replace with DB/API call in production)
        zip_data = TEST_ZIP_CODES.get(zip_code)
        
        if not zip_data:
            return None
        
        return ZipCodeInfo(
            zip_code=zip_code,
            city=zip_data.get("city", "Unknown"),
            state=zip_data.get("state", "Unknown"),
        )
    
    def get_supported_zip_codes(self) -> list[dict]:
        """
        Get list of all supported ZIP codes with pricing.
        
        Returns:
            List of dictionaries containing ZIP code information
        """
        logger.info("Retrieving supported ZIP codes")
        
        zip_codes_list = []
        for zip_code, data in TEST_ZIP_CODES.items():
            zip_codes_list.append(
                {
                    "zip_code": zip_code,
                    "city": data.get("city"),
                    "state": data.get("state"),
                    "price": float(data.get("price", 0)),
                    "display_price": data.get("display_price"),
                }
            )
        
        return zip_codes_list
