"""
Pricing rule domain model for Shopify Pricing Engine.

This module defines the PricingRule entity which encapsulates business rules
for calculating location-based pricing.
"""

from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Optional


class RuleType(str, Enum):
    """
    Enumeration of pricing rule types.
    
    Attributes:
        FIXED_PRICE: Absolute price override
        PERCENTAGE: Percentage-based adjustment (markup/discount)
        MARKUP: Fixed amount to add to base price
        DISCOUNT: Fixed amount to subtract from base price
    """
    FIXED_PRICE = "fixed_price"
    PERCENTAGE = "percentage"
    MARKUP = "markup"
    DISCOUNT = "discount"


@dataclass
class PricingRule:
    """
    Pricing rule domain model for location-based pricing.
    
    This model defines how prices should be calculated for specific
    products in specific ZIP codes or ZIP code ranges.
    
    Attributes:
        rule_id: Unique identifier for the pricing rule
        product_id: Product this rule applies to (None = applies to all)
        zip_code: Specific ZIP code this rule applies to
        zip_code_range: Range of ZIP codes (start, end) - future feature
        rule_type: Type of pricing rule (fixed, percentage, markup, discount)
        price_modifier: Value used for calculation (price or percentage)
        priority: Rule priority for conflict resolution (higher = more important)
        active: Whether this rule is currently active
        currency: Currency code for the price
        created_at: Timestamp when rule was created
        updated_at: Timestamp when rule was last updated
        description: Optional description of the rule
        
    Example:
        >>> rule = PricingRule(
        ...     rule_id="rule-001",
        ...     product_id="test-product-1",
        ...     zip_code="75028",
        ...     rule_type=RuleType.FIXED_PRICE,
        ...     price_modifier=Decimal("1499.00"),
        ...     priority=1
        ... )
        >>> print(rule.zip_code)
        75028
    """
    
    # Required fields
    rule_id: str
    zip_code: str
    rule_type: RuleType
    price_modifier: Decimal
    
    # Optional fields
    product_id: Optional[str] = None
    zip_code_range: Optional[tuple[str, str]] = None
    priority: int = 0
    active: bool = True
    currency: str = "USD"
    description: Optional[str] = None
    
    # Timestamps (auto-populated if not provided)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    
    def __post_init__(self) -> None:
        """
        Validate pricing rule data after initialization.
        
        Raises:
            ValueError: If validation fails
        """
        # Validate price modifier is non-negative
        if self.price_modifier < 0:
            raise ValueError("Price modifier cannot be negative")
        
        # Validate ZIP code format
        if self.zip_code:
            if not self.zip_code.isdigit():
                raise ValueError("ZIP code must contain only digits")
            if len(self.zip_code) != 5:
                raise ValueError("ZIP code must be 5 digits")
        
        # Validate percentage is reasonable
        if self.rule_type == RuleType.PERCENTAGE:
            if self.price_modifier > 100:
                raise ValueError("Percentage modifier cannot exceed 100%")
        
        # Validate rule_id is not empty
        if not self.rule_id or not self.rule_id.strip():
            raise ValueError("Rule ID cannot be empty")
    
    def apply_rule(self, base_price: Decimal) -> Decimal:
        """
        Apply this pricing rule to a base price.
        
        Args:
            base_price: Original price before rule application
            
        Returns:
            Calculated price after applying the rule
            
        Raises:
            ValueError: If base price is negative
        """
        if base_price < 0:
            raise ValueError("Base price cannot be negative")
        
        if not self.active:
            return base_price
        
        if self.rule_type == RuleType.FIXED_PRICE:
            return self.price_modifier
        
        elif self.rule_type == RuleType.PERCENTAGE:
            # Percentage increase/decrease
            multiplier = Decimal("1") + (self.price_modifier / Decimal("100"))
            return base_price * multiplier
        
        elif self.rule_type == RuleType.MARKUP:
            return base_price + self.price_modifier
        
        elif self.rule_type == RuleType.DISCOUNT:
            result = base_price - self.price_modifier
            return max(result, Decimal("0"))  # Price cannot go negative
        
        return base_price
    
    def is_applicable_to_product(self, product_id: str) -> bool:
        """
        Check if this rule applies to a specific product.
        
        Args:
            product_id: Product ID to check
            
        Returns:
            True if rule applies, False otherwise
        """
        if not self.active:
            return False
        
        # None means applies to all products
        if self.product_id is None:
            return True
        
        return self.product_id == product_id
    
    def is_applicable_to_zip(self, zip_code: str) -> bool:
        """
        Check if this rule applies to a specific ZIP code.
        
        Args:
            zip_code: ZIP code to check
            
        Returns:
            True if rule applies, False otherwise
        """
        if not self.active:
            return False
        
        # Check exact match
        if self.zip_code == zip_code:
            return True
        
        # Check range if specified
        if self.zip_code_range:
            start, end = self.zip_code_range
            return start <= zip_code <= end
        
        return False
    
    def update_modifier(self, new_modifier: Decimal) -> None:
        """
        Update the price modifier and refresh timestamp.
        
        Args:
            new_modifier: New price modifier value
            
        Raises:
            ValueError: If modifier is negative
        """
        if new_modifier < 0:
            raise ValueError("Price modifier cannot be negative")
        
        self.price_modifier = new_modifier
        self.updated_at = datetime.utcnow()
