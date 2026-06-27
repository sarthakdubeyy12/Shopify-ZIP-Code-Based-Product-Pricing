"""
Location domain model.
"""

from dataclasses import dataclass


@dataclass
class Location:
    """
    Location domain model representing a geographic location.
    """
    
    zip_code: str
    city: str
    state: str
    country: str = "US"
    
    def __post_init__(self) -> None:
        """Validate location data after initialization."""
        if len(self.zip_code) != 5:
            raise ValueError("ZIP code must be 5 digits")
        if not self.zip_code.isdigit():
            raise ValueError("ZIP code must contain only digits")
