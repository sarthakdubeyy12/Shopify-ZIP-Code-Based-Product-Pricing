"""
Base repository class with common database operations.
"""

from abc import ABC


class BaseRepository(ABC):
    """
    Abstract base repository class.
    
    Provides common interface for all repositories.
    When database support is added, this will include connection management.
    """
    
    def __init__(self):
        """Initialize repository."""
        # TODO: Initialize database connection when implemented
        pass
