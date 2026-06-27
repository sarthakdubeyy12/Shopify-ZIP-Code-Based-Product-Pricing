"""
Database models placeholder.

TODO: Implement SQLAlchemy models when database support is added.

Example structure:

from sqlalchemy import Column, Integer, String, Numeric, Boolean
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class ProductModel(Base):
    __tablename__ = "products"
    
    id = Column(String, primary_key=True)
    title = Column(String, nullable=False)
    base_price = Column(Numeric(10, 2), nullable=False)
    description = Column(String)
    image_url = Column(String)
    available = Column(Boolean, default=True)


class PricingRuleModel(Base):
    __tablename__ = "pricing_rules"
    
    id = Column(Integer, primary_key=True)
    zip_code = Column(String(5), nullable=False, index=True)
    product_id = Column(String, nullable=True)
    price = Column(Numeric(10, 2), nullable=False)
    currency = Column(String(3), default="USD")
"""
