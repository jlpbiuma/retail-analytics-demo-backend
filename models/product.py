from sqlalchemy import Column, Integer, BigInteger, Text, Float, DateTime
from sqlalchemy.orm import relationship
from config.database import Base

class Product(Base):
    __tablename__ = "products"
    id = Column(BigInteger, primary_key=True, index=True)
    created_at = Column(DateTime)
    category = Column(Text)
    ean = Column(Text)
    price = Column(Float)
    quantity = Column(Integer, default=5000)
    rating = Column(Float)
    title = Column(Text)
    vendor = Column(Text)

    orders = relationship("Order", back_populates="product")
    reviews = relationship("Review", back_populates="product")
